# rig-library

Content library for [RIG](https://rig.3xhaust.dev), a web guitar/bass multi-effects app:

- **526 real pedal photos**: top-down, transparent background, cropped, PNG at most 400 px wide, with real-world sizes in inches.
- **Control layouts for all 526 pedals**: where each knob, switch, footswitch and LED sits on the photo, and what is printed next to it, so the app can put working controls exactly on the picture.
- **DSP fallback hints for every pedal**: a circuit family plus a few voicing numbers, used when there is no capture file.
- **Free sound files**: NAM (`.nam`), AIDA-X (`.json`), GuitarML/Proteus (`.json`) and impulse responses (`.wav`). A file is copied here only if its licence allows redistribution. Otherwise the catalog points at the original URL, or links to the page only.

Everything is described in one file, [`catalog.json`](catalog.json). Credits are in [`CREDITS.md`](CREDITS.md) and licence texts in [`LICENSES/`](LICENSES/).

## Loading from the app

Every path in the catalog is relative to the repository root. Fetch files through jsDelivr, with raw GitHub as the fallback.

jsDelivr refuses a GitHub repository bigger than 50 MB ("Package size exceeded"), and this one is bigger. So `@main` does **not** work on jsDelivr. Each top folder is mirrored into a smaller branch, and you pick the branch by path prefix (`catalog.cdn.shards`):

| path prefix | jsDelivr ref |
| --- | --- |
| `catalog.json`, `pedals/` | `cdn-pedals` |
| `sounds/nam/`, `sounds/aidax/`, `sounds/proteus/` | `cdn-models` |
| `sounds/ir/` | `cdn-ir` |

```js
const SHARDS = { 'catalog.json': 'cdn-pedals', 'pedals/': 'cdn-pedals', 'sounds/nam/': 'cdn-models',
  'sounds/aidax/': 'cdn-models', 'sounds/proteus/': 'cdn-models', 'sounds/ir/': 'cdn-ir' };
const ref = (path) => SHARDS[Object.keys(SHARDS).filter((p) => path.startsWith(p)).sort((a, b) => b.length - a.length)[0]];
const urls = (path) => [
  `https://cdn.jsdelivr.net/gh/3x-haust/rig-library@${ref(path)}/${path}`,
  `https://raw.githubusercontent.com/3x-haust/rig-library/main/${path}`,
];
```

Each shard branch stays well under 50 MB, and no file is larger than 20 MB (jsDelivr's per-file limit). After changing `main`, run `sh scripts/publish-cdn.sh` and push the three `cdn-*` branches. To pin a version, use a shard commit hash as the ref.

## Layout

```
catalog.json            the index (schema below)
pedals/<id>.png         pedal photos
sounds/nam/<id>.nam     Neural Amp Modeler models
sounds/aidax/<id>.json  AIDA-X (RTNeural Keras-style) models
sounds/proteus/<id>.json GuitarML / Proteus / NeuralPi models
sounds/ir/<id>.wav      impulse responses (cabinet and reverb)
LICENSES/               third-party licence texts
CREDITS.md              sources, authors and licences
scripts/validate.mjs    checks the catalog against the files
scripts/merge-controls.mjs  copies annotations/controls-*.json (+ selector-angles.json) into catalog.json
scripts/publish-cdn.sh  refreshes the cdn-* branches that jsDelivr serves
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

## Validate

```
node scripts/validate.mjs
```

This checks that every catalog path exists and that every image is a transparent PNG at most 400 px wide. It parses every sound file: NAM, AIDA-X and Proteus JSON with a shape check, and the header of each WAV. It also checks that no file is over 20 MB, that every sound has a licence, and that every id and reference resolves. It has no dependencies (Node 18+).

## Licence

The catalog metadata (control layouts, DSP hints, tags) and `scripts/` were written for this repository and are MIT-licensed. All other files keep their original licences, listed per file in `catalog.json` and summarised in `CREDITS.md`.
