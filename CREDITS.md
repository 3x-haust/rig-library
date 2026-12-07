# Credits

Every file in this repository that was not written for it comes from a third party and keeps its own licence. Per-file details (author, licence, source URL, sha256) are in `catalog.json`; this page summarises them by source. Licence texts are in [`LICENSES/`](LICENSES/).

## Pedal photos (`pedals/`)

From the [Pedal Playground](https://pedalplayground.com) image set ([PedalPlayground/pedalplayground](https://github.com/PedalPlayground/pedalplayground), `public/images/pedals/`, branch `beta`) and its `pedals.json` (real-world sizes in inches). The images are manufacturer product photos cut out by Pedal Playground contributors; that repository has no licence file, and the photos remain the property of their manufacturers. They are used here the same way Pedal Playground uses them (to show a recognisable pedal on a virtual board). Changes made here: trimmed to the visible pedal, resized to at most 400 px wide, reduced to a 256-colour palette with alpha; 18 photos whose source had an opaque white background were made transparent with a corner flood fill. Each pedal's `imageSource.url` in `catalog.json` points at the original file. Brand names and trademarks belong to their owners; this project is not affiliated with any manufacturer.

<!-- more-gear:pedal-photos -->
The pedals in `incoming/pedals.json` (8425) come from the same image set: 8324 from Pedal Playground `beta` and 101 that exist only in Pedal Playground forks (0soPeligroso/pedalplayground, 4Aiur/pedalplayground, ACONITEALEX/PedalPlayground.github.io, Alexandre-Lima-97/PedalPlayground.github.io, ArislanShiva/PedalPlayground.github.io, BeeDeeInn/PedalPlayground.github.io, J-PPP/PedalPlayground.github.io, JerryFZhang/PedalPlayground.github.io, Oakwooooood/pedalplayground, applekor/PedalPlayground.github.io, mathcodes/pedalplayground, onlyparkland/PedalPlayground.github.io, stevensandrew/pedalplayground). They were processed the same way (trimmed, 100 px per inch, at most 400 px wide, 256-colour palette with alpha); photos with a plain light background were made transparent, keeping the pedal's own face intact. Sizes come from the matching `pedals.json`. Each `imageSource.url` points at the original file.
<!-- /more-gear:pedal-photos -->

Control layouts (`controls`) and DSP hints (`dsp`) were written for this repository.

<!-- more-gear:amp-photos -->
## Amp and cabinet photos (`amps/`, `cabs/`)

Straight front views, cut out, cropped and resized to at most 800 px wide (perspective corrected where the photo was slightly angled). Sizes are the maker's published dimensions (`sizeSource`); `sizeEstimated` marks the few measured from the photo. Control layouts (`controls`) were written for this repository.

Manufacturer product photos, from each maker's website (credited per file in `imageSource`), used the same way as the pedal photos: Aguilar (3), Ampeg (7), Ashdown (1), BOSS (5), Bad Cat (2), Blackstar (7), Bogner (1), Bugera (2), Carr Amplifiers (1), Ceriatone (2), Darkglass (5), Diezel (3), Diezel USA (official US site) (2), Dr. Z (1), Dr. Z Amplification (1), Driftwood (1), EBS (1), ENGL (6), EVH (4), Fender (17), Friedman (4), Fryette (1), Gallien-Krueger (3), Hartke (2), Hiwatt (1), Hiwatt (Britamp Co.) (1), Hughes & Kettner (3), Laney (3), Magnatone (3), Markbass (5), Marshall (19), Mesa/Boogie (13), Mesa/Boogie (Gibson) (4), Morgan Amplification (1), Orange (11), PRS (2), Peavey (10), Positive Grid (2), Randall (1), Revv (1), Revv Amplification (1), Roland (3), Soldano (4), Suhr (1), Supro (3), Synergy (1), Tone King (1), Two-Rock (2), Victory Amplification (1), Vox (8). They remain the property of their makers; brand names and trademarks belong to their owners, and this project is not affiliated with any of them.

Photos from Wikimedia Commons, under their own licences:

- `ampeg-b-15n-portaflex`: Madlee; derivative work: Clusternote, CC-BY-SA-3.0 ([text](LICENSES/CC-BY-SA-3.0.txt)), <https://commons.wikimedia.org/wiki/File:Ampeg_Portaflex_B-15N_(front).jpg>
- `ampeg-svt-vr`: RobbyR790 at English Wikipedia, CC-BY-SA-3.0 ([text](LICENSES/CC-BY-SA-3.0.txt)), <https://commons.wikimedia.org/wiki/File:AMPEG_SVT_VR_(2).JPG>
- `dumble-overdrive-special`: Scottie McInnes, Public domain, <https://commons.wikimedia.org/wiki/File:Dumble_ODS_50W_Combo.jpg>
- `eden-wt800`: Usmusic1, CC-BY-SA-3.0 ([text](LICENSES/CC-BY-SA-3.0.txt)), <https://commons.wikimedia.org/wiki/File:Eden_WT800_Bass_Amplifier.jpg>
- `fender-64-vibroverb`: GabeMc, CC-BY-SA-3.0 ([text](LICENSES/CC-BY-SA-3.0.txt)), <https://commons.wikimedia.org/wiki/File:1964_Fender_Vibroverb.JPG>
- `fender-65-deluxe-reverb`: Johnny Bgood123, CC-BY-SA-3.0-DE ([text](LICENSES/CC-BY-SA-3.0-DE.txt)), <https://commons.wikimedia.org/wiki/File:Fender1965DeluxeRev.jpg>
- `fender-65-princeton-reverb`: Massimo Barbieri, CC-BY-SA-3.0 ([text](LICENSES/CC-BY-SA-3.0.txt)), <https://commons.wikimedia.org/wiki/File:Fender_Princeton_Reverb_Amp.jpg>
- `fender-65-super-reverb`: GabeMc, CC-BY-SA-3.0 ([text](LICENSES/CC-BY-SA-3.0.txt)), <https://commons.wikimedia.org/wiki/File:1964_Fender_Super_Reverb.JPG>
- `fender-65-twin-reverb`: Paulus 2, CC-BY-SA-4.0 ([text](LICENSES/CC-BY-SA-4.0.txt)), <https://commons.wikimedia.org/wiki/File:Fender_Twin_Reverb_Blonde.jpg>
- `marshall-1959slp`: http://muzyczny.pl, CC-BY-SA-4.0 ([text](LICENSES/CC-BY-SA-4.0.txt)), <https://commons.wikimedia.org/wiki/File:Wzmacniacz_gitarowy_(head)_1959SLP-01_firmy_Marshall.jpg>
- `mesa-boogie-lone-star-2x12`: ArtBrom from Seattle, CC-BY-SA-2.0 ([text](LICENSES/CC-BY-SA-2.0.txt)), <https://commons.wikimedia.org/wiki/File:Mesa_Boogie_Lone_Star_2x12%22_Combo.jpg>
- `orange-tiny-terror`: wetwebwork, CC-BY-SA-2.0 ([text](LICENSES/CC-BY-SA-2.0.txt)), <https://commons.wikimedia.org/wiki/File:Orange_Tiny_Terror_Head_(front).jpg>
- `rockman-sustainor`: Rbcwa, CC-BY-SA-3.0 ([text](LICENSES/CC-BY-SA-3.0.txt)), <https://commons.wikimedia.org/wiki/File:Rockman_Sustainor.jpg>
- `roland-jc-120`: Roland Musikvertrieb Deutschland, CC-BY-SA-3.0 ([text](LICENSES/CC-BY-SA-3.0.txt)), <https://commons.wikimedia.org/wiki/File:JC-120UT.jpg>
- `vox-ac30cc2`: massygo from Ghent, Belgium, CC-BY-2.0 ([text](LICENSES/CC-BY-2.0.txt)), <https://commons.wikimedia.org/wiki/File:VOX_AC30_CC2_.jpg>
- `vox-ac30cc2`: massygo from Ghent, Belgium (crop by Retired electrician), CC-BY-2.0 ([text](LICENSES/CC-BY-2.0.txt)), <https://commons.wikimedia.org/wiki/File:VOX_AC30_CC2_-_panel-controls.jpg>
<!-- /more-gear:amp-photos -->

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

<!-- more-gear:sounds -->
### VoLum NAM captures by Lum (Steffen Dangmann)

Source: <https://github.com/guitarlum/VoLum>. Licence: MIT ([text](LICENSES/MIT-notices.txt)). 249 file(s) copied here, 0 linked to the original URL. Amps captured at several gain settings, without a cab and through G12, G12-65 and V30 cabs, plus a few pedals. These are NAM A2 ("SlimmableContainer") files and need NAM core 0.7 or newer.

### nam-captures by Thad Brown (tcbtcb)

Source: <https://github.com/tcbtcb/nam-captures>. Licence: MIT ([text](LICENSES/MIT-notices.txt)). 73 file(s) copied here, 0 linked to the original URL. The author's own pedals. Only the A1 (standard WaveNet) copy of each capture is kept; the A2 copies are the same captures in the newer format.

### NeuralAudio test models by Mike Oliphant

Source: <https://github.com/mikeoliphant/NeuralAudio>. Licence: MIT ([text](LICENSES/MIT-notices.txt)). 6 file(s) copied here, 0 linked to the original URL. BOSS SD-1 at several network sizes.

### NeuralAmpModelerPlugin example model by Steven Atkinson

Source: <https://github.com/sdatkinson/NeuralAmpModelerPlugin>. Licence: MIT ([text](LICENSES/MIT-notices.txt)). 1 file(s) copied here, 0 linked to the original URL. 

### Steven Atkinson's early models, converted to .nam by DotCharter

Source: <https://github.com/SomeeName/DotCharter>. Licence: MIT ([text](LICENSES/MIT-notices.txt)). 3 file(s) copied here, 0 linked to the original URL. The originals are in NeuralAmpModelerPlugin (MIT); DotCharter marks the converted files MIT.

### WorldsBestBassTone by Joel A. Jaffe

Source: <https://github.com/joeljaffesd/WorldsBestBassTone>. Licence: MIT ([text](LICENSES/MIT-notices.txt)). 1 file(s) copied here, 0 linked to the original URL. 

### nam-profiles-colab by Muhammed Yeter

Source: <https://github.com/muhammed-yeter/nam-profiles-colab>. Licence: MIT ([text](LICENSES/MIT-notices.txt)). 3 file(s) copied here, 0 linked to the original URL. 

### GuitarML NeuralSeed

Source: <https://github.com/GuitarML/NeuralSeed>. Licence: MIT ([text](LICENSES/MIT-notices.txt)). 5 file(s) copied here, 0 linked to the original URL. 

### GuitarML SmartGuitarAmp

Source: <https://github.com/GuitarML/SmartGuitarAmp>. Licence: Apache-2.0. 0 file(s) copied here, 1 linked to the original URL. SmartAmp WaveNet JSON; linked, not copied.

### GuitarML SmartGuitarPedal

Source: <https://github.com/GuitarML/SmartGuitarPedal>. Licence: Apache-2.0. 0 file(s) copied here, 3 linked to the original URL. SmartAmp WaveNet JSON; linked, not copied.

### Jesterdyne and Freesound cabinet IRs, as collected in rustortion

Source: <https://github.com/OpenSauce/rustortion>. Licence: CC-BY-4.0 ([text](LICENSES/CC-BY-4.0.txt)), CC0-1.0 ([text](LICENSES/CC0-1.0.txt)). 46 file(s) copied here, 0 linked to the original URL. Each file keeps its Freesound licence (CC0 or CC BY 4.0); see `attribution` per file.

### Jester Dyne Productions IR packs (Brutal and Emerald), as included in FreeRig

Source: <https://github.com/Vettahead/FreeRig>. Licence: CC0-1.0 ([text](LICENSES/CC0-1.0.txt)). 21 file(s) copied here, 0 linked to the original URL. CC0 per the packs' own handbooks.

### guitarix IRs

Source: <https://github.com/brummer10/guitarix>. Licence: GPL-2.0-or-later ([text](LICENSES/GPL-2.0-or-later.txt)). 21 file(s) copied here, 0 linked to the original URL. BestPlugins "amp tone" IRs and the Great Hall reverb IR shipped with guitarix.

### Rakarrack Convolotron IRs, from rakarrack-plus

Source: <https://github.com/Stazed/rakarrack-plus>. Licence: GPL-2.0-or-later ([text](LICENSES/GPL-2.0-or-later.txt)). 9 file(s) copied here, 0 linked to the original URL. 

### Adventure Kid IRs by Kristoffer Ekstrand

Source: <https://www.adventurekid.se/akrt/free-reverb-impulse-responses/>. Licence: CC-BY-4.0 ([text](LICENSES/CC-BY-4.0.txt)). 66 file(s) copied here, 0 linked to the original URL. AK-SPKRS (amp and speaker cabinets, named by style only) and AK-SROOMS (small rooms), from the zips on the author's page.

### OpenAIR room IRs as packaged in ToobAmp

Source: <https://github.com/rerdavies/ToobAmp>. Licence: CC-BY-4.0 ([text](LICENSES/CC-BY-4.0.txt)). 0 file(s) copied here, 5 linked to the original URL. 4-channel (ambisonic) files; linked, not copied.

### Hopkins IR Library by Greg Hopkins (Hopkins Media Services)

Source: <https://hopkinsmedia.services/ir.html>. Licence: CC-BY-4.0 ([text](LICENSES/CC-BY-4.0.txt)). 230 file(s) copied here, 0 linked to the original URL. EMT 140, Ecoplate and AKG BX 20 E reverbs, Lexicon 480L, 300 and PCM60, Yamaha REV7, and rooms at MTSU. The download page grants "Creative Commons Attribution" (version 4.0 per the notice PiPedal ships with one of these files). Converted here from 24-bit to 16-bit PCM; nothing else changed.
<!-- /more-gear:sounds -->

## Linked-only sources (`manual: true`)

- Kalthallen Cabs free IR library (various 1x12-4x12 cabs): <https://cabs.kalthallen.de/>. Free download; redistribution not granted
- God's Cab (Mesa 4x12 Oversized, 500+ IRs): <https://wilkinsonaudio.com/products/gods-cab>. Free download; redistribution not granted
- IR Cab Library (6 cabs used to develop the Revival/Deluxe pedals): <https://origineffects.com/product/ir-cab-library/>. Free download from the maker; redistribution not granted
- Best IR In The World (free): <https://ml-sound-lab.com/products/best-ir-in-the-world>. Free download; redistribution not granted
- EchoThief impulse response library (real spaces): <https://www.echothief.com/>. Derivative works allowed; other uses need the author's permission
- Freesound impulse responses (filter by licence: Creative Commons 0): <https://freesound.org/search/?q=impulse+response&f=license:%22Creative+Commons+0%22>. Per-file licence; CC0 files may be redistributed (download needs a free account)
- GuitarML ToneLibrary web page (more Proteus/NeuralPi models): <https://guitarml.com/tonelibrary/tonelib-pro.html>. Models are GPL-3.0; the bundled ones above come from the same library

<!-- more-gear:manual -->
- Science Amplification 4x12 (G12H-150/G12H-75/V30) and bass 2x15/6x10 cabinet IRs: <https://www.scienceamps.com/>. Bundled in OpenSauce/rustortion 'used with permission' only; no public licence. Link manufacturer page only.
- Overdriven.fr free cabinet IR packs (e.g. FB-212-VET30 G4: Zilla Fatboy 2x12 with WGS VET30): <https://overdriven.fr/overdriven/index.php/irdownloads/>. Free download, redistribution not allowed - link the page only. A copy on Hugging Face (datasets/sdialog/impulse-responses, licence 'other') must not be used as a source.
<!-- /more-gear:manual -->

TONE3000 is intentionally not mirrored: its terms do not allow redistribution, so the app reaches it through its API instead.

