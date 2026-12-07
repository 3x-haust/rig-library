"""Builds incoming/pedals.json, the pedal part of incoming/retag.json, and copies new pedal photos into pedals/.

Inputs (scratch dir, made by the fetch/classify steps described in README "Incoming gear"):
  pp/todo.json, pp/fetch-result.json   Pedal Playground beta entries not in catalog.json + processed image metadata
  pp/fork-result.json, pp/fork-final-ids.json   pedals that exist only in Pedal Playground forks
  cls/out-*.tsv, cls/recheck-*.tsv     id, subcategory, instrument, tags, confidence (recheck rows override)
  out/pedals/, out/fork-pedals/        processed photos (<= 400 px wide, 100 px per inch, palette PNG with alpha)
"""
import json, os, re, sys, glob, shutil, collections
sys.path.insert(0, os.path.dirname(__file__))
import dsp
from PIL import Image

MG = '/private/tmp/claude-501/s/710832835142/scratchpad/more-gear'
R = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
PP_SHA = '5a791b42744d2f974d5700cbb7b84e9171a09579'
tax = json.load(open(os.path.join(R, 'incoming', 'taxonomy.json')))
SUB = {s['id']: s for s in tax['pedalSubcategories']}
FAM_TAG = tax['familyByTag']
CONF = {'h': 'high', 'm': 'medium', 'l': 'low'}

cls = {}
for f in sorted(glob.glob(MG + '/cls/out-*.tsv')) + sorted(glob.glob(MG + '/cls/recheck-*.tsv')):
    for line in open(f):
        line = line.rstrip('\n')
        if not line: continue
        i, sub, inst, tags, conf = line.split('\t')
        cls[i] = (sub, inst, [t for t in tags.split(',') if t], conf)

def norm(stem):
    s = stem.lower().replace('+', '-plus').replace('=', '-')
    s = re.sub(r'[^a-z0-9]+', '-', s).strip('-')
    return re.sub(r'-+', '-', s)

def dsp_for(pid, sub, inst, tags):
    legacy = SUB[sub]['legacyCategory']
    if inst == 'bass' and sub in ('preamp', 'amp-sim'): legacy = 'bass-preamp'
    d = dsp.dsp_for(pid, legacy)
    fam = SUB[sub]['family']
    for t in tags:
        fam = FAM_TAG.get(sub, {}).get(t, fam)
    if inst == 'bass' and '_bass' in FAM_TAG.get(sub, {}): fam = FAM_TAG[sub]['_bass']
    if pid not in dsp.OV and fam != d['family']:
        v = dict(dsp.TYPICAL.get(fam, {})); v = {k: x for k, x in v.items() if x is not None}; v['basis'] = 'typical'
        d = {'family': fam, 'voicing': v}
    v = d['voicing']
    if sub == 'envelope': v.setdefault('mode', 'envelope')
    if sub == 'pitch': v.setdefault('mode', 'pitch-shift')
    if sub == 'octave' and 'up' in tags and 'down' not in tags: v['voices'] = [12]
    if sub == 'octave' and 'up' in tags and 'down' in tags: v['voices'] = [-12, 12]
    if sub == 'reverb':
        for t in ('spring', 'plate', 'hall', 'room', 'shimmer'):
            if t in tags: v['type'] = t; break
    return legacy, d

def entry(pid, brand, name, w_in, h_in, meta, source):
    for f in (os.path.join(R, 'pedals', pid + '.png'), meta.get('_src')):
        if f and os.path.exists(f):
            with Image.open(f) as im: meta = dict(meta, w=im.width, h=im.height)
            break
    sub, inst, tags, conf = cls[pid]
    legacy, d = dsp_for(pid, sub, inst, tags)
    p = dict(id=pid, brand=brand.strip(), name=name.strip(), category=legacy, subcategory=sub, instrument=inst, tags=tags,
             subcategoryConfidence=CONF[conf], image='pedals/%s.png' % pid, imageWidthPx=meta['w'], imageHeightPx=meta['h'],
             imageSource=source, widthIn=float(w_in), heightIn=float(h_in), sizeSource='Pedal Playground pedals.json')
    off = abs((meta['w'] / meta['h']) / (float(w_in) / float(h_in)) - 1)
    if off > 0.15: p['sizeMismatch'] = round(off, 2)
    p.update(controls=None, dsp=d, captures=[])
    return p

