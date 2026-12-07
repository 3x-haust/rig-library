#!/usr/bin/env node
// Folds the files in incoming/ into catalog.json. No dependencies.
// Usage: node scripts/merge-incoming.mjs [--dry-run]
//
//   incoming/pedals.json    Pedal[]   new pedals, appended (ids must be new)
//   incoming/amps.json      Amp[]     becomes catalog.amps
//   incoming/cabs.json      Cab[]     becomes catalog.cabs
//   incoming/sounds.json    Sound[]   new sounds, appended (ids must be new)
//   incoming/retag.json     { pedals: {id: fields}, sounds: {id: fields} }  per-id overrides for existing entries
//   incoming/taxonomy.json  categories and Korean labels, becomes catalog.taxonomy
//   incoming/cdn.json       { shards: {prefix: ref} }  added to catalog.cdn.shards
//
// After merging, `captures` of every pedal, amp and cab is rebuilt from sounds[].pedalId / ampId / cabId,
// and the result is sorted the same way as before (pedals by brand then name). Run scripts/validate.mjs afterwards.
import { readFileSync, writeFileSync, existsSync } from 'node:fs';
import { join, dirname, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';

const root = join(dirname(fileURLToPath(import.meta.url)), '..');

// Returns catalog.json with incoming/ folded in (nothing is written). Also used by validate.mjs.
export function mergeIncoming(catalog) {
const read = (p) => JSON.parse(readFileSync(join(root, p), 'utf8'));
const opt = (p, dflt) => (existsSync(join(root, p)) ? read(p) : dflt);
const pedals = opt('incoming/pedals.json', []);
const amps = opt('incoming/amps.json', null);
const cabs = opt('incoming/cabs.json', null);
const sounds = opt('incoming/sounds.json', []);
const retag = opt('incoming/retag.json', { pedals: {}, sounds: {} });
const taxonomy = opt('incoming/taxonomy.json', null);
const cdn = opt('incoming/cdn.json', null);

function append(list, extra, what) {
  const ids = new Set(list.map((x) => x.id));
  for (const x of extra) {
    if (ids.has(x.id)) throw new Error(`${what} ${x.id} already exists in catalog.json`);
    ids.add(x.id);
    list.push(x);
  }
}
function override(list, fields, what) {
  const byId = new Map(list.map((x) => [x.id, x]));
  let n = 0;
  for (const [id, f] of Object.entries(fields || {})) {
    const x = byId.get(id);
    if (!x) throw new Error(`retag: unknown ${what} ${id}`);
    for (const [k, v] of Object.entries(f)) {
      if (v === null) delete x[k];
      else x[k] = v;
    }
    n++;
  }
  return n;
}

append(catalog.pedals, pedals, 'pedal');
append(catalog.sounds, sounds, 'sound');
const np = override(catalog.pedals, retag.pedals, 'pedal');
const ns = override(catalog.sounds, retag.sounds, 'sound');
if (amps) catalog.amps = amps;
if (cabs) catalog.cabs = cabs;
if (taxonomy) catalog.taxonomy = taxonomy;
if (cdn && cdn.shards) catalog.cdn.shards = { ...catalog.cdn.shards, ...cdn.shards };
if (cdn && cdn.note) catalog.cdn.note = cdn.note;
if (cdn && cdn.pinned) catalog.cdn.pinned = cdn.pinned;

const gear = [
  ['pedalId', catalog.pedals],
  ['ampId', catalog.amps || []],
  ['cabId', catalog.cabs || []],
];
for (const [, list] of gear) for (const g of list) g.captures = [];
for (const [key, list] of gear) {
  const byId = new Map(list.map((g) => [g.id, g]));
  for (const s of catalog.sounds) {
    if (!s[key]) continue;
    const g = byId.get(s[key]);
    if (!g) throw new Error(`sound ${s.id}: unknown ${key} ${s[key]}`);
    g.captures.push(s.id);
  }
}

const byName = (a, b) => a.brand.toLowerCase().localeCompare(b.brand.toLowerCase()) || a.name.toLowerCase().localeCompare(b.name.toLowerCase());
catalog.pedals.sort(byName);
if (catalog.amps) catalog.amps.sort(byName);
if (catalog.cabs) catalog.cabs.sort(byName);
catalog.generatedAt = new Date().toISOString().replace(/\.\d+Z$/, 'Z');

// key order: keep pedals/sounds last so the small sections are easy to find at the top of the file
const out = {};
for (const k of ['version', 'generatedAt', 'cdn', 'taxonomy']) if (k in catalog) out[k] = catalog[k];
for (const k of ['pedals', 'amps', 'cabs', 'sounds']) if (k in catalog) out[k] = catalog[k];
for (const k of Object.keys(catalog)) if (!(k in out)) out[k] = catalog[k];

return { catalog: out, stats: { pedals: pedals.length, sounds: sounds.length, retaggedPedals: np, retaggedSounds: ns } };
}

if (resolve(process.argv[1] || '') === fileURLToPath(import.meta.url)) {
  const dry = process.argv.includes('--dry-run');
  const { catalog, stats } = mergeIncoming(JSON.parse(readFileSync(join(root, 'catalog.json'), 'utf8')));
  const text = JSON.stringify(catalog, null, 1) + '\n';
  if (!dry) writeFileSync(join(root, 'catalog.json'), text);
  console.log(`${dry ? '(dry run) ' : ''}pedals ${catalog.pedals.length} (+${stats.pedals}), amps ${(catalog.amps || []).length}, cabs ${(catalog.cabs || []).length}, ` +
    `sounds ${catalog.sounds.length} (+${stats.sounds}); retagged ${stats.retaggedPedals} pedals, ${stats.retaggedSounds} sounds; catalog.json ${(text.length / 1e6).toFixed(1)} MB`);
}
