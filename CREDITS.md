# Credits

Every file in this repository that was not written for it comes from a third party and keeps its own licence. Per-file details (author, licence, source URL, sha256) are in `catalog.json`; this page summarises them by source. Licence texts are in [`LICENSES/`](LICENSES/).

## Pedal photos (`pedals/`)

From the [Pedal Playground](https://pedalplayground.com) image set ([PedalPlayground/pedalplayground](https://github.com/PedalPlayground/pedalplayground), `public/images/pedals/`, branch `beta`) and its `pedals.json` (real-world sizes in inches). The images are manufacturer product photos cut out by Pedal Playground contributors; that repository has no licence file, and the photos remain the property of their manufacturers. They are used here the same way Pedal Playground uses them (to show a recognisable pedal on a virtual board). Changes made here: trimmed to the visible pedal, resized to at most 400 px wide, reduced to a 256-colour palette with alpha; 18 photos whose source had an opaque white background were made transparent with a corner flood fill. Each pedal's `imageSource.url` in `catalog.json` points at the original file. Brand names and trademarks belong to their owners; this project is not affiliated with any manufacturer.

Control layouts (`controls`) and DSP hints (`dsp`) were written for this repository.

## Sound files (`sounds/`)

### GuitarML ToneLibrary (Proteus models)

Source: <https://github.com/GuitarML/ToneLibrary>. Licence: GPL-3.0 ([text](LICENSES/GPL-3.0.txt)). 39 file(s) copied here, 0 linked to the original URL.

### GuitarML ToneLibrary (NeuralPi models)

Source: <https://github.com/GuitarML/ToneLibrary>. Licence: GPL-3.0 ([text](LICENSES/GPL-3.0.txt)). 29 file(s) copied here, 0 linked to the original URL.

### GuitarML NeuralPi

Source: <https://github.com/GuitarML/NeuralPi>. Licence: GPL-3.0 ([text](LICENSES/GPL-3.0.txt)). 4 file(s) copied here, 0 linked to the original URL.

### GuitarML TS-M1N3

Source: <https://github.com/GuitarML/TS-M1N3>. Licence: GPL-3.0 ([text](LICENSES/GPL-3.0.txt)). 2 file(s) copied here, 0 linked to the original URL.

### GuitarML Chameleon

Source: <https://github.com/GuitarML/Chameleon>. Licence: GPL-3.0 ([text](LICENSES/GPL-3.0.txt)). 3 file(s) copied here, 0 linked to the original URL.

### GuitarML The Prince

Source: <https://github.com/GuitarML/PrincePedal>. Licence: GPL-3.0 ([text](LICENSES/GPL-3.0.txt)). 3 file(s) copied here, 0 linked to the original URL.

### GuitarML DarkStar

Source: <https://github.com/GuitarML/DarkStar>. Licence: GPL-3.0 ([text](LICENSES/GPL-3.0.txt)). 1 file(s) copied here, 0 linked to the original URL.

### Automated-GuitarAmpModelling (Alec Wright et al., GuitarML fork)

Source: <https://github.com/GuitarML/Automated-GuitarAmpModelling>. Licence: GPL-3.0 ([text](LICENSES/GPL-3.0.txt)). 4 file(s) copied here, 0 linked to the original URL.

### MOD Audio mod-neural-amp (AIDA-X models by AIDA DSP)

Source: <https://github.com/mod-audio/mod-neural-amp>. Licence: GPL-3.0 ([text](LICENSES/GPL-3.0.txt)). 20 file(s) copied here, 0 linked to the original URL.

### deer ink studios models and IRs in AidaDSP/aidadsp-lv2 (linked only, CC BY-NC-ND 4.0)

Source: <https://github.com/AidaDSP/aidadsp-lv2>. Licence: CC-BY-NC-ND-4.0. 0 file(s) copied here, 10 linked to the original URL.

### NAM community model collection (Neural Amp Modeler Facebook group)

Source: <https://github.com/pelennor2170/NAM_models>. Licence: GPL-3.0 ([text](LICENSES/GPL-3.0.txt)). 82 file(s) copied here, 177 linked to the original URL.

Capture authors: George B, Helga B, Jason Z, Keith B, Luis R, Mikhail K, Peter N, Phillipe P, Roman A, Sascha S, Tim R, Tom C, Tudor N.

### Voxengo free reverb impulse responses (IMreverbs)

Source: <https://www.voxengo.com/impulses/>. Licence: Voxengo terms ([text](LICENSES/Voxengo-IMreverbs.txt)). 38 file(s) copied here, 0 linked to the original URL.

All 38 files of the pack are included unaltered (only renamed), free of charge, with the original notice in `LICENSES/Voxengo-IMreverbs.txt`. Aleksey Vaneev retains exclusive ownership of these impulse files including all intellectual property rights therein. They may not be sold, and nobody may profit from distributing them.

### Soundwoofer cabinet IRs on Wikimedia Commons

Source: <https://commons.wikimedia.org/wiki/Category:Impulse_response>. Licence: CC-BY-SA-4.0 ([text](LICENSES/CC-BY-SA-4.0.txt)). 2 file(s) copied here, 0 linked to the original URL.

- `ir-commons-rocksta-reactions-marshall-1960vb-sm57-a-0-0-0`: 1960VB 4x12, by Soundwoofer, CC-BY-SA-4.0, <https://commons.wikimedia.org/wiki/File:Rocksta_Reactions_Marshall_1960VB_SM57_A_0_0_0.wav>
- `ir-commons-marshall-1960vb-b5-left-a-230-200-320`: 1960VB 4x12, by Soundwoofer, CC-BY-SA-4.0, <https://commons.wikimedia.org/wiki/File:Marshall_1960VB_B5_Left_A_230_200_320.wav>

### OpenAIR and other IRs, as collected in Reverb.js

Source: <https://github.com/andigamesandmusic/Reverb.js>. Licence: per file. 11 file(s) copied here, 25 linked to the original URL.

- `ir-openair-abernyte-grain-silo`: OpenAIR: Abernyte Grain Silo, by OpenAIR library (University of York) contributors, CC-BY-NC-SA, <http://www.openairlib.net/auralizationdb/content/abernyte-grain-silo> (linked only)
- `ir-openair-arbroath-abbey-sacristy`: OpenAIR: Arbroath Abbey Sacristy, by OpenAIR library (University of York) contributors, CC-BY-NC-SA, <http://www.openairlib.net/auralizationdb/content/arbroath-abbey-sacristy> (linked only)
- `ir-openair-basement`: OpenAIR: Basement, by OpenAIR library (University of York) contributors, CC0-1.0, <http://www.openairlib.net/auralizationdb/content/basement>
- `ir-openair-domestic-living-room`: OpenAIR: Domestic Living Room, by OpenAIR library (University of York) contributors, CC0-1.0, <http://www.openairlib.net/auralizationdb/content/domestic-living-room>
- `ir-openair-elveden-hall-lords-cloakroom`: OpenAIR: Elveden Hall Lords Cloakroom, by OpenAIR library (University of York) contributors, CC-BY-NC-ND, <http://www.openairlib.net/auralizationdb/content/elveden-hall-suffolk-england> (linked only)
- `ir-openair-elveden-hall-marble-hall`: OpenAIR: Elveden Hall Marble Hall, by OpenAIR library (University of York) contributors, CC-BY-NC-ND, <http://www.openairlib.net/auralizationdb/content/elveden-hall-suffolk-england> (linked only)
- `ir-openair-elveden-hall-smoking-room`: OpenAIR: Elveden Hall Smoking Room, by OpenAIR library (University of York) contributors, CC-BY-NC-ND, <http://www.openairlib.net/auralizationdb/content/elveden-hall-suffolk-england> (linked only)
- `ir-openair-elveden-hall-visitors-cloakroom`: OpenAIR: Elveden Hall Visitors Cloakroom, by OpenAIR library (University of York) contributors, CC-BY-NC-ND, <http://www.openairlib.net/auralizationdb/content/elveden-hall-suffolk-england> (linked only)
- `ir-openair-empty-apartment-bedroom`: OpenAIR: Empty Apartment Bedroom, by OpenAIR library (University of York) contributors, CC0-1.0, <http://www.openairlib.net/auralizationdb/content/empty-apartment-bedroom>
- `ir-openair-errol-brickworks-kiln`: OpenAIR: Errol Brickworks Kiln, by OpenAIR library (University of York) contributors, CC-BY-NC-SA, <http://www.openairlib.net/auralizationdb/content/errol-brickworks-errol-perth-and-kinross> (linked only)
- `ir-openair-falkland-palace-royal-tennis-court`: OpenAIR: Falkland Palace Royal Tennis Court, by OpenAIR library (University of York) contributors, CC-BY-SA, <http://www.openairlib.net/auralizationdb/content/falkland-palace-royal-tennis-court> (linked only)
- `ir-openair-hamilton-mausoleum`: OpenAIR: Hamilton Mausoleum, by OpenAIR library (University of York) contributors, CC-BY-SA, <http://www.openairlib.net/auralizationdb/content/hamilton-mausoleum> (linked only)
- `ir-reverbjs-inside-piano`: Inside a Yamaha baby grand piano (damper down), by Andi (Reverb.js), CC-BY-SA-3.0, <https://github.com/andigamesandmusic/Reverb.js/blob/6ad21a43346af80ca43b39762f0634ee6226ffe5/Library/InsidePiano.wav>
- `ir-openair-kinoull-aisle`: OpenAIR: Kinoull Aisle, by OpenAIR library (University of York) contributors, CC-BY-NC-SA, <http://www.openairlib.net/auralizationdb/content/kinoull-aisle-perth> (linked only)
- `ir-openair-lady-chapel-st-albans-cathedral`: OpenAIR: Lady Chapel St Albans Cathedral, by OpenAIR library (University of York) contributors, CC-BY-SA, <http://www.openairlib.net/auralizationdb/content/lady-chapel-st-albans-cathedral> (linked only)
- `ir-openair-maes-howe`: OpenAIR: Maes Howe, by OpenAIR library (University of York) contributors, CC-BY-SA, <http://www.openairlib.net/auralizationdb/content/maes-howe>
- `ir-reverbjs-midiverb-mark-2preset-29`: Midiverb II (preset 29), by Andi (Reverb.js), CC-BY-SA-3.0, <https://github.com/andigamesandmusic/Reverb.js/blob/6ad21a43346af80ca43b39762f0634ee6226ffe5/Library/MidiverbMark2Preset29.wav>
- `ir-openair-perth-city-hall-balcony`: OpenAIR: Perth City Hall Balcony, by OpenAIR library (University of York) contributors, CC-BY-NC-SA, <http://www.openairlib.net/auralizationdb/content/perth-city-hall> (linked only)
- `ir-openair-purnodes-railroad-tunnel`: OpenAIR: Purnodes Railroad Tunnel, by OpenAIR library (University of York) contributors, CC0-1.0, <http://www.openairlib.net/auralizationdb/content/railroad-tunnel-purnodes-tunnel>
- `ir-openair-r1nuclear-reactor-hall`: OpenAIR: R1Nuclear Reactor Hall, by OpenAIR library (University of York) contributors, CC-BY-SA, <http://www.openairlib.net/auralizationdb/content/r1-nuclear-reactor-hall> (linked only)
- `ir-openair-saint-lawrence-church-molenbeek-wersbeek-belgium`: OpenAIR: Saint Lawrence Church Molenbeek Wersbeek Belgium, by OpenAIR library (University of York) contributors, CC0-1.0, <http://www.openairlib.net/auralizationdb/content/saint-lawrence-church-molenbeek-wersbeek-belgium>
- `ir-openair-spokane-womans-club`: OpenAIR: Spokane Womans Club, by OpenAIR library (University of York) contributors, CC-BY, <http://www.openairlib.net/auralizationdb/content/spokane-womans-club> (linked only)
- `ir-openair-sports-centre-university-of-york`: OpenAIR: Sports Centre University Of York, by OpenAIR library (University of York) contributors, CC-BY-SA, <http://www.openairlib.net/auralizationdb/content/sports-centre-university-york> (linked only)
- `ir-openair-st-andrews-church`: OpenAIR: St Andrews Church, by OpenAIR library (University of York) contributors, CC-BY-SA-3.0, <http://www.openairlib.net/auralizationdb/content/st-andrews-church>
- `ir-openair-st-marys-abbey-reconstruction-phase-1`: OpenAIR: St Marys Abbey Reconstruction Phase 1, by OpenAIR library (University of York) contributors, CC-BY-SA, <http://www.openairlib.net/auralizationdb/content/st-marys-abbey-reconstruction> (linked only)
- `ir-openair-st-marys-abbey-reconstruction-phase-2`: OpenAIR: St Marys Abbey Reconstruction Phase 2, by OpenAIR library (University of York) contributors, CC-BY-SA, <http://www.openairlib.net/auralizationdb/content/st-marys-abbey-reconstruction> (linked only)
- `ir-openair-st-marys-abbey-reconstruction-phase-3`: OpenAIR: St Marys Abbey Reconstruction Phase 3, by OpenAIR library (University of York) contributors, CC-BY-SA, <http://www.openairlib.net/auralizationdb/content/st-marys-abbey-reconstruction> (linked only)
- `ir-openair-st-patricks-church-patrington-position-1`: OpenAIR: St Patricks Church Patrington Position 1, by OpenAIR library (University of York) contributors, CC-BY-SA, <http://www.openairlib.net/auralizationdb/content/st-patricks-church-patrington> (linked only)
- `ir-openair-st-patricks-church-patrington-position-2`: OpenAIR: St Patricks Church Patrington Position 2, by OpenAIR library (University of York) contributors, CC-BY-SA, <http://www.openairlib.net/auralizationdb/content/st-patricks-church-patrington> (linked only)
- `ir-openair-st-patricks-church-patrington-position-3`: OpenAIR: St Patricks Church Patrington Position 3, by OpenAIR library (University of York) contributors, CC-BY-SA, <http://www.openairlib.net/auralizationdb/content/st-patricks-church-patrington> (linked only)
- `ir-openair-stairway-university-of-york`: OpenAIR: Stairway University Of York, by OpenAIR library (University of York) contributors, CC-BY-SA, <http://www.openairlib.net/auralizationdb/content/st-marys-abbey-reconstruction>
- `ir-openair-terrys-factory-warehouse`: OpenAIR: Terrys Factory Warehouse, by OpenAIR library (University of York) contributors, CC-BY-SA, <http://www.openairlib.net/auralizationdb/content/terrys-factory-warehouse> (linked only)
- `ir-openair-terrys-typing-room`: OpenAIR: Terrys Typing Room, by OpenAIR library (University of York) contributors, CC-BY-SA, <http://www.openairlib.net/auralizationdb/content/terrys-typing-room> (linked only)
- `ir-openair-tyndall-bruce-monument`: OpenAIR: Tyndall Bruce Monument, by OpenAIR library (University of York) contributors, CC-BY-SA, <http://www.openairlib.net/auralizationdb/content/tyndall-bruce-monument> (linked only)
- `ir-openair-underground-car-park`: OpenAIR: Underground Car Park, by OpenAIR library (University of York) contributors, CC-BY-SA-3.0, <http://www.openairlib.net/auralizationdb/content/underground-car-park>
- `ir-openair-york-minster`: OpenAIR: York Minster, by OpenAIR library (University of York) contributors, CC-BY-SA, <http://www.openairlib.net/auralizationdb/content/york-minster> (linked only)

OpenAIR (University of York) was the original publisher of the OpenAIR files; its site is offline, so the Reverb.js copies are used. CC BY-SA files are redistributed under the same licence. Files licensed Non-commercial are not copied, only linked.

## Linked-only sources (`manual: true`)

- Kalthallen Cabs free IR library (various 1x12-4x12 cabs): <https://cabs.kalthallen.de/>. Free download; redistribution not granted
- God's Cab (Mesa 4x12 Oversized, 500+ IRs): <https://wilkinsonaudio.com/products/gods-cab>. Free download; redistribution not granted
- IR Cab Library (6 cabs used to develop the Revival/Deluxe pedals): <https://origineffects.com/product/ir-cab-library/>. Free download from the maker; redistribution not granted
- Best IR In The World (free): <https://ml-sound-lab.com/products/best-ir-in-the-world>. Free download; redistribution not granted
- EchoThief impulse response library (real spaces): <https://www.echothief.com/>. Derivative works allowed; other uses need the author's permission
- Freesound impulse responses (filter by licence: Creative Commons 0): <https://freesound.org/search/?q=impulse+response&f=license:%22Creative+Commons+0%22>. Per-file licence; CC0 files may be redistributed (download needs a free account)
- GuitarML ToneLibrary web page (more Proteus/NeuralPi models): <https://guitarml.com/tonelibrary/tonelib-pro.html>. Models are GPL-3.0; the bundled ones above come from the same library

TONE3000 is intentionally not mirrored: its terms do not allow redistribution, so the app reaches it through its API instead.