catalog = json.load(open(os.path.join(R, 'catalog.json')))
existing = {p['id'] for p in catalog['pedals']}
out, excluded = [], []
meta = {m['image']: m for m in json.load(open(MG + '/pp/fetch-result.json'))}
for x in json.load(open(MG + '/pp/todo.json')):
    pid = norm(x['Image'][:-4]); m = meta[x['Image']]
    assert pid not in existing, pid
    if cls[pid][0] == 'exclude': excluded.append(pid); continue
    src = dict(source='Pedal Playground', url='https://github.com/PedalPlayground/pedalplayground/blob/%s/public/images/pedals/%s' % (PP_SHA, x['Image']),
               credit='Pedal Playground community image set (pedalplayground.com); product photo by the manufacturer. Trimmed and resized to 100 px per inch, <= 400 px.')
    out.append((entry(pid, x['Brand'], x['Name'], x['Width'], x['Height'], dict(m, _src=MG + '/out/pedals/%s.png' % pid), src), MG + '/out/pedals/%s.png' % pid))
fork_ids = set(json.load(open(MG + '/pp/fork-final-ids.json')))
for r in json.load(open(MG + '/pp/fork-result.json')):
    if r.get('id') not in fork_ids: continue
    pid = r['id']
    if cls[pid][0] == 'exclude': excluded.append(pid); continue
    src = dict(source='Pedal Playground fork %s' % r['repo'], url=r['url'],
               credit='Added by a Pedal Playground fork contributor; product photo by the manufacturer. Trimmed and resized to 100 px per inch, <= 400 px.')
    out.append((entry(pid, r['Brand'], r['Name'], r['Width'], r['Height'], dict(r, _src=MG + '/out/fork-pedals/%s.png' % pid), src), MG + '/out/fork-pedals/%s.png' % pid))

ids = [p['id'] for p, _ in out]
assert len(ids) == len(set(ids)), [k for k, v in collections.Counter(ids).items() if v > 1]
for p, src in out:
    dst = os.path.join(R, p['image'])
    if not os.path.exists(dst): shutil.copyfile(src, dst)
keep = existing | set(ids)
for f in os.listdir(os.path.join(R, 'pedals')):
    if f.endswith('.png') and f[:-4] not in keep: os.remove(os.path.join(R, 'pedals', f))
pedals = sorted((p for p, _ in out), key=lambda p: (p['brand'].lower(), p['name'].lower()))
json.dump(pedals, open(os.path.join(R, 'incoming', 'pedals.json'), 'w'), indent=1, ensure_ascii=False)

# retag existing pedals
retag_path = os.path.join(R, 'incoming', 'retag.json')
retag = json.load(open(retag_path)) if os.path.exists(retag_path) else {'pedals': {}, 'sounds': {}}
retag['pedals'] = {}
for p in catalog['pedals']:
    sub, inst, tags, conf = cls[p['id']]
    retag['pedals'][p['id']] = dict(subcategory=sub, instrument=inst, tags=tags, subcategoryConfidence=CONF[conf])
json.dump(retag, open(retag_path, 'w'), indent=1, ensure_ascii=False)

c = collections.Counter(p['subcategory'] for p in pedals)
print(len(pedals), 'new pedals;', len(excluded), 'excluded:', excluded)
print(sorted(c.items(), key=lambda kv: -kv[1]))
print('instrument', collections.Counter(p['instrument'] for p in pedals))
print('sizeMismatch', sum(1 for p in pedals if 'sizeMismatch' in p))

# CDN shards: pedal photos are split by the first character of the file name into branches of <= 40 MB
# (jsDelivr's limit is 50 MB per branch; the rest is headroom). The original 526 photos stay pinned in cdn-pedals
# as well, so app builds that still map 'pedals/' to cdn-pedals keep working.
size = collections.Counter()
for f in os.listdir(os.path.join(R, 'pedals')):
    size[f[0]] += os.path.getsize(os.path.join(R, 'pedals', f))
bins = []
for ch in sorted(size, key=lambda c: -size[c]):
    for b in bins:
        if b[0] + size[ch] <= 40e6:
            b[0] += size[ch]; b[1].append(ch); break
    else:
        bins.append([size[ch], [ch]])
shards = {}
for total, chars in bins:
    ref = 'cdn-pedals-' + ''.join(sorted(chars))
    for ch in chars: shards['pedals/' + ch] = ref
shards.update({'amps/': 'cdn-amps', 'cabs/': 'cdn-amps'})
cdn = dict(shards=dict(sorted(shards.items())),
           pinned={'cdn-pedals': sorted(p['image'] for p in catalog['pedals'])},
           note='jsDelivr refuses GitHub packages over 50 MB, so files are served from smaller branches (refs) that mirror main. '
                'Pick the ref by the longest matching prefix of the path. pinned lists files a branch keeps serving for older app builds.')
json.dump(cdn, open(os.path.join(R, 'incoming', 'cdn.json'), 'w'), indent=1)
print('shards', {r: round(t / 1e6, 1) for t, c in bins for r in ['cdn-pedals-' + ''.join(sorted(c))]})
