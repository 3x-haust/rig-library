#!/usr/bin/env node
// jsDelivr refuses GitHub packages over 50 MB, and this repo is larger than that.
// This script copies parts of a commit (default: main) into small branches (each under 48 MB)
// that jsDelivr can serve. The split comes from catalog.cdn.shards (and catalog.cdn.pinned) of that commit.
// Run it after every change to main, then push the branches it prints:
//   node scripts/publish-cdn.mjs [main]  &&  git push origin <the cdn-* branches>
import { execFileSync } from 'node:child_process';
import { join, dirname } from 'node:path';
import { tmpdir } from 'node:os';
import { fileURLToPath } from 'node:url';
import { planShards } from './cdn-plan.mjs';

const root = join(dirname(fileURLToPath(import.meta.url)), '..');
const src = process.argv[2] || 'main';
const git = (args, opts = {}) => execFileSync('git', args, { cwd: root, encoding: 'utf8', maxBuffer: 1 << 28, ...opts });

const short = git(['rev-parse', '--short', src]).trim();
const catalog = JSON.parse(git(['show', `${src}:catalog.json`]));
const entries = git(['ls-tree', '-r', '-l', src]).split('\n').filter(Boolean).map((line) => {
  const [meta, path] = line.split('\t');
  const [mode, , sha, size] = meta.split(/\s+/);
  return { mode, sha, size: Number(size), path };
});
const byPath = new Map(entries.map((e) => [e.path, e]));
const plan = planShards(catalog, entries);

const LIMIT = 48 * 1000 * 1000;
for (const [ref, { files, bytes }] of Object.entries(plan)) {
  const total = bytes;
  if (total > LIMIT) throw new Error(`${ref} would be ${(total / 1e6).toFixed(1)} MB (> 48 MB); split catalog.cdn.shards further`);
  const index = files.map((p) => { const e = byPath.get(p); return `${e.mode} ${e.sha}\t${p}`; }).join('\n') + '\n';
  const idx = join(tmpdir(), 'rig-cdn-index-' + process.pid);
  const env = { ...process.env, GIT_INDEX_FILE: idx };
  try {
    git(['read-tree', '--empty'], { env });
    git(['update-index', '--index-info'], { env, input: index });
    const tree = git(['write-tree'], { env }).trim();
    let parent = '';
    try { parent = git(['rev-parse', '-q', '--verify', `refs/heads/${ref}`], { stdio: ['ignore', 'pipe', 'ignore'] }).trim(); } catch {}
    if (parent && git(['rev-parse', `${parent}^{tree}`]).trim() === tree) { console.log(`${ref}: unchanged (${(total / 1e6).toFixed(1)} MB)`); continue; }
    const msg = `CDN shard of ${src} ${short}\n`;
    const commit = git(['commit-tree', tree, ...(parent ? ['-p', parent] : [])], { input: msg }).trim();
    git(['update-ref', `refs/heads/${ref}`, commit]);
    console.log(`${ref}: ${commit} (${files.length} files, ${(total / 1e6).toFixed(1)} MB)`);
  } finally {
    try { execFileSync('rm', ['-f', idx]); } catch {}
  }
}
