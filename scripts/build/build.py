import json, os, re, sys, glob, hashlib, shutil, struct, datetime, urllib.parse
sys.path.insert(0, os.path.dirname(__file__))
import classify, dsp, nam_rules, gml_tags

S = '/private/tmp/claude-501/s/710832835142/scratchpad'
R = os.path.expanduser('~/Personal/rig-library')
SND = S + '/snd'
REPOS = {}
for line in open(S + '/work/repos.txt'):
    r, b, sha = line.split()
    REPOS[r] = sha

def slug(s):
    s = s.lower().replace('+', ' plus ').replace('&', ' and ').replace("'", '')
    s = re.sub(r'[^a-z0-9]+', '-', s).strip('-')
    return re.sub(r'-+', '-', s)

def sha256(p):
    return hashlib.sha256(open(p, 'rb').read()).hexdigest()

def raw_url(repo, path):
    return 'https://raw.githubusercontent.com/%s/%s/%s' % (repo, REPOS[repo], urllib.parse.quote(path))

def page_url(repo, path):
    return 'https://github.com/%s/blob/%s/%s' % (repo, REPOS[repo], urllib.parse.quote(path))

def wav_info(p):
    b = open(p, 'rb').read()
    assert b[:4] == b'RIFF' and b[8:12] == b'WAVE', p
    i = 12; fmt = None; nbytes = None
    while i + 8 <= len(b):
        cid = b[i:i+4]; n = struct.unpack('<I', b[i+4:i+8])[0]
        if cid == b'fmt ':
            tag, ch, sr, _, align, bits = struct.unpack('<HHIIHH', b[i+8:i+24])
            if tag == 0xFFFE and n >= 40:
                tag = struct.unpack('<H', b[i+8+24:i+8+26])[0]
            fmt = (tag, ch, sr, align, bits)
        elif cid == b'data':
            nbytes = min(n, len(b) - i - 8)
        i += 8 + n + (n & 1)
    tag, ch, sr, align, bits = fmt
    return dict(sampleRate=sr, channels=ch, bitsPerSample=bits, sampleFormat='float' if tag == 3 else 'pcm', lengthSamples=nbytes // align if align else None)

sounds = []
used_ids = set()
copies = []

def add(entry, src=None, ext=None):
    sid = entry['id']
    n = 2
    while sid in used_ids:
        sid = '%s-%d' % (entry['id'], n); n += 1
    entry['id'] = sid; used_ids.add(sid)
    if src and entry.get('_commit'):
        rel = 'sounds/%s/%s.%s' % (entry['kind'], sid, ext)
        entry['path'] = rel
        copies.append((src, rel))
    if src:
        entry['bytes'] = os.path.getsize(src)
        entry['sha256'] = sha256(src)
    entry.pop('_commit', None)
    sounds.append(entry)

GPL = 'GPL-3.0'
# ---------------- GuitarML (Proteus format) ----------------
seen_hash = {}
def gml(repo, path, tag, cond, author, srcname):
    src = os.path.join(SND, repo.replace('/', '__'), path)
    h = sha256(src)
    if h in seen_hash:
        return
    seen_hash[h] = path
    d = json.load(open(src))
    md = d['model_data']
    gear, brand, model, settings, pid = tag
    stem = os.path.splitext(os.path.basename(path))[0]
    if stem in ('model_best', 'model'):
        stem = os.path.basename(os.path.dirname(path)).split('-')[0]
    n_cond = md['input_size'] - 1
    if n_cond and not cond:
        m = re.search(r'([A-Za-z]+)Knob', stem)
        cond = [ {'Vol':'volume','Dist':'distortion'}.get(m.group(1), m.group(1).lower()) ] if m else ['knob%d' % (i + 1) for i in range(n_cond)]
    sr = 48000 if '48k' in path else 44100
    e = dict(id='proteus-' + slug(srcname + '-' + stem), kind='proteus', format='guitarml-json', gear=gear, brand=brand, model=model,
             settings=settings, instrument='guitar', sampleRate=sr, conditioning=cond or [],
             architecture='LSTM-%d' % md['hidden_size'], author=author, license=GPL, redistributable=True,
             attribution='%s, from %s (GPL-3.0)' % (author, 'https://github.com/' + repo), sourceUrl=page_url(repo, path), pack=srcname, _commit=True)
    if pid: e['pedalId'] = pid
    add(e, src, 'json')

for stem, tag in gml_tags.PROTEUS.items():
    gml('GuitarML/ToneLibrary', 'Proteus/%s.json' % stem, tag, None, 'GuitarML ToneLibrary contributors', 'tonelibrary')
for stem, tag in gml_tags.NEURALPI.items():
    gml('GuitarML/ToneLibrary', 'NeuralPi/%s.json' % stem, tag, None, 'GuitarML ToneLibrary contributors', 'tonelibrary-neuralpi')
for (repo, path), (tag, cond) in gml_tags.OTHER.items():
    gml(repo, path, tag, cond, 'Keith Bloemer (GuitarML)' if 'Automated' not in repo else 'Alec Wright et al. / GuitarML', repo.split('/')[1].lower())

# ---------------- AIDA-X ----------------
for f in sorted(glob.glob(SND + '/mod-audio__mod-neural-amp/models/*.json')):
    stem = os.path.basename(f)[:-5]
    d = json.load(open(f))
    key = next(k for k in gml_tags.MODAMP if k in stem)
    brand, model = gml_tags.MODAMP[key]
    settings = stem.replace('AMP ', '').replace(key, '').strip()
    add(dict(id='aidax-' + slug(brand + ' ' + model + ' ' + settings), kind='aidax', format='aidax-json', gear='amp', brand=brand, model=model,
             settings=settings, instrument='guitar', sampleRate=int(d.get('samplerate', 48000)), author=d.get('author', 'AIDA DSP'),
             license=GPL, redistributable=True, attribution='AIDA DSP, from https://github.com/mod-audio/mod-neural-amp (GPL-3.0)',
             sourceUrl=page_url('mod-audio/mod-neural-amp', 'models/' + os.path.basename(f)), pack='mod-neural-amp', _commit=True), f, 'json')
for f in sorted(glob.glob(SND + '/AidaDSP__aidadsp-lv2/models/*/*.json')):
    rel = os.path.relpath(f, SND + '/AidaDSP__aidadsp-lv2')
    d = json.load(open(f)); md = d.get('metadata', {})
    stem = os.path.basename(f)[:-5]
    settings = stem.replace('tw40_', '').replace('_deerinkstudios', '').replace('_', ' ')
    add(dict(id='aidax-egnater-tweaker-40-' + slug(settings), kind='aidax', format='aidax-json', gear='amp', brand='Egnater', model='Tweaker 40',
             settings=settings + (' (%s)' % md['style'] if md.get('style') else ''), instrument='guitar', sampleRate=int(md.get('samplerate', 48000)),
             author='deer ink studios', license='CC-BY-NC-ND-4.0', redistributable=False,
             licenseNote='Per-file metadata says CC BY-NC-ND 4.0 although the hosting repo is GPL-3.0; not copied here, loaded from the original URL.',
             attribution='deer ink studios, via https://github.com/AidaDSP/aidadsp-lv2', url=raw_url('AidaDSP/aidadsp-lv2', rel),
             sourceUrl=page_url('AidaDSP/aidadsp-lv2', rel), pack='aidadsp-lv2'), f)

# ---------------- NAM ----------------
for f in sorted(glob.glob(SND + '/pelennor2170__NAM_models/*.nam')):
    name = os.path.basename(f); stem = name[:-4]
    t, commit = nam_rules.tag(stem)
    d = json.load(open(f))
    short = re.sub(r'[-_ ]*ESR[-_ ]*[0-9][0-9.,]*', '', stem)
    short = re.sub(r'[-_ ]ESR[0-9][0-9.,]*', '', short)
    e = dict(id='nam-' + slug(short)[:110].strip('-'), kind='nam', format='nam', gear=t['gear'], brand=t.get('brand'), model=t.get('model'),
             settings=t['settings'], instrument=t.get('instrument', 'guitar'), sampleRate=int(d.get('sample_rate') or 48000),
             architecture=d.get('architecture'), author=t['author'] + ' (NAM Facebook group)', license=GPL, redistributable=True,
             attribution='%s, NAM community collection https://github.com/pelennor2170/NAM_models (GPL-3.0)' % t['author'],
             sourceUrl=page_url('pelennor2170/NAM_models', name), pack='pelennor2170/NAM_models', _commit=commit)
    if not commit:
        e['url'] = raw_url('pelennor2170/NAM_models', name)
    if t.get('pedalId'): e['pedalId'] = t['pedalId']
    if t.get('clone'): e['clone'] = True
    if t.get('software'): e['note'] = 'captured from a software/modeler amp, not real hardware'
    add(e, f, 'nam')

# ---------------- IR: Voxengo ----------------
VOX = SND + '/voxengo/x'
for f in sorted(glob.glob(VOX + '/*.wav')):
    stem = os.path.basename(f)[:-4]
    cab = stem.startswith('Direct Cabinet')
    wi = wav_info(f)
    add(dict(id='ir-voxengo-' + slug(stem), kind='ir', format='wav', gear='cab-ir' if cab else 'reverb-ir', brand='Voxengo',
             model='Impulse Modeler: ' + stem, settings='', instrument='guitar', **wi, author='Aleksey Vaneev (Voxengo)',
             license='LicenseRef-Voxengo-IR', redistributable=True,
             licenseNote='Free for any use incl. commercial; may be redistributed only free of charge, unaltered, as the complete set, with the notice in LICENSES/Voxengo-IMreverbs.txt. Do not sell or profit from distributing them.',
             attribution='Impulse responses by Aleksey Vaneev, Voxengo (https://www.voxengo.com/impulses/). Aleksey Vaneev retains exclusive ownership.',
             sourceUrl='https://www.voxengo.com/impulses/', pack='voxengo-imreverbs', _commit=True), f, 'wav')

# ---------------- IR: Wikimedia Commons (Soundwoofer) ----------------
COM = [
 ('Rocksta_Reactions_Marshall_1960VB_SM57_A_0_0_0.wav', 'SM57, position A 0/0/0 (Rocksta Reactions capture)'),
 ('Marshall_1960VB_B5_Left_A_230_200_320.wav', 'B5 left speaker, position A 230/200/320'),
]
for fn, settings in COM:
    f = SND + '/commons/' + fn
    add(dict(id='ir-commons-' + slug(fn[:-4]), kind='ir', format='wav', gear='cab-ir', brand='Marshall', model='1960VB 4x12', settings=settings,
             instrument='guitar', **wav_info(f), author='Soundwoofer', license='CC-BY-SA-4.0', redistributable=True,
             attribution='Soundwoofer (soundwoofer.com), via Wikimedia Commons, CC BY-SA 4.0',
             sourceUrl='https://commons.wikimedia.org/wiki/File:' + fn, pack='wikimedia-commons', _commit=True), f, 'wav')

# ---------------- IR: deer ink studios (url only) ----------------
for f in sorted(glob.glob(SND + '/AidaDSP__aidadsp-lv2/irs/*/*.wav')):
    rel = os.path.relpath(f, SND + '/AidaDSP__aidadsp-lv2'); stem = os.path.basename(f)[:-4]
    pos, mic = stem.split('-')[1], stem.split('-')[2]
    micname = {'opus87': 'Beyerdynamic Opus 87', 'sene935': 'Sennheiser e935', 'audix': 'Audix i5'}.get(mic, mic)
    add(dict(id='ir-deerink-' + slug(stem.replace('-deerinkstudios', '')), kind='ir', format='wav', gear='cab-ir', brand='Celestion', model='Vintage 30 speaker cab',
             settings='%s, mic %s' % (pos, micname), instrument='guitar', **wav_info(f), author='deer ink studios',
             license='CC-BY-NC-ND-4.0 (assumed, same author as the AIDA-X models)', redistributable=False,
             attribution='deer ink studios, via https://github.com/AidaDSP/aidadsp-lv2', url=raw_url('AidaDSP/aidadsp-lv2', rel),
             sourceUrl=page_url('AidaDSP/aidadsp-lv2', rel), pack='aidadsp-lv2'), f)

# ---------------- IR: OpenAIR etc. via Reverb.js ----------------
def rj_license(txt):
    t = txt.lower()
    if 'non-commercial no derivatives' in t: return 'CC-BY-NC-ND', False
    if 'non-commercial share alike' in t: return 'CC-BY-NC-SA', False
    if 'public domain' in t: return 'CC0-1.0', True
    if 'by-sa/3.0' in t: return 'CC-BY-SA-3.0', True
    if 'attribution share alike' in t: return 'CC-BY-SA', True
    if 'attribution creative commons' in t: return 'CC-BY', True
    return 'unknown', False
RJ = S + '/reverbjs'
for f in sorted(glob.glob(SND + '/andigamesandmusic__Reverb.js/Library/*.wav')):
    stem = os.path.basename(f)[:-4]
    att = open('%s/%s.attribution.txt' % (RJ, stem), encoding='utf-8', errors='replace').read().strip()
    lic, ok = rj_license(att)
    m = re.search(r'https?://www\.openairlib\.net/\S+', att)
    words = re.sub(r'([a-z])([A-Z0-9])', r'\1 \2', stem)
    gear = 'reverb-ir'; brand = None; model = ('OpenAIR: ' if m else '') + words
    author = 'OpenAIR library (University of York) contributors' if m else 'Andi (Reverb.js)'
    if stem == 'MidiverbMark2Preset29': brand, model = 'Alesis', 'Midiverb II (preset 29)'
    if stem == 'InsidePiano': model = 'Inside a Yamaha baby grand piano (damper down)'
    first = att.split('\n')[0][:300]
    commit = ok and os.path.getsize(f) <= 1_500_000
    rel = 'Library/' + os.path.basename(f)
    e = dict(id='ir-' + ('openair-' if m else 'reverbjs-') + slug(words), kind='ir', format='wav', gear=gear, brand=brand, model=model, settings='',
             instrument='guitar', **wav_info(f), author=author, license=lic, redistributable=ok,
             attribution=(('OpenAIR, %s' % m.group(0)) if m else 'Andi, Reverb.js (%s)' % 'https://github.com/andigamesandmusic/Reverb.js') + ', ' + lic,
             sourceUrl=m.group(0) if m else page_url('andigamesandmusic/Reverb.js', rel), mirrorUrl=page_url('andigamesandmusic/Reverb.js', rel),
             pack='reverb.js', _commit=commit)
    if not commit:
        e['url'] = raw_url('andigamesandmusic/Reverb.js', rel)
    if not ok:
        e['licenseNote'] = 'Non-commercial licence: not copied here; usable only in a non-commercial context.'
    add(e, f, 'wav')

# ---------------- manual (page links only) ----------------
MANUAL = [
 ('ir-pack-kalthallen-cabs', 'cab-ir', 'Kalthallen', 'Kalthallen Cabs free IR library (various 1x12-4x12 cabs)', 'https://cabs.kalthallen.de/', 'Free download; redistribution not granted'),
 ('ir-pack-gods-cab', 'cab-ir', 'Wilkinson Audio', "God's Cab (Mesa 4x12 Oversized, 500+ IRs)", 'https://wilkinsonaudio.com/products/gods-cab', 'Free download; redistribution not granted'),
 ('ir-pack-origin-effects', 'cab-ir', 'Origin Effects', 'IR Cab Library (6 cabs used to develop the Revival/Deluxe pedals)', 'https://origineffects.com/product/ir-cab-library/', 'Free download from the maker; redistribution not granted'),
 ('ir-pack-ml-sound-lab-best-ir', 'cab-ir', 'ML Sound Lab', 'Best IR In The World (free)', 'https://ml-sound-lab.com/products/best-ir-in-the-world', 'Free download; redistribution not granted'),
 ('ir-pack-echothief', 'reverb-ir', 'EchoThief', 'EchoThief impulse response library (real spaces)', 'https://www.echothief.com/', 'Derivative works allowed; other uses need the author\'s permission'),
 ('ir-pack-freesound-cc0', 'reverb-ir', None, 'Freesound impulse responses (filter by licence: Creative Commons 0)', 'https://freesound.org/search/?q=impulse+response&f=license:%22Creative+Commons+0%22', 'Per-file licence; CC0 files may be redistributed (download needs a free account)'),
 ('proteus-pack-guitarml-tonelibrary', 'amp', 'GuitarML', 'GuitarML ToneLibrary web page (more Proteus/NeuralPi models)', 'https://guitarml.com/tonelibrary/tonelib-pro.html', 'Models are GPL-3.0; the bundled ones above come from the same library'),
]
for sid, gear, brand, model, url, note in MANUAL:
    kind = 'proteus' if sid.startswith('proteus') else 'ir'
    sounds.append(dict(id=sid, kind=kind, format='guitarml-json' if kind == 'proteus' else 'wav', gear=gear, brand=brand, model=model, settings='',
                       instrument='guitar', manual=True, url=url, author=brand or 'various', license='see source page', redistributable=False,
                       licenseNote=note, attribution='See ' + url, sourceUrl=url, pack=sid))

# ---------------- pedals ----------------
layouts = json.load(open(S + '/layouts/all.json'))
from PIL import Image  # noqa
pedals = []
for x in classify.sel:
    pid = x['Image'][:-4]
    cat = classify.category(x)
    im = Image.open(os.path.join(R, 'pedals', pid + '.png'))
    p = dict(id=pid, brand=x['Brand'], name=x['Name'], category=cat, image='pedals/%s.png' % pid,
             imageWidthPx=im.width, imageHeightPx=im.height,
             imageSource=dict(source='Pedal Playground', url='https://github.com/PedalPlayground/pedalplayground/blob/beta/public/images/pedals/' + x['Image'],
                              credit='Pedal Playground community image set (pedalplayground.com); product photo by the manufacturer. Trimmed and resized to <=400 px.'),
             widthIn=x['Width'], heightIn=x['Height'], controls=layouts.get(pid), dsp=dsp.dsp_for(pid, cat), captures=[])
    pedals.append(p)
pedals.sort(key=lambda p: (p['brand'].lower(), p['name'].lower()))
pmap = {p['id']: p for p in pedals}
for s in sounds:
    if s.get('pedalId'):
        assert s['pedalId'] in pmap, s['pedalId']
        pmap[s['pedalId']]['captures'].append(s['id'])
        if s['pedalId'] in pmap and s['instrument'] == 'guitar' and pmap[s['pedalId']]['category'] in ('bass-preamp',):
            s['instrument'] = 'bass'

# instrument fix for bass pedals' captures and bass gear
for s in sounds:
    if s['gear'] == 'bass': s['instrument'] = 'bass'

# ---------------- write ----------------
for sub in ('nam', 'aidax', 'proteus', 'ir'):
    d = os.path.join(R, 'sounds', sub)
    if os.path.isdir(d): shutil.rmtree(d)
    os.makedirs(d)
for src, rel in copies:
    shutil.copyfile(src, os.path.join(R, rel))

ORDER = ['id', 'kind', 'format', 'gear', 'brand', 'model', 'settings', 'instrument', 'path', 'url', 'manual', 'sampleRate', 'channels', 'bitsPerSample', 'sampleFormat',
         'lengthSamples', 'architecture', 'conditioning', 'pedalId', 'clone', 'note', 'license', 'redistributable', 'licenseNote', 'attribution', 'author',
         'sourceUrl', 'mirrorUrl', 'pack', 'bytes', 'sha256']
def ordered(s):
    o = {k: s[k] for k in ORDER if k in s and s[k] is not None}
    extra = set(s) - set(ORDER)
    assert not extra, extra
    return o
cat = dict(version=1, generatedAt=datetime.datetime.now(datetime.timezone.utc).replace(microsecond=0).isoformat().replace('+00:00', 'Z'),
           cdn=dict(primary='https://cdn.jsdelivr.net/gh/3x-haust/rig-library@{ref}/{path}',
                    shards={'catalog.json': 'cdn-pedals', 'pedals/': 'cdn-pedals', 'sounds/nam/': 'cdn-models', 'sounds/aidax/': 'cdn-models',
                            'sounds/proteus/': 'cdn-models', 'sounds/ir/': 'cdn-ir'},
                    fallback='https://raw.githubusercontent.com/3x-haust/rig-library/main/{path}',
                    note='jsDelivr refuses GitHub packages over 50 MB, so each folder is served from a smaller branch (ref) that mirrors main. Pick the ref by the longest matching prefix of the path.'),
           pedals=pedals, sounds=[ordered(s) for s in sounds])
json.dump(cat, open(os.path.join(R, 'catalog.json'), 'w'), indent=1, ensure_ascii=False)
open(os.path.join(R, 'catalog.json'), 'a').write('\n')

import collections
c = collections.Counter((s['kind'], 'committed' if s.get('path') else ('manual' if s.get('manual') else 'url')) for s in sounds)
print(len(pedals), 'pedals;', sum(1 for p in pedals if p['controls']), 'with controls;', sum(1 for p in pedals if p['captures']), 'with captures')
print(sorted(c.items()))
