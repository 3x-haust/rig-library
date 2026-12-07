# category -> default dsp family
CAT_FAMILY = {
 'overdrive':'overdrive-soft','distortion':'distortion-hard','fuzz':'fuzz-germanium','boost':'boost','compressor':'compressor',
 'noise-gate':'noise-gate','wah':'wah','filter':'wah','eq':'eq-graphic','chorus':'chorus','phaser':'phaser','flanger':'flanger',
 'tremolo':'tremolo','vibrato':'vibe','delay':'delay-digital','reverb':'reverb','octave':'octave','pitch':'octave','volume':'volume',
 'bass-preamp':'bass-preamp','amp-sim':'overdrive-amp','preamp':'overdrive-amp','synth':'other','multi':'other','looper':'other',
 'tuner':'other','utility':'other',
}
# typical voicing per family (basis: typical)
TYPICAL = {
 'overdrive-soft': dict(preHighpassHz=720, midHumpHz=720, midHumpDb=6, gainDbMin=12, gainDbMax=41, toneHzMin=700, toneHzMax=5000, clipping='soft-symmetric-diodes'),
 'overdrive-transparent': dict(preHighpassHz=150, midHumpHz=1000, midHumpDb=3, gainDbMin=0, gainDbMax=30, toneHzMin=1500, toneHzMax=8000, cleanBlend=0.4, clipping='soft'),
 'overdrive-amp': dict(preHighpassHz=200, midHumpHz=800, midHumpDb=2, gainDbMin=6, gainDbMax=45, toneHzMin=1000, toneHzMax=6000, clipping='asymmetric-tube-like'),
 'distortion-hard': dict(preHighpassHz=300, gainDbMin=20, gainDbMax=65, toneHzMin=500, toneHzMax=6000, clipping='hard-diodes-to-ground'),
 'fuzz-germanium': dict(preHighpassHz=60, gainDbMin=20, gainDbMax=45, transistor='germanium', clipping='asymmetric-transistor'),
 'fuzz-muff': dict(preHighpassHz=100, gainDbMin=40, gainDbMax=70, toneLowpassHz=400, toneHighpassHz=1200, toneScoopHz=1000, toneScoopDb=-10),
 'boost': dict(preHighpassHz=30, gainDbMin=0, gainDbMax=20),
 'compressor': dict(ratio=8, attackMs=5, releaseMs=200, thresholdDbMin=-40, thresholdDbMax=0, makeupDbMax=20),
 'noise-gate': dict(thresholdDbMin=-80, thresholdDbMax=-20, releaseMs=100),
 'wah': dict(fMinHz=400, fMaxHz=2200, q=5),
 'eq-graphic': dict(bandsHz=[100,200,400,800,1600,3200,6400], rangeDb=15),
 'chorus': dict(delayMs=7, depthMs=3, rateHzMin=0.1, rateHzMax=8),
 'phaser': dict(stages=4, centerHz=800, rateHzMin=0.1, rateHzMax=10),
 'flanger': dict(delayMsMin=0.5, delayMsMax=8, rateHzMin=0.05, rateHzMax=5),
 'tremolo': dict(rateHzMin=0.5, rateHzMax=12, shape='sine'),
 'vibe': dict(stages=4, rateHzMin=0.5, rateHzMax=10),
 'delay-digital': dict(timeMsMin=20, timeMsMax=1000, repeatsLowpassHz=None),
 'delay-analog': dict(timeMsMin=20, timeMsMax=600, repeatsLowpassHz=3000),
 'delay-tape': dict(timeMsMin=50, timeMsMax=800, repeatsLowpassHz=4000, wowFlutter=0.3),
 'reverb': dict(decaySMin=0.3, decaySMax=6, type='hall'),
 'octave': dict(voices=[-12], mode='octaver'),
 'volume': dict(taper='log'),
 'bass-preamp': dict(preHighpassHz=30, cleanBlend=0.5, gainDbMin=0, gainDbMax=40, lowShelfHz=80, highShelfHz=4000),
 'other': dict(),
}
# id -> (family, voicing overrides, basis)
OV = {
 # TS family
 'ibanez-ts808': ('overdrive-soft', dict(gainDbMin=21, gainDbMax=41, toneHzMin=720, toneHzMax=3200), 'circuit'),
 'ibanez-ts9': ('overdrive-soft', dict(gainDbMin=21, gainDbMax=41, toneHzMin=720, toneHzMax=3200), 'circuit'),
 'ibanez-ts808hw': ('overdrive-soft', dict(gainDbMin=21, gainDbMax=41, toneHzMin=720, toneHzMax=3200), 'circuit'),
 'ibanez-tube-screamer-mini': ('overdrive-soft', dict(gainDbMin=21, gainDbMax=41), 'circuit'),
 'ibanez-ts9dx': ('overdrive-soft', dict(gainDbMin=21, gainDbMax=44), 'circuit'),
 'ibanez-ts10': ('overdrive-soft', dict(gainDbMin=21, gainDbMax=41), 'circuit'),
 'maxon-od808': ('overdrive-soft', dict(gainDbMin=21, gainDbMax=41, toneHzMin=720, toneHzMax=3200), 'circuit'),
 'maxon-od9': ('overdrive-soft', dict(gainDbMin=21, gainDbMax=41), 'circuit'),
 'maxon-od808x': ('overdrive-soft', dict(gainDbMin=21, gainDbMax=46), 'circuit'),
 'boss-sd1': ('overdrive-soft', dict(clipping='soft-asymmetric-diodes', gainDbMin=20, gainDbMax=42), 'circuit'),
 'boss-sd1w': ('overdrive-soft', dict(clipping='soft-asymmetric-diodes', gainDbMin=20, gainDbMax=42), 'circuit'),
 'boss-od3': ('overdrive-soft', dict(preHighpassHz=300, midHumpDb=3), 'typical'),
 # transparent / Klon-ish
 **{k: ('overdrive-transparent', {}, 'typical') for k in ['klon-ktr','jhs-notaklon','origin-halcyon-gold','wampler-tumnus','wampler-tumnus-deluxe','analogman-king-of-tone','analogman-prince-of-tone','jhs-morning-glory-v4','wampler-paisley','wampler-pantheon','earthquaker-westwood','mxr-csp027','ehx-soul-food','xotic-acbooster','xotic-acplus','xotic-soul-driven','keeley-blues-disorder','walrus-mayflower','fulltone-full-drive-v2','fulltone-full-drive-fd-3','xotic-sl','keeley-oxblood','jhs-double-barrel-v4','earthquaker-special-cranker','walrus-voyager','walrus-ages','catalinbread-belle']},
 'klon-centaur': ('overdrive-transparent', dict(cleanBlend=0.5, midHumpHz=1000, midHumpDb=3, clipping='germanium-diodes'), 'circuit'),
 # amp-like
 **{k: ('overdrive-amp', {}, 'typical') for k in ['boss-bd2','boss-bc2','fulltone-ocd','fulltone-ocd-v2','xotic-bb','xotic-bbplus','wampler-plexidrive','wampler-plexideluxe','wampler-tweed57','wampler-sovereign','wampler-euphoria','wampler-dualfusion','catalinbread-dirty-little-secret','catalinbread-sabbra-cadabra','catalinbread-rah','catalinbread-formula5','catalinbread-supercharged','jhs-angry-charlie-v3','jhs-charlie-brown-v4','jhs-superbolt-v2','jhs-pg14','jhs-hard-drive','dod-250','strymon-riverside','strymon-sunset','eventide-riptide','ehx-hot-tubes','mxr-m77','keeley-1962x','keeley-dm-drive','keeley-super-phat-mod','keeley-tone-workstation','origin-revivaldrive','origin-revivaldrivecompact','vox-ice9','vox-valvenergy-silk-drive','fender-santa-ana','wayhuge-redllama','wayhuge-wm23','wayhuge-porkloin','wayhuge-saucybox','wayhuge-wm32','wayhuge-wm22','earthquaker-dunes','earthquaker-palisades','chasebliss-brothers','walrus-emissary','danelectro-daddy-o','danelectro-the-breakdown','zvex-boxofrock','zvex-boxofrock-vexter','fulltone-plimsoul','mooer-blues-crab','behringer-to800','aguilar-agro','ampeg-scrambler']},
 'boss-bd2': ('overdrive-amp', dict(preHighpassHz=150, gainDbMin=10, gainDbMax=50, clipping='asymmetric-discrete'), 'circuit'),
 'fulltone-ocd': ('overdrive-amp', dict(gainDbMin=10, gainDbMax=45, clipping='mosfet-hard'), 'circuit'),
 # hard distortion
 'proco-rat-2': ('distortion-hard', dict(preHighpassHz=60, shelfHz=1500, gainDbMin=0, gainDbMax=67, filterLowpassHzMin=475, filterLowpassHzMax=32000, clipping='hard-1N914-to-ground'), 'circuit'),
 'proco-turbo-rat': ('distortion-hard', dict(preHighpassHz=60, shelfHz=1500, gainDbMax=67, filterLowpassHzMin=475, filterLowpassHzMax=32000, clipping='hard-LEDs-to-ground'), 'circuit'),
 'proco-lil-rat': ('distortion-hard', dict(preHighpassHz=60, shelfHz=1500, gainDbMax=67, filterLowpassHzMin=475, filterLowpassHzMax=32000), 'circuit'),
 'pro-co-big-box-rat': ('distortion-hard', dict(preHighpassHz=60, shelfHz=1500, gainDbMax=67, filterLowpassHzMin=475, filterLowpassHzMax=32000), 'circuit'),
 'boss-ds1': ('distortion-hard', dict(preHighpassHz=100, gainDbMin=20, gainDbMax=55, toneScoopHz=500, toneScoopDb=-6, toneLowpassHz=230, toneHighpassHz=1500), 'circuit'),
 'boss-ds1w': ('distortion-hard', dict(preHighpassHz=100, gainDbMin=20, gainDbMax=55, toneScoopHz=500, toneScoopDb=-6), 'circuit'),
 'mxr-m104': ('distortion-hard', dict(preHighpassHz=700, gainDbMin=0, gainDbMax=46, clipping='hard-germanium-diodes-to-ground'), 'circuit'),
 'boss-mt2': ('distortion-hard', dict(gainDbMax=70, paramEq=True, midHzMin=200, midHzMax=5000), 'typical'),
 'boss-hm2w': ('distortion-hard', dict(gainDbMax=60, lowBoostHz=100, highBoostHz=1000, character='chainsaw'), 'typical'),
 # muff
 **{k: ('fuzz-muff', {}, 'circuit') for k in ['ehx-big-muff-box','ehx-nano-big-muff-pi','ehx-big-muff-pi-tone-wicker','ehx-op-amp','ehx-bass-big-muff-pi','ehx-green-russian','ehx-rams-head-big-muff-pi-j-mascis','ehx-little-big-muff-pi','ehx-black-russian','ehx-germanium-big-muff-pi','jhs-muffaletta','earthquaker-hoof','wayhuge-wm41','wayhuge-swollenpickle','darkglass-dfz','keeley-dark-side','source-audio-kingmaker','walrus-kangra']},
 # germanium / silicon fuzz
 'dunlop-ffm2': ('fuzz-germanium', dict(transistor='germanium', gainDbMax=40), 'circuit'),
 'dunlop-ffm1': ('fuzz-germanium', dict(transistor='silicon', gainDbMax=45), 'circuit'),
 'dunlop-ffm3': ('fuzz-germanium', dict(transistor='silicon', gainDbMax=45), 'circuit'),
 'dunlop-jhf1': ('fuzz-germanium', dict(transistor='silicon', gainDbMax=45), 'circuit'),
 'dunlop-ejf1': ('fuzz-germanium', dict(transistor='silicon', gainDbMax=45), 'circuit'),
 'analogman-sunface': ('fuzz-germanium', dict(transistor='germanium'), 'circuit'),
 'boss-tb2w': ('fuzz-germanium', dict(transistor='germanium', stages=3), 'circuit'),
 'jhs-bender': ('fuzz-germanium', dict(transistor='silicon', stages=3), 'typical'),
 'mxr-m173': ('fuzz-germanium', dict(transistor='silicon'), 'circuit'),
 'mxr-m267': ('fuzz-germanium', dict(transistor='silicon', octaveUp=True), 'circuit'),
 'mxr-m103': ('fuzz-germanium', dict(transistor='silicon', octaveUp=True, octaveDown=True), 'circuit'),
 'fulltone-octafuzz': ('fuzz-germanium', dict(transistor='silicon', octaveUp=True), 'circuit'),
 'behringer-sf300': ('fuzz-germanium', dict(transistor='silicon', octaveUp=True), 'typical'),
 'zvex-fuzzfactory': ('fuzz-germanium', dict(transistor='germanium', gatedStarve=True), 'circuit'),
 'zvex-fuzzfactory-vexter': ('fuzz-germanium', dict(transistor='germanium', gatedStarve=True), 'circuit'),
 'zvex-mastotron': ('fuzz-muff', {}, 'typical'),
 # boosts
 'mxr-m133': ('boost', dict(gainDbMax=26), 'circuit'), 'xotic-ep': ('boost', dict(gainDbMax=20, midHumpHz=2000, midHumpDb=2), 'circuit'),
 'ehx-lpb1': ('boost', dict(gainDbMax=24), 'circuit'), 'tc-spark-booster': ('boost', dict(gainDbMax=26), 'circuit'), 'tc-spark': ('boost', dict(gainDbMax=20), 'circuit'),
 'analogman-beano-boost': ('boost', dict(preHighpassHz=1500, gainDbMax=25, transistor='germanium', type='treble-booster'), 'circuit'),
 'keeley-katana': ('boost', dict(gainDbMax=34), 'typical'), 'keeley-mini-katana': ('boost', dict(gainDbMax=34), 'typical'),
 'zvex-superhardon': ('boost', dict(gainDbMax=23), 'typical'), 'fender-engager': ('boost', {}, 'typical'),
 'catalinbread-galileo': ('boost', dict(midHumpHz=1500, midHumpDb=4), 'typical'), 'catalinbread-naga-viper': ('boost', dict(preHighpassHz=1500, type='treble-booster'), 'typical'),
 'earthquaker-arrows': ('boost', dict(preHighpassHz=300, gainDbMax=20), 'typical'), 'earthquaker-tone-job': ('boost', {}, 'typical'),
 'xotic-rcbooster': ('boost', dict(gainDbMax=20, bassShelfHz=100, trebleShelfHz=3000), 'typical'), 'xotic-rcboosterv2': ('boost', dict(gainDbMax=20), 'typical'),
 # compressors
 'mxr-m102': ('compressor', dict(type='OTA', ratio=20, attackMs=5, releaseMs=250), 'circuit'),
 'mxr-m291': ('compressor', dict(type='OTA', ratio=20, attackMs=5, releaseMs=250), 'circuit'),
 'boss-cs3': ('compressor', dict(type='VCA', ratio=10, attackMsMin=2, attackMsMax=50), 'typical'),
 'keeley-compressor-plus': ('compressor', dict(type='OTA', ratio=10, blend=True), 'circuit'),
 'origin-cali76-compact-deluxe': ('compressor', dict(type='FET-1176', ratio=4, attackMsMin=0.02, attackMsMax=0.8, releaseMsMin=50, releaseMsMax=1100), 'circuit'),
 'ua-1176': ('compressor', dict(type='FET-1176', ratioOptions=[4,8,12,20], attackMsMin=0.02, attackMsMax=0.8, releaseMsMin=50, releaseMsMax=1100), 'circuit'),
 'ua-teletronix': ('compressor', dict(type='optical-LA-2A', attackMs=10, releaseMsMin=60, releaseMsMax=5000), 'circuit'),
 'xotic-sp': ('compressor', dict(type='OTA', blend=True), 'typical'),
 # wah
 'dunlop-gcb95': ('wah', dict(fMinHz=450, fMaxHz=1600, q=6, inductor=True), 'circuit'),
 'dunlop-cbm95': ('wah', dict(fMinHz=450, fMaxHz=1600, q=6), 'circuit'),
 'dunlop-535q': ('wah', dict(fMinHz=300, fMaxHz=2200, qMin=2, qMax=10, boostDbMax=16), 'typical'),
 'dunlop-95Q': ('wah', dict(fMinHz=350, fMaxHz=2000, qMin=3, qMax=8), 'typical'),
 'dunlop-sc95': ('wah', dict(fMinHz=450, fMaxHz=1600, q=6), 'typical'),
 'dunlop-105q': ('wah', dict(fMinHz=200, fMaxHz=1200, q=5, instrument='bass'), 'typical'),
 'vox-wah': ('wah', dict(fMinHz=500, fMaxHz=1800, q=5, inductor=True), 'circuit'),
 'vox-bigbadwah': ('wah', dict(fMinHz=450, fMaxHz=1800, q=5), 'typical'),
 'fulltone-clyde': ('wah', dict(fMinHz=400, fMaxHz=2000, q=6), 'typical'),
 # envelope filters
 **{k: ('wah', dict(mode='envelope', fMinHz=200, fMaxHz=3000, q=6), 'typical') for k in ['ehx-q-tron-plus','ehx-micro-q-tron','mxr-m82','keeley-neutrino','aguilar-filter-twin','source-audio-spectrum','line6-fm4']},
 # eq
 'boss-ge7': ('eq-graphic', dict(bandsHz=[100,200,400,800,1600,3200,6400], rangeDb=15), 'circuit'),
 'boss-geb7': ('eq-graphic', dict(bandsHz=[50,120,400,500,800,4500,10000], rangeDb=15), 'circuit'),
 'mxr-m108-black': ('eq-graphic', dict(bandsHz=[31.25,62.5,125,250,500,1000,2000,4000,8000,16000], rangeDb=12), 'circuit'),
 'mxr-m109-black': ('eq-graphic', dict(bandsHz=[100,200,400,800,1600,3200], rangeDb=18), 'circuit'),
 'source-audio-eq2': ('eq-graphic', dict(bandsHz=[31,62,125,250,500,1000,2000,4000,8000,16000], rangeDb=12), 'typical'),
 # modulation
 'mxr-m101': ('phaser', dict(stages=4, rateHzMin=0.1, rateHzMax=10), 'circuit'),
 'mxr-m290': ('phaser', dict(stages=4, rateHzMin=0.1, rateHzMax=10), 'circuit'),
 'mxr-m107': ('phaser', dict(stages=10), 'circuit'),
 'ehx-small-stone': ('phaser', dict(stages=4, type='OTA'), 'circuit'), 'ehx-nano-small-stone': ('phaser', dict(stages=4, type='OTA'), 'circuit'),
 'boss-ph3': ('phaser', dict(stagesOptions=[4,8,10,12]), 'circuit'),
 'boss-ce2w': ('chorus', dict(delayMs=5, depthMs=2.5, rateHzMin=0.2, rateHzMax=7, bbd=True), 'circuit'),
 'ehx-small-clone': ('chorus', dict(bbd=True), 'circuit'),
 'mxr-m117r': ('flanger', dict(delayMsMin=0.3, delayMsMax=7, bbd=True), 'circuit'),
 'ehx-deluxe-mistress': ('flanger', dict(bbd=True), 'circuit'),
 **{k: ('vibe', dict(stages=4, lampLfo=True), 'circuit') for k in ['dunlop-uv1','mxr-m68','fulltone-mdv','dunlop-jd4s','digitech-ventura','behringer-uv300']},
 'boss-vb2w': ('vibe', dict(type='pitch-vibrato-bbd'), 'circuit'), 'tcelectronic-shaker': ('vibe', dict(type='pitch-vibrato'), 'typical'),
 'strymon-lex': ('vibe', dict(type='rotary-speaker'), 'typical'),
 'chasebliss-warped-vinyl-mk2': ('vibe', dict(type='pitch-vibrato'), 'typical'), 'chasebliss-generation-loss-mk2': ('delay-tape', dict(timeMsMin=0, timeMsMax=0, wowFlutter=1.0, type='vhs-wobble'), 'typical'),
 # delays
 **{k: ('delay-analog', {}, 'circuit') for k in ['boss-dm2w','mxr-m169','mxr-m292','mxr-m299','ehx-memory-boy','ehx-og-memory-man','ehx-memory-man-550-tt','ibanez-ad9','ibanez-analog-delay-mini','maxon-ad999','analogman-ardx20','wayhuge-whe707','wayhuge-wm71','jhs-panther-cub','jhs-panther-cup-2','strymon-brigadier','wayhuge-echopuss']},
 'boss-dm2w': ('delay-analog', dict(timeMsMin=20, timeMsMax=300, timeMsMaxCustom=800), 'circuit'),
 'mxr-m169': ('delay-analog', dict(timeMsMin=20, timeMsMax=600), 'circuit'),
 'ehx-og-memory-man': ('delay-analog', dict(timeMsMin=30, timeMsMax=550, chorusVibrato=True), 'circuit'),
 'ibanez-ad9': ('delay-analog', dict(timeMsMin=20, timeMsMax=300), 'circuit'),
 'maxon-ad999': ('delay-analog', dict(timeMsMin=20, timeMsMax=600), 'circuit'),
 **{k: ('delay-tape', {}, 'typical') for k in ['strymon-elcap','strymon-elcap-v2','strymon-deco','strymon-deco-v2','boss-re2','catalinbread-echorec','wampler-tapeecho','jhs-lucky-cat-pink','ua-orion','ua-galaxy','keeley-halo','fender-ht-delay']},
 'boss-re2': ('delay-tape', dict(timeMsMin=50, timeMsMax=1000, springReverb=True), 'typical'),
 'boss-dd3': ('delay-digital', dict(timeMsMin=12.5, timeMsMax=800), 'circuit'),
 'boss-dd7': ('delay-digital', dict(timeMsMin=1, timeMsMax=6400), 'circuit'),
 'boss-dd8': ('delay-digital', dict(timeMsMin=1, timeMsMax=10000), 'circuit'),
 'tc-flashback2': ('delay-digital', dict(timeMsMin=20, timeMsMax=7000), 'typical'),
 # reverbs
 'boss-rv6': ('reverb', dict(type='multi', decaySMax=10), 'typical'),
 **{k: ('reverb', dict(type='spring', decaySMin=1, decaySMax=4), 'typical') for k in ['jhs-spring-tank','danelectro-spring-king','wampler-minifaux','source-audio-true-spring','catalinbread-topanga','fender-marine-layer']},
 'ehx-holy-grail-nano': ('reverb', dict(typeOptions=['spring','hall','flerb']), 'typical'),
 'ehx-holy-grail': ('reverb', dict(typeOptions=['spring','hall','flerb']), 'typical'),
 # octave / pitch
 'boss-oc5': ('octave', dict(voices=[-12,-24,12], mode='poly'), 'typical'),
 'ehx-pog2': ('octave', dict(voices=[-24,-12,12,24], mode='poly'), 'typical'),
 'ehx-micro-pog': ('octave', dict(voices=[-12,12], mode='poly'), 'typical'),
 'ehx-nano-pog': ('octave', dict(voices=[-12,12], mode='poly'), 'typical'),
 'tcelectronic-subnup': ('octave', dict(voices=[-24,-12,12], mode='poly'), 'typical'),
 'mxr-m288': ('octave', dict(voices=[-12], mode='mono-analog', instrument='bass'), 'circuit'),
 'aguilar-octamizer': ('octave', dict(voices=[-12], mode='mono-analog', instrument='bass'), 'circuit'),
 'mooer-pure-octave': ('octave', dict(voices=[-24,-12,12,24]), 'typical'),
 **{k: ('octave', dict(mode='pitch-shift', semitonesMin=-24, semitonesMax=24, expression=True), 'typical') for k in ['digitech-whammy','digitech-whammy-dt','digitech-ricochet','digitech-whammy-4','digitech-drop','ehx-pitchfork','boss-ps6','eventide-pitchfactor','earthquaker-rainbow-machine']},
 # bass
 'tech21-bass-driver-di': ('bass-preamp', dict(type='sansamp', blend=True, bassShelfHz=80, trebleShelfHz=3000, gainDbMax=40), 'circuit'),
 'darkglass-microtubes-b7k': ('bass-preamp', dict(type='parallel-distortion', blend=True, eqBandsHz=[80,500,1500,5000]), 'circuit'),
 'darkglass-b3k': ('bass-preamp', dict(type='parallel-distortion', blend=True), 'circuit'),
 'boss-bb1x': ('bass-preamp', dict(type='parallel-distortion', blend=True), 'typical'),
 # noise gates
 'boss-ns2': ('noise-gate', dict(thresholdDbMin=-80, thresholdDbMax=-10, decayMsMin=10, decayMsMax=1000), 'typical'),
}

def dsp_for(pid, category):
    if pid in OV:
        fam, v, basis = OV[pid]
    else:
        fam, v, basis = CAT_FAMILY[category], {}, 'typical'
    voicing = dict(TYPICAL.get(fam, {}))
    voicing.update(v)
    voicing = {k: val for k, val in voicing.items() if val is not None}
    voicing['basis'] = basis
    return {'family': fam, 'voicing': voicing}
