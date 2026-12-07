#!/usr/bin/env node
// Replaces pedal control lists in catalog.json with the ones in annotations/controls-*.json,
// then applies per-position selector angles from annotations/selector-angles.json.
// Usage: node scripts/merge-controls.mjs
import { readFileSync, writeFileSync, readdirSync } from 'node:fs';
import { join, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';

const root = join(dirname(fileURLToPath(import.meta.url)), '..');
const dir = join(root, 'annotations');
const merged = {};
for (const f of readdirSync(dir).filter((f) => /^controls-.*\.json$/.test(f)).sort()) {
  const j = JSON.parse(readFileSync(join(dir, f), 'utf8'));
  for (const [id, list] of Object.entries(j)) {
    if (merged[id]) throw new Error(`${id} is in more than one annotation file`);
    merged[id] = list;
  }
}
const fixes = JSON.parse(readFileSync(join(dir, 'selector-angles.json'), 'utf8'));
for (const [id, byParam] of Object.entries(fixes)) {
  if (id.startsWith('_')) continue;
  const list = merged[id];
  if (!list) throw new Error(`selector-angles: unknown pedal ${id}`);
  for (const [param, fix] of Object.entries(byParam)) {
    const c = list.find((x) => x.param === param && x.type === 'knob');
    if (!c) throw new Error(`selector-angles: ${id} has no knob ${param}`);
    if (fix.angles.length !== c.positions) throw new Error(`selector-angles: ${id} ${param} needs ${c.positions} angles`);
    c.angles = fix.angles;
    delete c.sweep;
    if (typeof fix.angle === 'number') c.angle = fix.angle;
  }
}
const path = join(root, 'catalog.json');
const text = readFileSync(path, 'utf8');
const catalog = JSON.parse(text);
let n = 0;
const missing = [];
for (const p of catalog.pedals) {
  if (!merged[p.id]) { missing.push(p.id); continue; }
  p.controls = merged[p.id];
  n++;
}
const unknown = Object.keys(merged).filter((id) => !catalog.pedals.some((p) => p.id === id));
if (unknown.length) throw new Error(`unknown pedal ids: ${unknown.join(', ')}`);
writeFileSync(path, JSON.stringify(catalog, null, 1) + '\n');
console.log(`controls merged for ${n} pedals${missing.length ? `, ${missing.length} left as before: ${missing.join(', ')}` : ''}`);
