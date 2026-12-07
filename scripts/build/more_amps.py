"""Builds incoming/amps.json and incoming/cabs.json and copies the photos into amps/ and cabs/.

Inputs (scratch dir):
  amps/manifest-*.json   one entry per amp or cab: product data, photo source and licence, real size
                         (photos: straight front view, background removed, cropped, <= 800 px wide)
  annot/parts/part-*.json  control layouts keyed by image id (<amp id>, or <amp id>-panel for top-panel amps),
                         same schema as pedal controls, positions relative to that image
"""
import json, os, glob, shutil, collections
from PIL import Image

MG = '/private/tmp/claude-501/s/710832835142/scratchpad/more-gear'
R = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
AMP_KEYS = ['id', 'brand', 'name', 'instrument', 'format', 'voicing', 'watts', 'channels', 'speakers', 'speakerModel', 'back', 'panelOn']
CAB_KEYS = ['id', 'brand', 'name', 'instrument', 'speakers', 'speakerModel', 'back', 'watts']


def src_path(p):
    if p.startswith('M/'): p = MG + '/amps/' + p[2:]
    return p if os.path.isabs(p) else os.path.join(MG, 'amps', p)


def photo(dst_rel, p, max_w=800):
    dst = os.path.join(R, dst_rel)
    with Image.open(src_path(p)) as im:
        if im.width <= max_w:
            shutil.copyfile(src_path(p), dst); return im.width, im.height
        im = im.convert('RGBA')
        im = im.resize((max_w, round(im.height * max_w / im.width)), Image.LANCZOS)
        im.save(dst, optimize=True)
        return im.width, im.height


def main():
    controls = {}
    for f in sorted(glob.glob(MG + '/annot/parts/part-*.json')):
        controls.update(json.load(open(f)))
    # some amps share a name with a pedal of the same brand (Friedman Dirty Shirley, Diezel VH4 ...): ids stay unique
    cat = json.load(open(os.path.join(R, 'catalog.json')))
    pedal_ids = {p['id'] for p in cat['pedals'] + json.load(open(os.path.join(R, 'incoming', 'pedals.json')))}
    amps, cabs, seen = [], [], set()
    for f in sorted(glob.glob(MG + '/amps/manifest-*.json')):
        for x in json.load(open(f)):
            if x['id'] in seen: print('skipped second entry for', x['id'], 'in', os.path.basename(f)); continue
            seen.add(x['id'])
            src_id = x['id']
            if x['id'] in pedal_ids: x = dict(x, id=x['id'] + ('-amp' if x['kind'] == 'amp' else '-cab'))
            d = 'amps' if x['kind'] == 'amp' else 'cabs'
            os.makedirs(os.path.join(R, d), exist_ok=True)
            e = {k: x[k] for k in (AMP_KEYS if d == 'amps' else CAB_KEYS) if x.get(k) is not None}
            e['image'] = '%s/%s.png' % (d, x['id'])
            e['imageWidthPx'], e['imageHeightPx'] = photo(e['image'], x['image'])
            e['imageSource'] = x['imageSource']
            if x.get('panel'):
                rel = '%s/%s-panel.png' % (d, x['id'])
                w, h = photo(rel, x['panel']['image'])
                e['panel'] = dict(image=rel, imageWidthPx=w, imageHeightPx=h, imageSource=x['panel']['imageSource'])
            for k in ('widthIn', 'heightIn', 'depthIn', 'sizeSource'):
                if x.get(k) is not None: e[k] = x[k]
            if x.get('sizeEstimated') or x.get('sizeSource') == 'estimated': e['sizeEstimated'] = True
            if d == 'amps':
                key = src_id + '-panel' if x.get('panel') else src_id
                c = controls.get(key) or controls.get(x['id'] + ('-panel' if x.get('panel') else ''))
                e['controls'] = c if c else None
                if c: e['controlsOn'] = 'panel' if x.get('panel') else 'image'
            e['captures'] = []
            if x.get('note'): e['note'] = x['note']
            (amps if d == 'amps' else cabs).append(e)
    keep = {os.path.basename(e['image']) for e in amps + cabs} | {os.path.basename(e['panel']['image']) for e in amps + cabs if e.get('panel')}
    for d in ('amps', 'cabs'):
        for fn in os.listdir(os.path.join(R, d)):
            if fn not in keep: os.remove(os.path.join(R, d, fn))
    key = lambda e: (e['brand'].lower(), e['name'].lower())
    json.dump(sorted(amps, key=key), open(os.path.join(R, 'incoming', 'amps.json'), 'w'), indent=1, ensure_ascii=False)
    json.dump(sorted(cabs, key=key), open(os.path.join(R, 'incoming', 'cabs.json'), 'w'), indent=1, ensure_ascii=False)
    print('amps', len(amps), collections.Counter(a['instrument'] for a in amps), 'with controls', sum(1 for a in amps if a.get('controls')))
    print('cabs', len(cabs), collections.Counter(c['instrument'] for c in cabs))
    # jsDelivr: amps/ and cabs/ share cdn-amps while they fit in 40 MB, otherwise cabs/ moves to cdn-cabs
    size = {d: sum(os.path.getsize(os.path.join(R, d, f)) for f in os.listdir(os.path.join(R, d))) for d in ('amps', 'cabs')}
    cdn_path = os.path.join(R, 'incoming', 'cdn.json')
    cdn = json.load(open(cdn_path))
    cdn['shards']['amps/'] = 'cdn-amps'
    cdn['shards']['cabs/'] = 'cdn-amps' if size['amps'] + size['cabs'] <= 40e6 else 'cdn-cabs'
    json.dump(cdn, open(cdn_path, 'w'), indent=1)
    print('photo MB', {d: round(v / 1e6, 1) for d, v in size.items()}, '-> cabs/ in', cdn['shards']['cabs/'])
    renamed = [a['id'] for a in amps + cabs if a['id'].endswith(('-amp', '-cab'))]
    if renamed: print('renamed (id taken by a pedal):', renamed)


if __name__ == '__main__':
    main()
