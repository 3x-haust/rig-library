"""Writes the CREDITS.md parts for incoming/ (new pedal, amp and cab photos, new sound packs).
The generated text sits between <!-- more-gear:NAME --> and <!-- /more-gear:NAME --> markers, so it can be rerun."""
import json, os, re, collections

R = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
load = lambda p: json.load(open(os.path.join(R, 'incoming', p)))
LIC = {'MIT': 'LICENSES/MIT-notices.txt', 'CC-BY-4.0': 'LICENSES/CC-BY-4.0.txt', 'CC0-1.0': 'LICENSES/CC0-1.0.txt',
       'GPL-2.0-or-later': 'LICENSES/GPL-2.0-or-later.txt', 'CC-BY-2.0': 'LICENSES/CC-BY-2.0.txt',
       'CC-BY-SA-2.0': 'LICENSES/CC-BY-SA-2.0.txt', 'CC-BY-SA-3.0': 'LICENSES/CC-BY-SA-3.0.txt',
       'CC-BY-SA-3.0-DE': 'LICENSES/CC-BY-SA-3.0-DE.txt', 'CC-BY-SA-4.0': 'LICENSES/CC-BY-SA-4.0.txt', 'Apache-2.0': None}
PACKS = {
    'volum': ('VoLum NAM captures by Lum (Steffen Dangmann)', 'https://github.com/guitarlum/VoLum',
              'Amps captured at several gain settings, without a cab and through G12, G12-65 and V30 cabs, plus a few pedals. These are NAM A2 ("SlimmableContainer") files and need NAM core 0.7 or newer.'),
    'tcbtcb': ('nam-captures by Thad Brown (tcbtcb)', 'https://github.com/tcbtcb/nam-captures',
               "The author's own pedals. Only the A1 (standard WaveNet) copy of each capture is kept; the A2 copies are the same captures in the newer format."),
    'neuralaudio': ('NeuralAudio test models by Mike Oliphant', 'https://github.com/mikeoliphant/NeuralAudio', 'BOSS SD-1 at several network sizes.'),
    'nam-plugin': ('NeuralAmpModelerPlugin example model by Steven Atkinson', 'https://github.com/sdatkinson/NeuralAmpModelerPlugin', ''),
    'dotcharter': ("Steven Atkinson's early models, converted to .nam by DotCharter", 'https://github.com/SomeeName/DotCharter',
                   'The originals are in NeuralAmpModelerPlugin (MIT); DotCharter marks the converted files MIT.'),
    'worldsbestbasstone': ('WorldsBestBassTone by Joel A. Jaffe', 'https://github.com/joeljaffesd/WorldsBestBassTone', ''),
    'nam-profiles-colab': ('nam-profiles-colab by Muhammed Yeter', 'https://github.com/muhammed-yeter/nam-profiles-colab', ''),
    'neuralseed': ('GuitarML NeuralSeed', 'https://github.com/GuitarML/NeuralSeed', ''),
    'smartguitaramp': ('GuitarML SmartGuitarAmp', 'https://github.com/GuitarML/SmartGuitarAmp', 'SmartAmp WaveNet JSON; linked, not copied.'),
    'smartguitarpedal': ('GuitarML SmartGuitarPedal', 'https://github.com/GuitarML/SmartGuitarPedal', 'SmartAmp WaveNet JSON; linked, not copied.'),
    'rustortion': ('Jesterdyne and Freesound cabinet IRs, as collected in rustortion', 'https://github.com/OpenSauce/rustortion',
                   'Each file keeps its Freesound licence (CC0 or CC BY 4.0); see `attribution` per file.'),
    'freerig': ("Jester Dyne Productions IR packs (Brutal and Emerald), as included in FreeRig", 'https://github.com/Vettahead/FreeRig', 'CC0 per the packs\' own handbooks.'),
    'guitarix': ('guitarix IRs', 'https://github.com/brummer10/guitarix', 'BestPlugins "amp tone" IRs and the Great Hall reverb IR shipped with guitarix.'),
    'rakarrack': ('Rakarrack Convolotron IRs, from rakarrack-plus', 'https://github.com/Stazed/rakarrack-plus', ''),
    'adventurekid': ('Adventure Kid IRs by Kristoffer Ekstrand', 'https://www.adventurekid.se/akrt/free-reverb-impulse-responses/',
                     'AK-SPKRS (amp and speaker cabinets, named by style only) and AK-SROOMS (small rooms), from the zips on the author\'s page.'),
    'toobamp': ('OpenAIR room IRs as packaged in ToobAmp', 'https://github.com/rerdavies/ToobAmp', '4-channel (ambisonic) files; linked, not copied.'),
    'hopkins': ('Hopkins IR Library by Greg Hopkins (Hopkins Media Services)', 'https://hopkinsmedia.services/ir.html',
                'EMT 140, Ecoplate and AKG BX 20 E reverbs, Lexicon 480L, 300 and PCM60, Yamaha REV7, and rooms at MTSU. The download page grants "Creative Commons Attribution" (version 4.0 per the notice PiPedal ships with one of these files). '
                'Converted here from 24-bit to 16-bit PCM; nothing else changed.'),
}


