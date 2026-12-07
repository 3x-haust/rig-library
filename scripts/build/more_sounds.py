"""Builds incoming/sounds.json and the sound part of incoming/retag.json, copies the sound files into sounds/,
and adds their jsDelivr branches to incoming/cdn.json.

Input: snd/manifest.json in the scratch dir (one entry per file found by the source survey, with licence evidence;
files already downloaded to `local`). Run after incoming/pedals.json, amps.json and cabs.json exist, so the gear
links (pedalId / ampId / cabId) only point at ids that are really there.

What is stored and what is only linked:
  - redistributable files are copied to sounds/<kind>/<pack>/ (new folders, so they can get their own CDN branches);
  - tcbtcb publishes every capture twice (A1 WaveNet and A2); only the A1 copy is kept (any NAM player loads it);
  - Hopkins reverb IRs (24-bit, 211 MB) are stored as 16-bit PCM (the CC BY licence allows this; noted per file);
  - 4-channel (ambisonic) room IRs and SmartAmp WaveNet JSON (not the Proteus format) are linked, not stored;
  - files that may not be redistributed become manual entries that link the source page.
"""
import json, os, re, sys, glob, hashlib, shutil, struct, collections

MG = '/private/tmp/claude-501/s/710832835142/scratchpad/more-gear'
R = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
SHARD_MAX = 40e6

PACK = {
    'guitarlum/VoLum': 'volum', 'tcbtcb/nam-captures': 'tcbtcb', 'mikeoliphant/NeuralAudio': 'neuralaudio',
    'sdatkinson/NeuralAmpModelerPlugin': 'nam-plugin', 'SomeeName/DotCharter': 'dotcharter',
    'joeljaffesd/WorldsBestBassTone': 'worldsbestbasstone', 'muhammed-yeter/nam-profiles-colab': 'nam-profiles-colab',
    'GuitarML/NeuralSeed': 'neuralseed', 'GuitarML/SmartGuitarAmp': 'smartguitaramp', 'GuitarML/SmartGuitarPedal': 'smartguitarpedal',
    'OpenSauce/rustortion': 'rustortion', 'brummer10/guitarix': 'guitarix', 'Vettahead/FreeRig': 'freerig',
    'Stazed/rakarrack-plus': 'rakarrack', 'adventurekid.se': 'adventurekid', 'rerdavies/ToobAmp': 'toobamp',
    'hopkinsmedia.services': 'hopkins', 'scienceamps.com': 'scienceamps', 'overdriven.fr': 'overdriven',
}
EXT = {'nam': '.nam', 'proteus': '.json', 'aidax': '.json', 'ir': '.wav'}

