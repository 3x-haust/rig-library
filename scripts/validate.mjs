#!/usr/bin/env node
// Checks catalog.json against the files in this repo. No dependencies.
// When incoming/ exists, the files there are merged in memory first (as scripts/merge-incoming.mjs would),
// so new gear is checked before it is merged. Use --catalog-only to check catalog.json alone.
// Usage: node scripts/validate.mjs [--catalog-only] [--all-warnings]
import { readFileSync, statSync, readdirSync, existsSync } from 'node:fs';
import { join, dirname, relative } from 'node:path';
import { fileURLToPath } from 'node:url';
import { mergeIncoming } from './merge-incoming.mjs';
import { planShards } from './cdn-plan.mjs';

const root = join(dirname(fileURLToPath(import.meta.url)), '..');
const MAX_BYTES = 20 * 1024 * 1024;
const errors = [];
const warnings = [];
const err = (m) => errors.push(m);

let catalog = JSON.parse(readFileSync(join(root, 'catalog.json'), 'utf8'));
const withIncoming = existsSync(join(root, 'incoming')) && !process.argv.includes('--catalog-only');
if (withIncoming) {
  try { catalog = mergeIncoming(catalog).catalog; } catch (e) { console.error('error: incoming/ does not merge:', e.message); process.exit(1); }
}
for (const k of ['version', 'generatedAt', 'pedals', 'sounds']) if (!(k in catalog)) err(`catalog: missing ${k}`);

function pngInfo(buf) {
  const sig = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
  if (!sig.every((b, i) => buf[i] === b)) return null;
  let off = 8, info = null, trns = false;
  while (off + 8 <= buf.length) {
    const len = buf.readUInt32BE(off);
    const type = buf.toString('latin1', off + 4, off + 8);
    if (type === 'IHDR') info = { width: buf.readUInt32BE(off + 8), height: buf.readUInt32BE(off + 12), colorType: buf[off + 17] };
    if (type === 'tRNS') trns = true;
    if (type === 'IEND') break;
    off += 12 + len;
  }
  if (!info) return null;
  info.alpha = info.colorType === 6 || info.colorType === 4 || trns;
  return info;
}

function wavInfo(buf) {
  if (buf.toString('latin1', 0, 4) !== 'RIFF' || buf.toString('latin1', 8, 12) !== 'WAVE') return null;
  let off = 12, fmt = null, data = null;
  while (off + 8 <= buf.length) {
    const id = buf.toString('latin1', off, off + 4);
    const len = buf.readUInt32LE(off + 4);
    if (id === 'fmt ') fmt = { format: buf.readUInt16LE(off + 8), channels: buf.readUInt16LE(off + 10), sampleRate: buf.readUInt32LE(off + 12), bits: buf.readUInt16LE(off + 22) };
    if (id === 'data') data = Math.min(len, buf.length - off - 8);
    off += 8 + len + (len & 1);
  }
  if (!fmt || data == null || data <= 0) return null;
  return { ...fmt, dataBytes: data };
}

function checkModel(kind, text, where) {
  let j;
  try { j = JSON.parse(text); } catch (e) { return err(`${where}: JSON parse failed (${e.message})`); }
  if (kind === 'nam') {
    // NAM A2 files (NAM core >= 0.7) wrap several sized models: config.submodels[].model, each a NAM model itself
    const isNam = (m) => m && typeof m.architecture === 'string' && typeof m.config === 'object' &&
      (m.architecture === 'SlimmableContainer'
        ? Array.isArray(m.config.submodels) && m.config.submodels.length > 0 && m.config.submodels.every((x) => isNam(x.model))
        : Array.isArray(m.weights) && m.weights.length > 0);
    if (!isNam(j)) err(`${where}: not a NAM model (needs architecture, config, weights[]; or SlimmableContainer submodels)`);
  } else if (kind === 'aidax') {
    if (!Array.isArray(j.layers) || j.layers.length === 0 || !j.layers.every((l) => typeof l.type === 'string' && Array.isArray(l.weights)))
      err(`${where}: not an AIDA-X/RTNeural model (needs layers[] with type and weights)`);
  } else if (kind === 'proteus') {
    const md = j.model_data;
    if (!md || typeof md.input_size !== 'number' || typeof md.hidden_size !== 'number' || typeof j.state_dict !== 'object')
      err(`${where}: not a GuitarML/Proteus model (needs model_data and state_dict)`);
  }
}

