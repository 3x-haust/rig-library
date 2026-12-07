import json, os, collections
R = os.path.expanduser('~/Personal/rig-library')
c = json.load(open(R + '/catalog.json'))
L = []
w = L.append
w('# Credits\n')
w('Every file in this repository that was not written for it comes from a third party and keeps its own licence. '
  'Per-file details (author, licence, source URL, sha256) are in `catalog.json`; this page summarises them by source. '
  'Licence texts are in [`LICENSES/`](LICENSES/).\n')
w('## Pedal photos (`pedals/`)\n')
w('From the [Pedal Playground](https://pedalplayground.com) image set '
  '([PedalPlayground/pedalplayground](https://github.com/PedalPlayground/pedalplayground), `public/images/pedals/`, branch `beta`) '
  'and its `pedals.json` (real-world sizes in inches). The images are manufacturer product photos cut out by Pedal Playground contributors; '
  'that repository has no licence file, and the photos remain the property of their manufacturers. They are used here the same way Pedal Playground uses them '
  '(to show a recognisable pedal on a virtual board). Changes made here: trimmed to the visible pedal, resized to at most 400 px wide, '
  'reduced to a 256-colour palette with alpha; 18 photos whose source had an opaque white background were made transparent with a corner flood fill. '
  'Each pedal\'s `imageSource.url` in `catalog.json` points at the original file. Brand names and trademarks belong to their owners; '
  'this project is not affiliated with any manufacturer.\n')
w('Control layouts (`controls`) and DSP hints (`dsp`) were written for this repository.\n')
w('## Sound files (`sounds/`)\n')
packs = collections.OrderedDict()
for s in c['sounds']:
    packs.setdefault(s['pack'], []).append(s)
INTRO = {
 'tonelibrary': ('GuitarML ToneLibrary (Proteus models)', 'https://github.com/GuitarML/ToneLibrary', 'GPL-3.0', 'GPL-3.0.txt'),
 'tonelibrary-neuralpi': ('GuitarML ToneLibrary (NeuralPi models)', 'https://github.com/GuitarML/ToneLibrary', 'GPL-3.0', 'GPL-3.0.txt'),
 'neuralpi': ('GuitarML NeuralPi', 'https://github.com/GuitarML/NeuralPi', 'GPL-3.0', 'GPL-3.0.txt'),
 'ts-m1n3': ('GuitarML TS-M1N3', 'https://github.com/GuitarML/TS-M1N3', 'GPL-3.0', 'GPL-3.0.txt'),
 'chameleon': ('GuitarML Chameleon', 'https://github.com/GuitarML/Chameleon', 'GPL-3.0', 'GPL-3.0.txt'),
 'princepedal': ('GuitarML The Prince', 'https://github.com/GuitarML/PrincePedal', 'GPL-3.0', 'GPL-3.0.txt'),
 'darkstar': ('GuitarML DarkStar', 'https://github.com/GuitarML/DarkStar', 'GPL-3.0', 'GPL-3.0.txt'),
 'automated-guitarampmodelling': ('Automated-GuitarAmpModelling (Alec Wright et al., GuitarML fork)', 'https://github.com/GuitarML/Automated-GuitarAmpModelling', 'GPL-3.0', 'GPL-3.0.txt'),
 'mod-neural-amp': ('MOD Audio mod-neural-amp (AIDA-X models by AIDA DSP)', 'https://github.com/mod-audio/mod-neural-amp', 'GPL-3.0', 'GPL-3.0.txt'),
 'aidadsp-lv2': ('deer ink studios models and IRs in AidaDSP/aidadsp-lv2 (linked only, CC BY-NC-ND 4.0)', 'https://github.com/AidaDSP/aidadsp-lv2', 'CC-BY-NC-ND-4.0', None),
 'pelennor2170/NAM_models': ('NAM community model collection (Neural Amp Modeler Facebook group)', 'https://github.com/pelennor2170/NAM_models', 'GPL-3.0', 'GPL-3.0.txt'),
 'voxengo-imreverbs': ('Voxengo free reverb impulse responses (IMreverbs)', 'https://www.voxengo.com/impulses/', 'Voxengo terms', 'Voxengo-IMreverbs.txt'),
 'wikimedia-commons': ('Soundwoofer cabinet IRs on Wikimedia Commons', 'https://commons.wikimedia.org/wiki/Category:Impulse_response', 'CC-BY-SA-4.0', 'CC-BY-SA-4.0.txt'),
 'reverb.js': ('OpenAIR and other IRs, as collected in Reverb.js', 'https://github.com/andigamesandmusic/Reverb.js', 'per file', None),
}
for pack, items in packs.items():
    if items[0].get('manual'):
        continue
    title, url, lic, lf = INTRO.get(pack, (pack, items[0]['sourceUrl'], items[0]['license'], None))
    nc = sum(1 for s in items if s.get('path')); nu = sum(1 for s in items if s.get('url'))
    w('### %s\n' % title)
    w('Source: <%s>. Licence: %s%s. %d file(s) copied here, %d linked to the original URL.\n' % (url, lic, (' ([text](LICENSES/%s))' % lf) if lf else '', nc, nu))
    if pack == 'voxengo-imreverbs':
        w('All 38 files of the pack are included unaltered (only renamed), free of charge, with the original notice in `LICENSES/Voxengo-IMreverbs.txt`. '
          'Aleksey Vaneev retains exclusive ownership of these impulse files including all intellectual property rights therein. '
          'They may not be sold, and nobody may profit from distributing them.\n')
    if pack == 'pelennor2170/NAM_models':
        authors = sorted({s['author'].replace(' (NAM Facebook group)', '') for s in items})
        w('Capture authors: %s.\n' % ', '.join(authors))
    if pack in ('reverb.js', 'wikimedia-commons'):
        for s in items:
            w('- `%s`: %s, by %s, %s, <%s>%s' % (s['id'], s['model'], s['author'], s['license'], s['sourceUrl'], '' if s.get('path') else ' (linked only)'))
        w('')
    if pack == 'reverb.js':
        w('OpenAIR (University of York) was the original publisher of the OpenAIR files; its site is offline, so the Reverb.js copies are used. '
          'CC BY-SA files are redistributed under the same licence. Files licensed Non-commercial are not copied, only linked.\n')
w('## Linked-only sources (`manual: true`)\n')
for s in c['sounds']:
    if s.get('manual'):
        w('- %s: <%s>. %s' % (s['model'], s['url'], s.get('licenseNote', '')))
w('\nTONE3000 is intentionally not mirrored: its terms do not allow redistribution, so the app reaches it through its API instead.\n')
open(R + '/CREDITS.md', 'w').write('\n'.join(L) + '\n')
print(len(L))