# (field, regex on "brand model", id). A link is set only if the id exists.
LINKS = [
    ('pedalId', r'^Beetronics Fatbee', 'beetronics-fatbee'),
    ('pedalId', r'^JHS Bender', 'jhs-bender'),
    ('pedalId', r'^Origin Effects RevivalDRIVE', 'origin-revivaldrive'),
    ('pedalId', r'^Wampler Pantheon', 'wampler-pantheon'),
    ('pedalId', r'^Wampler Tumnus', 'wampler-tumnus'),
    ('pedalId', r'^Fulltone Mas Malo', 'fulltone-mas-malo'),
    ('pedalId', r'^Friedman IR-D', 'friedman-ird'),
    ('pedalId', r'^BOSS SD-1', 'boss-sd1'),
    ('pedalId', r'^Ibanez TS9', 'ibanez-ts9'),
    ('pedalId', r'^KSR Ceres', 'ksr-ceres'),
    ('pedalId', r'^KSR Vesta', 'ksr-vesta'),
    ('pedalId', r'^Tech 21 dUg Pinnick DP-3X', 'tech21-dug-dp-3x'),
    ('ampId', r'^Soldano SLO-100', 'soldano-slo-100'),
    ('ampId', r'^Marshall JCM800$', 'marshall-jcm800-2203'),
    ('ampId', r'^Marshall JVM410H$', 'marshall-jvm410h'),
    ('ampId', r'^Peavey 5150( \(block letter\))?$', 'peavey-6505-1992-original'),
    ('ampId', r'^Fender Deluxe Reverb', 'fender-65-deluxe-reverb'),
    ('ampId', r'^Fender Twin Reverb', 'fender-65-twin-reverb'),
    ('ampId', r'^Fender Princeton$', 'fender-65-princeton-reverb'),
    ('ampId', r'^Fender Blues Junior', 'fender-blues-junior-iv'),
    ('ampId', r'^Vox AC15$', 'vox-ac15c1'),
    ('ampId', r'^Orange Rockerverb 50', 'orange-rockerverb-50-mkiii'),
    ('ampId', r'^Ceriatone King Kong', 'ceriatone-king-kong'),
    ('ampId', r'^Ceriatone Molecular 50', 'ceriatone-molecular-50'),
    ('ampId', r'^Bugera 6262', 'bugera-6262-infinium'),
    ('ampId', r'^Driftwood Purple Nightmare', 'driftwood-purple-nightmare-amp'),
    ('ampId', r'^Magnatone Super 59', 'magnatone-super-fifty-nine-m-80'),
    ('ampId', r'^Blackstar HT-1$', 'blackstar-ht-1r'),
    ('ampId', r'^Blackstar HT-40$', 'blackstar-ht-club-40'),
    ('ampId', r'^Peavey Classic 30', 'peavey-classic-30'),
    ('ampId', r'^Mesa/Boogie Lone Star', 'mesa-boogie-lone-star-2x12'),
    ('ampId', r'^EVH 5150 ?III', 'evh-5150iii-50w-6l6'),
    ('ampId', r'^Friedman BE-100', 'friedman-be-100-deluxe'),
    ('ampId', r'^Friedman Dirty Shirley$', 'friedman-dirty-shirley-amp'),
    ('ampId', r'^Peavey 6534\+', 'peavey-6534-plus'),
    ('ampId', r'^Peavey JSX$', 'peavey-jsx'),
    ('ampId', r'^Mesa/Boogie Mini Rectifier', 'mesa-boogie-mini-rectifier-twenty-five'),
    ('ampId', r'^Mesa/Boogie Mark IV$', 'mesa-boogie-mark-iv'),
    ('ampId', r'^Mesa/Boogie Mark V$', 'mesa-boogie-mark-v-amp'),
    ('ampId', r'^Fender Blues Deluxe$', 'fender-blues-deluxe-reissue'),
    ('ampId', r'^Mesa/Boogie Mark IIC\+', 'mesa-boogie-mark-iic-plus'),
    ('ampId', r'^Fryette Deliverance 120', 'fryette-deliverance-120'),
    ('cabId', r'1960AV', 'marshall-1960av'),
]
# extra links by the settings text (e.g. the cab used in an amp+cab capture)
SETTING_LINKS = [('cabId', r'1960AV', 'marshall-1960av')]


def slug(s):
    s = re.sub(r'[^a-z0-9]+', '-', (s or '').lower().replace('+', ' plus ')).strip('-')
    return re.sub(r'-+', '-', s)


