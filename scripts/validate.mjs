#!/usr/bin/env node
// Checks catalog.json against the files in this repo. No dependencies.
// Usage: node scripts/validate.mjs
import { readFileSync, statSync, readdirSync, existsSync } from 'node:fs';
import { join, dirname, relative } from 'node:path';
import { fileURLToPath } from 'node:url';

const root = join(dirname(fileURLToPath(import.meta.url)), '..');
const MAX_BYTES = 20 * 1024 * 1024;
const errors = [];
const warnings = [];
const err = (m) => errors.push(m);

const catalog = JSON.parse(readFileSync(join(root, 'catalog.json'), 'utf8'));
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
    if (typeof j.architecture !== 'string' || typeof j.config !== 'object' || !Array.isArray(j.weights) || j.weights.length === 0)
      err(`${where}: not a NAM model (needs architecture, config, weights[])`);
  } else if (kind === 'aidax') {
    if (!Array.isArray(j.layers) || j.layers.length === 0 || !j.layers.every((l) => typeof l.type === 'string' && Array.isArray(l.weights)))
      err(`${where}: not an AIDA-X/RTNeural model (needs layers[] with type and weights)`);
  } else if (kind === 'proteus') {
    const md = j.model_data;
    if (!md || typeof md.input_size !== 'number' || typeof md.hidden_size !== 'number' || typeof j.state_dict !== 'object')
      err(`${where}: not a GuitarML/Proteus model (needs model_data and state_dict)`);
  }
}

const ids = new Set();
const pedalIds = new Set();
for (const p of catalog.pedals) {
  const where = `pedal ${p.id}`;
  if (pedalIds.has(p.id)) err(`${where}: duplicate id`);
  pedalIds.add(p.id);
  for (const k of ['id', 'brand', 'name', 'category', 'image', 'imageSource', 'widthIn', 'heightIn', 'dsp', 'captures'])
    if (p[k] === undefined || p[k] === null) err(`${where}: missing ${k}`);
  if (!('controls' in p)) err(`${where}: missing controls (use null)`);
  const file = join(root, p.image);
  if (!existsSync(file)) { err(`${where}: image not found ${p.image}`); continue; }
  const info = pngInfo(readFileSync(file));
  if (!info) err(`${where}: image is not a PNG`);
  else {
    if (!info.alpha) err(`${where}: PNG has no transparency`);
    if (info.width > 400) err(`${where}: image ${info.width}px wide (> 400)`);
    if (p.imageWidthPx && (p.imageWidthPx !== info.width || p.imageHeightPx !== info.height)) err(`${where}: imageWidthPx/HeightPx do not match file`);
  }
  if (p.controls) {
    for (const c of p.controls) {
      if (!['knob', 'switch', 'button', 'footswitch', 'led', 'treadle', 'display', 'slider'].includes(c.type)) err(`${where}: bad control type ${c.type}`);
      if (!(c.x >= 0 && c.x <= 1 && c.y >= 0 && c.y <= 1)) err(`${where}: control ${c.label || c.param} out of 0..1`);
      if (c.d === undefined && (c.w === undefined || c.h === undefined)) err(`${where}: control ${c.label || c.param} needs d or w/h`);
      if (typeof c.label !== 'string') err(`${where}: control label must be a string`);
      const name = c.label || c.param;
      const num = (v) => typeof v === 'number' && Number.isFinite(v);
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
  if (!p.dsp || typeof p.dsp.family !== 'string') err(`${where}: dsp.family missing`);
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
for (const p of catalog.pedals) for (const c of p.captures || []) if (!soundIds.has(c)) err(`pedal ${p.id}: capture ${c} not in sounds`);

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
  const common = ['catalog.json', 'README.md', 'CREDITS.md', 'LICENSE', 'LICENSES'];
  const sizeOf = (p) => {
    const f = join(root, p);
    if (!existsSync(f)) return 0;
    const st = statSync(f);
    if (!st.isDirectory()) return st.size;
    return readdirSync(f).reduce((a, n) => a + sizeOf(join(p, n)), 0);
  };
  const shards = {};
  for (const [prefix, ref] of Object.entries(catalog.cdn.shards)) (shards[ref] ||= new Set()).add(prefix.replace(/\/$/, ''));
  for (const [ref, prefixes] of Object.entries(shards)) {
    const n = [...new Set([...common, ...prefixes])].reduce((a, p) => a + sizeOf(p), 0);
    if (n > SHARD_LIMIT) err(`CDN shard ${ref} is ${(n / 1e6).toFixed(1)} MB (> 48 MB); jsDelivr would refuse it`);
  }
  for (const p of [...catalog.pedals.map((x) => x.image), ...catalog.sounds.filter((s) => s.path).map((s) => s.path)])
    if (!Object.keys(catalog.cdn.shards).some((k) => p.startsWith(k))) err(`no CDN shard for ${p}`);
}

const committed = catalog.sounds.filter((s) => s.path).length;
console.log(`pedals ${catalog.pedals.length} (controls ${catalog.pedals.filter((p) => p.controls).length}), sounds ${catalog.sounds.length} (committed ${committed}), files ${count}, ${(total / 1e6).toFixed(1)} MB`);
for (const w of warnings) console.warn('warn:', w);
if (errors.length) {
  for (const e of errors) console.error('error:', e);
  console.error(`${errors.length} error(s)`);
  process.exit(1);
}
console.log('ok');