const num = (v) => typeof v === 'number' && Number.isFinite(v);
function checkImage(where, rel, maxWidth, wPx, hPx) {
  const file = join(root, rel);
  if (!existsSync(file)) { err(`${where}: image not found ${rel}`); return; }
  const info = pngInfo(readFileSync(file));
  if (!info) return err(`${where}: image is not a PNG`);
  if (!info.alpha) err(`${where}: PNG has no transparency`);
  if (info.width > maxWidth) err(`${where}: image ${info.width}px wide (> ${maxWidth})`);
  if (wPx && (wPx !== info.width || hPx !== info.height)) err(`${where}: imageWidthPx/HeightPx do not match file`);
}
function checkControls(where, controls) {
  const params = new Set();
  for (const c of controls) {
    if (!['knob', 'switch', 'button', 'footswitch', 'led', 'treadle', 'display', 'slider'].includes(c.type)) err(`${where}: bad control type ${c.type}`);
    if (!(c.x >= 0 && c.x <= 1 && c.y >= 0 && c.y <= 1)) err(`${where}: control ${c.label || c.param} out of 0..1`);
    if (c.d === undefined && (c.w === undefined || c.h === undefined)) err(`${where}: control ${c.label || c.param} needs d or w/h`);
    if (typeof c.label !== 'string') err(`${where}: control label must be a string`);
    const name = c.label || c.param;
    if (params.has(c.param)) warnings.push(`${where}: param ${c.param} used twice`);
    params.add(c.param);
    if (c.type === 'knob' && !num(c.angle)) err(`${where}: knob ${name} needs angle`);
    if (c.angle !== undefined && !(num(c.angle) && c.angle >= -180 && c.angle <= 180)) err(`${where}: ${name} angle must be -180..180`);
    if (c.sweep !== undefined && !(num(c.sweep) && c.sweep > 0 && c.sweep <= 360)) err(`${where}: ${name} sweep must be 0..360`);
    if (c.positions !== undefined && !(Number.isInteger(c.positions) && c.positions >= 2)) err(`${where}: ${name} positions must be an integer >= 2`);
    if (c.options !== undefined && (!Array.isArray(c.options) || (c.positions && c.options.length > 0 && c.options.length !== c.positions))) err(`${where}: ${name} options must list one label per position`);
    if (c.angles !== undefined) {
      if (!Array.isArray(c.angles) || !c.angles.every(num) || c.angles.length !== c.positions) err(`${where}: ${name} angles must have one number per position`);
      else if (!c.angles.every((a, i) => i === 0 || Math.sign(a - c.angles[i - 1]) === Math.sign(c.angles[1] - c.angles[0]))) err(`${where}: ${name} angles must be monotonic`);
    }
    if (c.value !== undefined) {
      if (!num(c.value)) err(`${where}: ${name} value must be a number`);
      else if (c.type === 'slider' || c.type === 'treadle' ? c.value < 0 || c.value > 1 : c.value < 0 || c.value > (c.positions ?? 2) - 1) err(`${where}: ${name} value out of range`);
    }
    if (c.color !== undefined && !/^#[0-9a-f]{6}$/i.test(c.color)) err(`${where}: ${name} color must be #rrggbb`);
    if (c.orientation !== undefined && !['vertical', 'horizontal'].includes(c.orientation)) err(`${where}: ${name} bad orientation`);
  }
}
function checkSize(where, g) {
  if (!(num(g.widthIn) && g.widthIn > 0 && num(g.heightIn) && g.heightIn > 0)) return err(`${where}: widthIn/heightIn must be positive numbers`);
  if (g.imageWidthPx && g.imageHeightPx) {
    const off = Math.abs((g.imageWidthPx / g.imageHeightPx) / (g.widthIn / g.heightIn) - 1);
    if (off > 0.15 && !g.sizeEstimated && !g.sizeMismatch) warnings.push(`${where}: photo aspect differs from widthIn/heightIn by ${(off * 100).toFixed(0)}%`);
  }
}

// taxonomy (optional: older catalogs have none)
const tax = catalog.taxonomy;
const SUBS = tax ? new Map(tax.pedalSubcategories.map((s) => [s.id, new Set(s.tags.map((t) => t.id))])) : null;
const INSTR = new Set(['guitar', 'bass', 'both']);
const VOICINGS = tax ? new Set(tax.ampVoicings.map((v) => v.id)) : null;
const FORMATS = tax ? new Set(tax.ampFormats.map((v) => v.id)) : null;
if (tax) {
  for (const s of tax.pedalSubcategories) if (!s.ko || !s.en || !s.group) err(`taxonomy: subcategory ${s.id} needs ko, en and group`);
  for (const g of tax.pedalGroups) for (const s of g.subcategories) if (!SUBS.has(s)) err(`taxonomy: group ${g.id} lists unknown subcategory ${s}`);
}
function checkTags(where, sub, tags) {
  if (!SUBS) return;
  if (!SUBS.has(sub)) return err(`${where}: unknown subcategory ${sub}`);
  for (const t of tags || []) if (!SUBS.get(sub).has(t)) err(`${where}: tag ${t} is not a ${sub} tag`);
}

const pedalIds = new Set();
for (const p of catalog.pedals) {
  const where = `pedal ${p.id}`;
  if (pedalIds.has(p.id)) err(`${where}: duplicate id`);
  pedalIds.add(p.id);
  if (!/^[a-zA-Z0-9-]+$/.test(p.id)) err(`${where}: id must be [a-zA-Z0-9-]`);
  for (const k of ['id', 'brand', 'name', 'category', 'image', 'imageSource', 'widthIn', 'heightIn', 'dsp', 'captures'])
    if (p[k] === undefined || p[k] === null) err(`${where}: missing ${k}`);
  if (!('controls' in p)) err(`${where}: missing controls (use null)`);
  if (p.image) checkImage(where, p.image, 400, p.imageWidthPx, p.imageHeightPx);
  checkSize(where, p);
  if (p.controls) checkControls(where, p.controls);
  if (p.subcategory !== undefined || tax) {
    if (p.subcategory === undefined) err(`${where}: missing subcategory`);
    else checkTags(where, p.subcategory, p.tags);
    if (!INSTR.has(p.instrument)) err(`${where}: instrument must be guitar, bass or both`);
    if (p.tags !== undefined && !Array.isArray(p.tags)) err(`${where}: tags must be an array`);
  }
  if (!p.dsp || typeof p.dsp.family !== 'string') err(`${where}: dsp.family missing`);
}

const ampIds = new Set();
const cabIds = new Set();
for (const [kind, list, set] of [['amp', catalog.amps || [], ampIds], ['cab', catalog.cabs || [], cabIds]]) {
  for (const g of list) {
    const where = `${kind} ${g.id}`;
    if (set.has(g.id) || pedalIds.has(g.id)) err(`${where}: duplicate id`);
    set.add(g.id);
    if (!/^[a-z0-9-]+$/.test(g.id)) err(`${where}: id must be [a-z0-9-]`);
    for (const k of ['brand', 'name', 'instrument', 'image', 'imageSource', 'widthIn', 'heightIn', 'sizeSource', 'captures'])
      if (g[k] === undefined || g[k] === null) err(`${where}: missing ${k}`);
    if (!['guitar', 'bass'].includes(g.instrument)) err(`${where}: instrument must be guitar or bass`);
    if (g.image && !g.image.startsWith(kind + 's/')) err(`${where}: image must be under ${kind}s/`);
    if (g.image) checkImage(where, g.image, 800, g.imageWidthPx, g.imageHeightPx);
    if (g.imageSource && (!g.imageSource.url || !g.imageSource.credit || !g.imageSource.license)) err(`${where}: imageSource needs url, credit and license`);
    checkSize(where, g);
    if (g.panel) {
      checkImage(where + ' panel', g.panel.image, 800, g.panel.imageWidthPx, g.panel.imageHeightPx);
      if (!g.panel.imageSource || !g.panel.imageSource.url) err(`${where}: panel.imageSource missing`);
    }
    if (!('controls' in g) && kind === 'amp') err(`${where}: missing controls (use null)`);
    if (g.controls) {
      checkControls(where, g.controls);
      if (g.controlsOn === 'panel' && !g.panel) err(`${where}: controlsOn is panel but there is no panel image`);
    }
    if (kind === 'amp') {
      if (VOICINGS && !VOICINGS.has(g.voicing)) err(`${where}: unknown voicing ${g.voicing}`);
      if (FORMATS && !FORMATS.has(g.format)) err(`${where}: unknown format ${g.format}`);
    } else if (!/^\d+x\d+(\.\d+)?$/.test(g.speakers || '')) err(`${where}: speakers must look like 4x12`);
  }
}

const FAMILIES = new Set(['overdrive-soft', 'overdrive-transparent', 'overdrive-amp', 'distortion-hard', 'fuzz-germanium', 'fuzz-muff', 'boost', 'compressor', 'noise-gate', 'wah', 'eq-graphic', 'chorus', 'phaser', 'flanger', 'tremolo', 'vibe', 'delay-digital', 'delay-analog', 'delay-tape', 'reverb', 'octave', 'volume', 'bass-preamp', 'other']);
for (const p of catalog.pedals) if (p.dsp && !FAMILIES.has(p.dsp.family)) err(`pedal ${p.id}: unknown dsp family ${p.dsp.family}`);

const soundIds = new Set();
for (const s of catalog.sounds) {
  const where = `sound ${s.id}`;
  if (soundIds.has(s.id)) err(`${where}: duplicate id`);
  soundIds.add(s.id);
  if (!['nam', 'aidax', 'proteus', 'ir'].includes(s.kind)) err(`${where}: bad kind ${s.kind}`);
  if (!s.license) err(`${where}: missing license`);
  if (typeof s.redistributable !== 'boolean') err(`${where}: missing redistributable`);
  for (const k of ['gear', 'instrument', 'author', 'sourceUrl', 'attribution']) if (!s[k]) err(`${where}: missing ${k}`);
  if (!s.path && !s.url) err(`${where}: needs path or url`);
  if (s.path && s.url) err(`${where}: has both path and url`);
  if (s.path && !s.redistributable) err(`${where}: committed but not redistributable`);
  if (s.url && !/^https:\/\//.test(s.url)) err(`${where}: url must be https`);
  if (s.pedalId && !pedalIds.has(s.pedalId)) err(`${where}: unknown pedalId ${s.pedalId}`);
  if (s.ampId && !ampIds.has(s.ampId)) err(`${where}: unknown ampId ${s.ampId}`);
  if (s.cabId && !cabIds.has(s.cabId)) err(`${where}: unknown cabId ${s.cabId}`);
  if (s.manual && !s.url) err(`${where}: manual needs url`);
  if (!s.path) continue;
  const file = join(root, s.path);
  if (!existsSync(file)) { err(`${where}: file not found ${s.path}`); continue; }
  const buf = readFileSync(file);
  if (s.bytes !== undefined && s.bytes !== buf.length) err(`${where}: bytes mismatch`);
  if (s.kind === 'ir') {
    const w = wavInfo(buf);
    if (!w) err(`${where}: not a valid WAV`);
    else if (s.sampleRate && w.sampleRate !== s.sampleRate) err(`${where}: sampleRate ${w.sampleRate} != catalog ${s.sampleRate}`);
  } else {
    checkModel(s.kind, buf.toString('utf8'), where);
  }
}
for (const [kind, list] of [['pedal', catalog.pedals], ['amp', catalog.amps || []], ['cab', catalog.cabs || []]])
  for (const g of list) for (const c of g.captures || []) if (!soundIds.has(c)) err(`${kind} ${g.id}: capture ${c} not in sounds`);

let total = 0, count = 0;
function walk(dir) {
  for (const e of readdirSync(dir, { withFileTypes: true })) {
    if (e.name === '.git' || e.name === 'node_modules') continue;
    const f = join(dir, e.name);
    if (e.isDirectory()) walk(f);
    else {
      const n = statSync(f).size;
      total += n; count++;
      if (n > MAX_BYTES) err(`file over 20 MB: ${relative(root, f)} (${n} bytes)`);
    }
  }
}
walk(root);

// jsDelivr serves a GitHub ref only if the whole package is <= 50 MB, so each cdn-* shard must stay under that.
const SHARD_LIMIT = 48 * 1000 * 1000;
if (catalog.cdn && catalog.cdn.shards) {
  const files = [];
  (function list(dir) {
    for (const e of readdirSync(join(root, dir), { withFileTypes: true })) {
      if (e.name.startsWith('.') || e.name === 'node_modules') continue;
      const rel = dir ? `${dir}/${e.name}` : e.name;
      if (e.isDirectory()) list(rel);
      else files.push({ path: rel, size: statSync(join(root, rel)).size });
    }
  })('');
  // with incoming/ the shipped catalog.json will be the merged one, so count that size
  if (withIncoming) for (const f of files) if (f.path === 'catalog.json') f.size = JSON.stringify(catalog, null, 1).length + 1;
  const plan = planShards(catalog, files);
  const shardInfo = [];
  for (const [ref, { bytes, files: fl }] of Object.entries(plan)) {
    shardInfo.push(`${ref} ${(bytes / 1e6).toFixed(1)} MB`);
    if (bytes > SHARD_LIMIT) err(`CDN shard ${ref} is ${(bytes / 1e6).toFixed(1)} MB (> 48 MB); jsDelivr would refuse it`);
  }
  console.log('cdn shards: ' + shardInfo.join(', '));
  const served = [...catalog.pedals.map((x) => x.image), ...catalog.sounds.filter((s) => s.path).map((s) => s.path),
    ...[...(catalog.amps || []), ...(catalog.cabs || [])].flatMap((g) => [g.image, g.panel && g.panel.image].filter(Boolean))];
  for (const p of served) if (!Object.keys(catalog.cdn.shards).some((k) => p.startsWith(k))) err(`no CDN shard for ${p}`);
}

const committed = catalog.sounds.filter((s) => s.path).length;
console.log(`${withIncoming ? '(catalog.json + incoming/) ' : ''}pedals ${catalog.pedals.length} (controls ${catalog.pedals.filter((p) => p.controls).length}), amps ${(catalog.amps || []).length} (controls ${(catalog.amps || []).filter((a) => a.controls).length}), cabs ${(catalog.cabs || []).length}, sounds ${catalog.sounds.length} (committed ${committed}), files ${count}, ${(total / 1e6).toFixed(1)} MB`);
const showAll = process.argv.includes('--all-warnings');
for (const w of showAll ? warnings : warnings.slice(0, 20)) console.warn('warn:', w);
if (!showAll && warnings.length > 20) console.warn(`warn: … ${warnings.length - 20} more (--all-warnings lists them)`);
if (errors.length) {
  for (const e of errors) console.error('error:', e);
  console.error(`${errors.length} error(s)`);
  process.exit(1);
}
console.log('ok');