def wav_info(buf):
    if buf[:4] != b'RIFF' or buf[8:12] != b'WAVE': return None
    i, fmt, data = 12, None, None
    while i + 8 <= len(buf):
        cid, size = buf[i:i + 4], struct.unpack('<I', buf[i + 4:i + 8])[0]
        if cid == b'fmt ': fmt = buf[i + 8:i + 8 + size]
        if cid == b'data': data = (i + 8, size)
        i += 8 + size + (size & 1)
    if not fmt or not data: return None
    tag, ch, sr, _, align, bits = struct.unpack('<HHIIHH', fmt[:16])
    if tag == 0xFFFE and len(fmt) >= 26: tag = struct.unpack('<H', fmt[24:26])[0]
    return dict(format='float' if tag == 3 else 'pcm', channels=ch, sampleRate=sr, bitsPerSample=bits,
                lengthSamples=data[1] // align, data=data)


def to16(buf):
    """24-bit PCM WAV -> 16-bit PCM WAV (rounded, clipped)."""
    import numpy as np
    w = wav_info(buf)
    assert w['format'] == 'pcm' and w['bitsPerSample'] == 24
    off, size = w['data']
    b = np.frombuffer(buf[off:off + size - size % 3], dtype=np.uint8).reshape(-1, 3).astype(np.int32)
    v = b[:, 0] | (b[:, 1] << 8) | (b[:, 2] << 16)
    v = np.where(v >= 1 << 23, v - (1 << 24), v)
    v = np.clip(np.round(v / 256.0), -32768, 32767).astype('<i2').tobytes()
    ch, sr = w['channels'], w['sampleRate']
    fmt = struct.pack('<HHIIHH', 1, ch, sr, sr * ch * 2, ch * 2, 16)
    return b'RIFF' + struct.pack('<I', 4 + 8 + 16 + 8 + len(v)) + b'WAVE' + b'fmt ' + struct.pack('<I', 16) + fmt + b'data' + struct.pack('<I', len(v)) + v


def gear_ids():
    cat = json.load(open(os.path.join(R, 'catalog.json')))
    load = lambda p: json.load(open(os.path.join(R, 'incoming', p))) if os.path.exists(os.path.join(R, 'incoming', p)) else []
    return cat, {'pedalId': {p['id'] for p in cat['pedals'] + load('pedals.json')},
                 'ampId': {a['id'] for a in load('amps.json')}, 'cabId': {c['id'] for c in load('cabs.json')}}


def links_for(brand, model, settings, ids, missing):
    name = ((brand or '') + ' ' + (model or '')).strip()
    out = {}
    for key, rx, gid in LINKS:
        if key not in out and gid and re.search(rx, name):
            if gid in ids[key]: out[key] = gid
            else: missing[gid] += 1
    for key, rx, gid in SETTING_LINKS:
        if key not in out and re.search(rx, settings or '') and gid in ids[key]: out[key] = gid
    return out


def main():
    cat, ids = gear_ids()
    existing = {s['id'] for s in cat['sounds']}
    man = json.load(open(MG + '/snd/manifest.json'))
    missing = collections.Counter()
    out, files, seen = [], {}, set()
    skipped = collections.Counter()
    for x in man:
        src, kind = x['source'], x['kind']
        pack = PACK[src]
        stem = os.path.splitext(os.path.basename(x['path'] or x['model']))[0]
        if pack == 'tcbtcb' and re.search(r'-a2$', stem, re.I): skipped['tcbtcb A2 copy'] += 1; continue
        name = slug(stem)
        if pack == 'volum': name = slug('%s %s %s' % (x['brand'] or '', x['model'], stem))
        if pack in ('hopkins',): name = slug('%s %s' % (x['model'], x['settings'] or stem))
        sid = '%s-%s-%s' % ('ir' if kind == 'ir' else kind, pack, name)
        sid = re.sub(r'-+', '-', sid)[:96].strip('-')
        base, n = sid, 2
        while sid in seen or sid in existing: sid = '%s-%d' % (base, n); n += 1
        seen.add(sid)
        notes = [x['note']] if x.get('note') else []
        s = dict(id=sid, kind=kind, format=x['format'], gear=x['gear'], brand=x.get('brand'), model=x['model'],
                 settings=x.get('settings') or '', instrument=x.get('instrument') or 'guitar')
        if s['brand'] is None: del s['brand']
        for k in ('speakers', 'mic'):
            if x.get(k): s[k] = x[k]
        store = x['redistributable'] and x.get('local')
        if store and kind == 'ir' and x.get('channels') == 4: store = False; notes.append('4-channel (ambisonic) file: linked, not stored.')
        if store and pack in ('smartguitaramp', 'smartguitarpedal'):
            store = False; s['format'] = 'smartamp-wavenet-json'
            notes.append('SmartAmp WaveNet JSON, not the Proteus model_data format: needs its own loader.')
        if store:
            buf = open(x['local'], 'rb').read()
            if pack == 'hopkins':
                buf = to16(buf); notes.append('Converted from 24-bit to 16-bit PCM for this library.')
            rel = 'sounds/%s/%s/%s%s' % (kind, pack, sid, EXT[kind])
            files[rel] = buf
            s['path'] = rel
        elif x.get('rawUrl') or x.get('archiveUrl') and x['redistributable']:
            s['url'] = x.get('rawUrl') or x['archiveUrl']
            if not x.get('rawUrl'): s['manual'] = True; notes.append('Download the zip and pick the file named in settings.')
        else:
            s['url'] = x['pageUrl']; s['manual'] = True
        if kind == 'ir':
            if s.get('path'):
                w = wav_info(files[s['path']])
                s.update(sampleRate=w['sampleRate'], channels=w['channels'], bitsPerSample=w['bitsPerSample'],
                         sampleFormat=w['format'], lengthSamples=w['lengthSamples'])
            elif x.get('sampleRate'):
                s.update(sampleRate=x['sampleRate'], channels=x['channels'], bitsPerSample=x['bitsPerSample'])
        else:
            if x.get('local') and os.path.exists(x['local']):
                j = json.load(open(x['local']))
                if kind == 'nam':
                    s['sampleRate'] = j.get('sample_rate') or (j.get('metadata') or {}).get('sample_rate') or 48000
                    s['architecture'] = j.get('architecture')
                    if j.get('architecture') == 'SlimmableContainer':
                        notes.append('NAM A2 "SlimmableContainer" model: needs NAM core 0.7 or newer.')
                elif 'model_data' in j:
                    md = j['model_data']; s['sampleRate'] = md.get('sample_rate') or 44100
                    s['architecture'] = '%s-%s' % (md.get('unit_type', 'LSTM'), md.get('hidden_size'))
                else:
                    s['sampleRate'] = 44100; s['architecture'] = 'WaveNet'
        s.update(license=x['license'], redistributable=bool(x['redistributable']), attribution=x['attribution'],
                 author=x['author'], sourceUrl=x['pageUrl'] or x.get('rawUrl'), pack=pack)
        if notes: s['licenseNote' if not x['redistributable'] else 'note'] = ' '.join(notes)
        if s.get('path'):
            buf = files[s['path']]
            s['bytes'] = len(buf); s['sha256'] = hashlib.sha256(buf).hexdigest()
        elif x.get('bytes'):
            s['bytes'] = x['bytes']
            if x.get('sha256'): s['sha256'] = x['sha256']
        s.update(links_for(x.get('brand'), x['model'], x.get('settings'), ids, missing))
        out.append(s)

    # copy files (and remove stale ones from an earlier run)
    for rel, buf in files.items():
        os.makedirs(os.path.dirname(os.path.join(R, rel)), exist_ok=True)
        open(os.path.join(R, rel), 'wb').write(buf)
    for kind in EXT:
        for f in glob.glob(os.path.join(R, 'sounds', kind, '*', '*')):
            rel = os.path.relpath(f, R)
            if rel not in files: os.remove(f)
    json.dump(out, open(os.path.join(R, 'incoming', 'sounds.json'), 'w'), indent=1, ensure_ascii=False)

    # gear links for the sounds already in the catalog
    retag_path = os.path.join(R, 'incoming', 'retag.json')
    retag = json.load(open(retag_path))
    retag['sounds'] = {}
    for s in cat['sounds']:
        l = links_for(s.get('brand'), s.get('model'), s.get('settings'), ids, missing)
        l = {k: v for k, v in l.items() if s.get(k) != v}
        if l: retag['sounds'][s['id']] = l
    json.dump(retag, open(retag_path, 'w'), indent=1, ensure_ascii=False)

    # CDN: each new pack folder gets a prefix; folders over the limit are split by file-name prefix
    def units(prefix, items):
        total = sum(size for _, size in items)
        if total <= SHARD_MAX or len(items) == 1: return [(prefix, total)]
        depth = len(prefix)
        groups = collections.defaultdict(list)
        for rel, size in items: groups[rel[:depth + 1]].append((rel, size))
        if len(groups) == 1: return units(prefix + items[0][0][depth], items)
        return [u for p, g in sorted(groups.items()) for u in units(p, g)]
    by_dir = collections.defaultdict(list)
    for rel, buf in files.items(): by_dir[os.path.dirname(rel) + '/'].append((rel, len(buf)))
    us = [u for d, items in sorted(by_dir.items()) for u in units(d, items)]
    bins = []
    for p, size in sorted(us, key=lambda u: -u[1]):
        for b in bins:
            if b[0] + size <= SHARD_MAX: b[0] += size; b[1].append(p); break
        else: bins.append([size, [p]])
    bins.sort(key=lambda b: min(b[1]))
    cdn_path = os.path.join(R, 'incoming', 'cdn.json')
    cdn = json.load(open(cdn_path))
    cdn['shards'] = {k: v for k, v in cdn['shards'].items() if not v.startswith('cdn-sounds-')}
    for i, (size, prefixes) in enumerate(bins, 1):
        for p in prefixes: cdn['shards'][p] = 'cdn-sounds-%d' % i
    cdn['shards'] = dict(sorted(cdn['shards'].items()))
    json.dump(cdn, open(cdn_path, 'w'), indent=1)

    c = collections.Counter((s['kind'], 'stored' if s.get('path') else 'manual' if s.get('manual') else 'linked') for s in out)
    print(len(out), 'sounds', dict(c), 'skipped', dict(skipped))
    print('stored MB', round(sum(len(b) for b in files.values()) / 1e6, 1), 'branches', [(round(b[0] / 1e6, 1), b[1]) for b in bins])
    print('links', collections.Counter(k for s in out for k in ('pedalId', 'ampId', 'cabId') if k in s),
          'retag sounds', len(retag['sounds']), 'missing ids', dict(missing))


if __name__ == '__main__':
    main()