def block(name, text, s):
    a, b = '<!-- more-gear:%s -->' % name, '<!-- /more-gear:%s -->' % name
    new = '%s\n%s\n%s' % (a, text.strip(), b)
    if a in s: return re.sub(re.escape(a) + '.*?' + re.escape(b), lambda m: new, s, flags=re.S)
    return None


def main():
    p = os.path.join(R, 'CREDITS.md')
    s = open(p).read()
    pedals = load('pedals.json')
    src = collections.Counter('fork' if p['imageSource']['source'].startswith('Pedal Playground fork') else 'pp' for p in pedals)
    forks = sorted({p['imageSource']['source'].replace('Pedal Playground fork ', '') for p in pedals if p['imageSource']['source'].startswith('Pedal Playground fork')})
    photos = ('The pedals in `incoming/pedals.json` (%d) come from the same image set: %d from Pedal Playground `beta` and %d that exist only in '
              'Pedal Playground forks (%s). They were processed the same way (trimmed, 100 px per inch, at most 400 px wide, 256-colour palette '
              'with alpha); photos with a plain light background were made transparent, keeping the pedal\'s own face intact. Sizes come from '
              'the matching `pedals.json`. Each `imageSource.url` points at the original file.' % (len(pedals), src['pp'], src['fork'], ', '.join(forks)))
    amps, cabs = load('amps.json'), load('cabs.json')
    by_src, commons = collections.Counter(), []
    for g in amps + cabs:
        for im in [g['imageSource']] + ([g['panel']['imageSource']] if g.get('panel') else []):
            if im['source'] == 'Wikimedia Commons': commons.append((g['id'], im))
            else: by_src[re.sub(r' website.*', '', im['source'])] += 1
    lines = ['## Amp and cabinet photos (`amps/`, `cabs/`)', '',
             'Straight front views, cut out, cropped and resized to at most 800 px wide (perspective corrected where the photo was slightly angled). '
             'Sizes are the maker\'s published dimensions (`sizeSource`); `sizeEstimated` marks the few measured from the photo. '
             'Control layouts (`controls`) were written for this repository.', '',
             'Manufacturer product photos, from each maker\'s website (credited per file in `imageSource`), used the same way as the pedal photos: '
             + ', '.join('%s (%d)' % kv for kv in sorted(by_src.items())) + '. They remain the property of their makers; brand names and trademarks belong '
             'to their owners, and this project is not affiliated with any of them.', '',
             'Photos from Wikimedia Commons, under their own licences:', '']
    for gid, im in commons:
        lic = im['license']
        link = ' ([text](%s))' % LIC[lic] if LIC.get(lic) else ''
        lines.append('- `%s`: %s, %s%s, <%s>' % (gid, im['credit'], lic, link, im.get('url')))
    amp_text = '\n'.join(lines)

    sounds = load('sounds.json')
    by_pack = collections.defaultdict(list)
    for x in sounds: by_pack[x['pack']].append(x)
    out = []
    for pack, (title, url, note) in PACKS.items():
        xs = by_pack.get(pack)
        if not xs: continue
        lic = sorted({x['license'] for x in xs})
        lic_s = ', '.join('%s%s' % (l, ' ([text](%s))' % LIC[l] if LIC.get(l) else '') for l in lic)
        stored = sum(1 for x in xs if x.get('path')); linked = len(xs) - stored
        out += ['### %s' % title, '', 'Source: <%s>. Licence: %s. %d file(s) copied here, %d linked to the original URL. %s' % (url, lic_s, stored, linked, note), '']
    manual = [x for x in sounds if x.get('manual') and not x['redistributable']]
    man_text = '\n'.join('- %s: <%s>. %s' % (' '.join(filter(None, [x.get('brand'), x['model']])), x['url'], x.get('licenseNote', '')) for x in manual)

    for name, text, anchor in [('pedal-photos', photos, '\nControl layouts (`controls`) and DSP hints'),
                               ('amp-photos', amp_text, '\n## Sound files'),
                               ('sounds', '\n'.join(out), '\n## Linked-only sources'),
                               ('manual', man_text, '\nTONE3000 is intentionally')]:
        r = block(name, text, s)
        if r is None:
            i = s.index(anchor)
            s = s[:i] + '\n<!-- more-gear:%s -->\n%s\n<!-- /more-gear:%s -->\n' % (name, text.strip(), name) + s[i:]
        else:
            s = r
    open(p, 'w').write(s)
    print('credits: %d commons photos, %d sound packs, %d manual' % (len(commons), len(out) // 3, len(manual)))


if __name__ == '__main__':
    main()
