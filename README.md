# rig-library

Content library for [RIG](https://rig.3xhaust.dev), a web guitar/bass multi-effects app:

- **About 8,950 real pedal photos**: top-down, transparent background, cropped, PNG at most 400 px wide, with real-world sizes in inches. Every pedal has a subcategory (32, in 9 groups), an instrument (guitar, bass or both) and tags such as delay or reverb type, with Korean labels.
- **Control layouts**: where each knob, switch, footswitch and LED sits on the photo, and what is printed next to it, so the app can put working controls exactly on the picture. All 526 original pedals have them; the newer pedals do not yet (`controls: null`).
- **Amps and cabinets**: front-view photos of guitar and bass amps (heads and combos) and speaker cabinets, with real sizes, voicing families and, for the most common amps, control layouts in the same format as the pedals.
- **DSP fallback hints for every pedal**: a circuit family plus a few voicing numbers, used when there is no capture file.
- **Free sound files**: NAM (`.nam`), AIDA-X (`.json`), GuitarML/Proteus (`.json`) and impulse responses (`.wav`), linked to the pedal, amp or cabinet they capture. A file is copied here only if its licence allows redistribution. Otherwise the catalog points at the original URL, or links to the page only.

The new pedals, the amps, cabinets and sounds, and the taxonomy are in [`incoming/`](incoming/) until they are merged into `catalog.json` (see [Incoming gear](#incoming-gear-not-merged-yet)).

Everything is described in one file, [`catalog.json`](catalog.json). Credits are in [`CREDITS.md`](CREDITS.md) and licence texts in [`LICENSES/`](LICENSES/).

## Loading from the app

Every path in the catalog is relative to the repository root. Fetch files through jsDelivr, with raw GitHub as the fallback.

jsDelivr refuses a GitHub repository bigger than 50 MB ("Package size exceeded"), and this one is far bigger. So `@main` does **not** work on jsDelivr. The files are mirrored into smaller branches (`cdn-*`), and `catalog.cdn.shards` says which branch serves which path prefix; the longest matching prefix wins. Read the table from the catalog instead of hard-coding it, because branches are added as the library grows:

```js
const catalog = await (await fetch('https://cdn.jsdelivr.net/gh/3x-haust/rig-library@cdn-pedals/catalog.json')).json();
const { shards } = catalog.cdn;
const ref = (path) => shards[Object.keys(shards).filter((p) => path.startsWith(p)).sort((a, b) => b.length - a.length)[0]];
const urls = (path) => [
  `https://cdn.jsdelivr.net/gh/3x-haust/rig-library@${ref(path)}/${path}`,
  `https://raw.githubusercontent.com/3x-haust/rig-library/main/${path}`,
];
```

Before the merge the table is `catalog.json` and `pedals/` → `cdn-pedals`, `sounds/nam/`, `sounds/aidax/`, `sounds/proteus/` → `cdn-models`, `sounds/ir/` → `cdn-ir`. `catalog.json` stays on `cdn-pedals`, so the URL above keeps working. `catalog.cdn.pinned` lists files a branch keeps serving for older app builds (the original 526 pedal photos stay in `cdn-pedals`).

Each shard branch stays under 48 MB, and no file is larger than 20 MB (jsDelivr's per-file limit). After changing `main`, run `node scripts/publish-cdn.mjs` and push every `cdn-*` branch it prints. To pin a version, use a shard commit hash as the ref.

## Layout

```
catalog.json            the index (schema below)
pedals/<id>.png         pedal photos
sounds/nam/<id>.nam     Neural Amp Modeler models
sounds/aidax/<id>.json  AIDA-X (RTNeural Keras-style) models
sounds/proteus/<id>.json GuitarML / Proteus / NeuralPi models
sounds/ir/<id>.wav      impulse responses (cabinet and reverb)
sounds/<kind>/<pack>/   newer sound files, one folder per source (own CDN branches)
LICENSES/               third-party licence texts
CREDITS.md              sources, authors and licences
scripts/validate.mjs    checks the catalog against the files
scripts/merge-controls.mjs  copies annotations/controls-*.json (+ selector-angles.json) into catalog.json
scripts/publish-cdn.mjs refreshes the cdn-* branches that jsDelivr serves (publish-cdn.sh calls it)
scripts/merge-incoming.mjs folds incoming/ into catalog.json
incoming/               new gear waiting to be merged (see "Incoming gear")
amps/<id>.png           amp photos (front view)
cabs/<id>.png           cabinet photos (front view)
scripts/build/          how incoming/ was built (more_gear.py, more_amps.py, more_sounds.py, more_credits.py)
```

## catalog.json schema

```ts
type Catalog = {
  version: 1;
  generatedAt: string;                 // ISO 8601
  cdn: {
    primary: string;                   // 'https://cdn.jsdelivr.net/gh/3x-haust/rig-library@{ref}/{path}'
    shards: Record<string, string>;    // path prefix -> ref (longest prefix wins)
    fallback: string;                  // 'https://raw.githubusercontent.com/3x-haust/rig-library/main/{path}'
    note: string;
  };
  pedals: Pedal[];
  sounds: Sound[];
};

type Pedal = {
  id: string;                          // also the image file name, e.g. "boss-ds1"
  brand: string;                       // as named by Pedal Playground, e.g. "BOSS", "Electro-Harmonix"
  name: string;                        // e.g. "DS-1 Distortion"
  category: string;                    // overdrive | distortion | fuzz | boost | compressor | noise-gate | wah | filter | eq
                                       // | chorus | phaser | flanger | tremolo | vibrato | delay | reverb | octave | pitch
                                       // | synth | volume | bass-preamp | preamp | amp-sim | multi | looper | tuner | utility
  image: string;                       // "pedals/<id>.png"
  imageWidthPx: number; imageHeightPx: number;
  imageSource: { source: string; url: string; credit: string };
  widthIn: number; heightIn: number;   // real size seen from above, including jacks and knobs
  controls: Control[] | null;          // null when not mapped yet
  dsp: { family: DspFamily; voicing: Voicing };
  captures: string[];                  // ids of sounds that capture this pedal
};

type Control = {
  type: 'knob' | 'switch' | 'button' | 'footswitch' | 'led' | 'treadle' | 'display' | 'slider';
  label: string;                       // printed label as on the pedal, '' if none
  param: string;                       // semantic name: gain, drive, tone, level, volume, treble, mid, bass, blend, mix,
                                       // time, feedback, repeats, rate, depth, attack, decay, bypass, tap, on, position, …
  x: number; y: number;                // centre, 0..1 of the image width / height
  d?: number;                          // diameter as a fraction of the image WIDTH (knob, switch, button, round footswitch, led)
  w?: number; h?: number;              // size as fractions of image width / height (Boss-style pads, treadles, displays, sliders)
  positions?: number;                  // switches: number of positions (2, 3, or N for rotary selectors)
  options?: string[];                  // switches: printed position labels in order (may be empty when nothing is printed)
  orientation?: 'vertical' | 'horizontal';  // sliders, toggles
  angle?: number;                      // knobs: pointer direction as photographed, degrees clockwise from 12 o'clock (-180..180)
  sweep?: number;                      // knobs: total rotation in degrees, centred on 12 o'clock (default 300)
  angles?: number[];                   // stepped selectors: pointer angle of each position, in option order (may pass ±180 to stay monotonic)
  value?: number;                      // switches: position index as photographed; sliders/treadles: 0..1 of travel
  color?: string;                      // leds: lit colour, '#rrggbb'
};

type DspFamily =
  | 'overdrive-soft' | 'overdrive-transparent' | 'overdrive-amp' | 'distortion-hard'
  | 'fuzz-germanium' | 'fuzz-muff' | 'boost' | 'compressor' | 'noise-gate' | 'wah' | 'eq-graphic'
  | 'chorus' | 'phaser' | 'flanger' | 'tremolo' | 'vibe'
  | 'delay-digital' | 'delay-analog' | 'delay-tape' | 'reverb' | 'octave' | 'volume' | 'bass-preamp' | 'other';

// Voicing is a bag of optional numbers and flags. Keys used so far:
// preHighpassHz, midHumpHz, midHumpDb, gainDbMin, gainDbMax, toneHzMin, toneHzMax, clipping, cleanBlend,
// toneLowpassHz, toneHighpassHz, toneScoopHz, toneScoopDb, filterLowpassHzMin/Max, shelfHz, transistor,
// octaveUp, octaveDown, ratio, attackMs, releaseMs, thresholdDbMin/Max, fMinHz, fMaxHz, q, mode ('envelope' | 'pitch-shift' | …),
// bandsHz, rangeDb, stages, rateHzMin/Max, delayMs, depthMs, timeMsMin/Max, repeatsLowpassHz, wowFlutter, decaySMin/Max,
// type, voices (semitones), semitonesMin/Max, blend, …
// voicing.basis: 'circuit' = numbers taken from the known circuit; 'typical' = family defaults, a sensible starting point.
type Voicing = Record<string, number | string | boolean | number[] | string[]> & { basis: 'circuit' | 'typical' };

type Sound = {
  id: string;
  kind: 'nam' | 'aidax' | 'proteus' | 'ir';
  format: 'nam' | 'aidax-json' | 'guitarml-json' | 'wav';
  gear: 'amp' | 'amp+cab' | 'pedal' | 'preamp' | 'bass' | 'cab-ir' | 'reverb-ir';
  brand?: string; model?: string;      // real gear, when known
  settings: string;                    // knob settings / channel as given by the author ('' if unknown)
  instrument: 'guitar' | 'bass';
  path?: string;                       // file in this repo (licence allows redistribution)
  url?: string;                        // direct file URL elsewhere (CORS-enabled), or a web page when manual
  manual?: true;                       // url is a web page: the user must download by hand
  sampleRate?: number;
  channels?: number; bitsPerSample?: number; sampleFormat?: 'pcm' | 'float'; lengthSamples?: number;  // IRs
  architecture?: string;               // e.g. "WaveNet", "LSTM-40"
  conditioning?: string[];             // GuitarML models: knob inputs after the audio input, in order (values 0..1)
  pedalId?: string;                    // capture of a pedal that has a photo
  clone?: true;                        // captured from a clone of that pedal
  note?: string;
  license: string;                     // SPDX id where possible, e.g. GPL-3.0, CC-BY-SA-4.0, CC0-1.0, LicenseRef-Voxengo-IR
  redistributable: boolean;            // false: not copied here; respect the licence (e.g. non-commercial)
  licenseNote?: string;
  attribution: string;                 // text to show when the file is used
  author: string;
  sourceUrl: string;                   // where it came from
  mirrorUrl?: string;
  pack: string;                        // source collection
  bytes?: number; sha256?: string;     // of the file (committed or linked)
};
```

## Notes for the app

- **Coordinates.** `x` and `y` are fractions of the photo's width and height, and `d` is a fraction of its width. Draw the photo at `widthIn × heightIn` scaled, and the controls keep their places.
- **Knob positions.** `angle` is where the pointer sits in the photo. A plain knob covers `-sweep/2 .. +sweep/2`, so its photographed value is `angle / sweep + 0.5` of the range; rotate a crop of the photo by the difference to show other values. Stepped selectors with `angles` list the pointer angle of each position instead; the photographed position is the one nearest to `angle`. Two knobs with the same centre are a concentric pair (the smaller one sits on top).
- **Captures vs. DSP.** When `pedal.captures` is not empty, prefer those files. Otherwise build the pedal from `dsp.family` and `dsp.voicing`.
- **GuitarML conditioned models.** A model with `conditioning: ["gain"]` (`model_data.input_size` = 2) expects `[audio, gain]` per sample, with gain in 0..1. `["drive", "tone"]` expects `[audio, drive, tone]`. These map naturally to the knobs of the linked pedal.
- **NAM.** These files have no `sample_rate` field, so they are 48 kHz (the NAM default for v0.5). They are full "standard" WaveNet models unless the name says lite/feather.
- **IRs.** Some reverb IRs are stereo 32-bit float. Cabinet IRs are mono or stereo 16/24-bit. Normalise before convolving.
- **Linked files (`url` without `manual`).** These are pinned to a commit on raw.githubusercontent.com, which sends `Access-Control-Allow-Origin: *`. Most NAM files and the larger OpenAIR reverb IRs are linked rather than copied only to keep the CDN shards small (their licences would allow mirroring). Files marked `redistributable: false` are licensed non-commercial (CC BY-NC-*); load them only from the original URL and only if RIG stays non-commercial.
- **Voxengo IRs** may be shared only free of charge, unaltered, with the notice in `LICENSES/Voxengo-IMreverbs.txt`, and nobody may profit from distributing them. Show the attribution.
- **CC BY-SA / GPL files.** Show `attribution` somewhere in the app (an about or credits screen listing the files in use is enough).

## Incoming gear (not merged yet)

The `incoming/` folder holds a large addition that is kept apart from `catalog.json` so it can be merged in one step.
`scripts/validate.mjs` already checks `catalog.json` **plus** `incoming/` (merged in memory); `--catalog-only` checks the catalog alone.

| file | what | merged into |
| --- | --- | --- |
| `incoming/pedals.json` | `Pedal[]`: new pedals (photos in `pedals/`) | appended to `pedals` |
| `incoming/amps.json` | `Amp[]`: amp heads and combos (photos in `amps/`) | new `amps` |
| `incoming/cabs.json` | `Cab[]`: speaker cabinets (photos in `cabs/`) | new `cabs` |
| `incoming/sounds.json` | `Sound[]`: new captures and IRs (files in `sounds/`) | appended to `sounds` |
| `incoming/retag.json` | `{ pedals: {id: fields}, sounds: {id: fields} }`: fields to set on existing entries (`null` deletes a field) | applied per id |
| `incoming/taxonomy.json` | categories, tags and Korean labels | new `taxonomy` |
| `incoming/cdn.json` | `{ shards, pinned, note }`: new jsDelivr branches | merged into `cdn` |

### How incoming/ was built

The scripts in `scripts/build/` record how the files were made; they read a scratch folder of downloads and agent
notes that is not part of the repository, so they are documentation rather than something to rerun as is.

- `more_gear.py`: every pedal Pedal Playground lists (branch `beta`) plus pedals that only exist in its forks, minus the
  526 already here, deduplicated by name and image hash. Photos trimmed, made transparent, 100 px per inch, at most 400 px.
  Subcategory, instrument and tags were assigned from name, brand and photo, then low-confidence ones re-checked against
  the photos; `subcategoryConfidence: "low"` marks the rest.
- `more_amps.py`: amp and cabinet photos (maker or Wikimedia Commons, straight front view) and control layouts.
- `more_sounds.py`: sound files from openly licensed sources, the gear links, and the sound CDN branches.
- `more_credits.py`: the generated parts of `CREDITS.md`.

### How to merge

```sh
git merge feat/more-gear                 # after the control annotations on main are in
node scripts/merge-incoming.mjs          # writes catalog.json; rebuilds every captures[] from pedalId / ampId / cabId
node scripts/validate.mjs --catalog-only
git rm -r incoming && git commit         # the catalog now holds everything
node scripts/publish-cdn.mjs main        # builds every cdn-* branch listed in catalog.cdn.shards
git push origin main $(git branch --list 'cdn-*' --format='%(refname:short)')
```

`merge-incoming.mjs` fails on an id that already exists, so it is safe to run once; to redo it, check out `catalog.json` again first.
The app has to learn the new shard branches: read `catalog.cdn.shards` instead of a hard-coded table (the README snippet above
was written for three branches). Older builds keep working because `cdn.pinned` keeps the original 526 pedal photos
(and `catalog.json`) in `cdn-pedals`.

### CDN shards

jsDelivr serves a branch only if it is under 50 MB. `pedals/` is now about 360 MB, so it is split by the first character of
the file name (`pedals/a` → `cdn-pedals-af`, …; longest prefix wins, every branch at most 40 MB). `amps/` and `cabs/` go to
`cdn-amps`; new sound files that would not fit `cdn-models` / `cdn-ir` get their own prefix and branch (see `incoming/cdn.json`).
When a branch grows past 40 MB, add a longer prefix (e.g. `pedals/bo` → `cdn-pedals-bo`) instead of repacking, so published
URLs stay stable. `publish-cdn.mjs` refuses to build a branch over 48 MB, and `validate.mjs` reports every branch size.

### New fields

```ts
type Pedal = {
  // ...all fields above, plus:
  subcategory: string;                 // taxonomy.pedalSubcategories[].id: boost | overdrive | distortion | fuzz | compressor | gate
                                       // | wah | envelope | filter | octave | pitch | synth | chorus | flanger | phaser | tremolo
                                       // | vibe | rotary | ring-mod | lofi | glitch | delay | reverb | looper | eq | preamp
                                       // | amp-sim | ir-cab | multi | volume | tuner | utility
  instrument: 'guitar' | 'bass' | 'both';
  tags: string[];                      // ids from that subcategory's tag list, e.g. delay: analog | tape | digital | multi | reverse
  subcategoryConfidence: 'high' | 'medium' | 'low';   // low = guessed from the name and photo; worth a human look
  sizeSource?: string;                 // where widthIn/heightIn come from
  sizeMismatch?: number;               // photo proportions differ from widthIn/heightIn by this fraction (> 0.15)
};
// `category` stays (legacy, coarser); new pedals fill it from taxonomy legacyCategory.

type Amp = {
  id: string; brand: string; name: string;             // real product name
  instrument: 'guitar' | 'bass';
  format: 'head' | 'combo' | 'rack' | 'lunchbox';
  voicing: string;                                     // taxonomy.ampVoicings[].id
  watts?: number; channels?: number;
  speakers?: string; speakerModel?: string; back?: 'open' | 'closed' | 'ported';   // combos
  panelOn: 'front' | 'top' | 'rear';                   // where the control panel faces
  image: string;                                       // "amps/<id>.png": straight front view, transparent, <= 800 px wide
  imageWidthPx: number; imageHeightPx: number;
  imageSource: { source: string; url: string; fileUrl?: string; credit: string; license: string };
  panel?: { image: string; imageWidthPx: number; imageHeightPx: number; imageSource: {...} };   // top-panel amps
  widthIn: number; heightIn: number; depthIn?: number; // front face, inches
  sizeSource: string;                                  // URL of the spec, or "estimated"
  sizeEstimated?: true;
  controls: Control[] | null;                          // same schema as pedals (x/y/d of `image`, or of `panel.image`)
  controlsOn?: 'image' | 'panel';
  captures: string[];                                  // sounds with ampId = this id
  note?: string;
};

type Cab = {
  id: string; brand: string; name: string; instrument: 'guitar' | 'bass';
  speakers: string;                                    // "4x12", "8x10", "1x15"
  speakerModel?: string; back?: 'open' | 'closed' | 'ported';
  image: string;                                       // "cabs/<id>.png"
  imageWidthPx: number; imageHeightPx: number; imageSource: {...};
  widthIn: number; heightIn: number; depthIn?: number; sizeSource: string; sizeEstimated?: true;
  captures: string[];                                  // IRs with cabId = this id
  note?: string;
};

type Sound = {
  // ...all fields above, plus:
  ampId?: string;                      // capture of an amp in catalog.amps (an amp+cab capture may also have cabId)
  cabId?: string;                      // IR of a cab in catalog.cabs
  note?: string;                       // e.g. format caveats; see below
  speakers?: string; mic?: string;     // cabinet IRs, when the source says
};
```

Sound caveats:

- `architecture: "SlimmableContainer"` is the NAM A2 format (VoLum captures). It needs NAM core 0.7 or newer; older NAM
  players, and the WaveNet/LSTM loaders most web ports have, cannot read it. The other new NAM files are standard WaveNet or LSTM.
- `format: "smartamp-wavenet-json"` (GuitarML SmartGuitarAmp / SmartGuitarPedal) is not the Proteus `model_data` format;
  these are linked only.
- Hopkins reverb IRs were converted to 16-bit PCM; Adventure Kid IRs are 32-bit float WAVs (`sampleFormat: "float"`).
- `manual: true` with a zip URL (Adventure Kid, Hopkins originals) means: download the archive and pick the file named in `settings`.

`taxonomy` holds the display data: `instruments`, `pedalGroups` (드라이브, 다이내믹, 필터, 피치, 모듈레이션, 공간계, 톤·앰프, 멀티,
유틸리티) with their `subcategories`, `pedalSubcategories` (`id`, `ko`, `en`, `group`, `legacyCategory`, default dsp `family`,
`tags` with `ko` labels), `familyByTag` (dsp family a tag implies), `ampVoicings`, `ampFormats`, `cabTags` and `soundGear`.
Show `ko` in the Korean UI.

## Validate

```
node scripts/validate.mjs
```

This checks that every catalog path exists and that every image is a transparent PNG at most 400 px wide (800 px for amps and cabs). It parses every sound file: NAM, AIDA-X and Proteus JSON with a shape check, and the header of each WAV. It also checks that no file is over 20 MB, that every sound has a licence, that every id and reference resolves (pedalId, ampId, cabId, captures), that subcategories, tags, voicings and formats exist in the taxonomy, and that every jsDelivr branch stays under 48 MB. It has no dependencies (Node 18+).

## Licence

The catalog metadata (control layouts, DSP hints, tags) and `scripts/` were written for this repository and are MIT-licensed. All other files keep their original licences, listed per file in `catalog.json` and summarised in `CREDITS.md`.
