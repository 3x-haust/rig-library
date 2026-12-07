import json, re
S = '/private/tmp/claude-501/s/710832835142/scratchpad'
sel = json.load(open(S + '/work/selected.json'))

# category per id (explicit), else keyword rules
EXPLICIT = {
 # BOSS
 'boss-ds1':'distortion','boss-ds1w':'distortion','boss-ds2':'distortion','boss-mt2':'distortion','boss-hm2w':'distortion',
 'boss-bd2':'overdrive','boss-sd1':'overdrive','boss-sd1w':'overdrive','boss-od3':'overdrive','boss-bc2':'overdrive',
 'boss-fz5':'fuzz','boss-tb2w':'fuzz','boss-bb1x':'bass-preamp','boss-geb7':'eq','boss-ge7':'eq',
 'boss-ls2':'utility','boss-tu3':'tuner','boss-ns2':'noise-gate','boss-cs3':'compressor','boss-oc5':'octave',
 'boss-ps6':'pitch','boss-sy1':'synth','boss-vb2w':'vibrato','boss-re2':'delay','boss-tr2':'tremolo',
 # misc explicit
 'ehx-lpb1':'boost','ehx-soul-food':'overdrive','ehx-hot-tubes':'overdrive','ehx-pog2':'octave','ehx-micro-pog':'octave','ehx-nano-pog':'octave',
 'ehx-pitchfork':'pitch','ehx-q-tron-plus':'filter','ehx-micro-q-tron':'filter','ehx-superego':'synth','ehx-micro-synth':'synth','ehx-b9':'synth',
 'ehx-small-stone':'phaser','ehx-nano-small-stone':'phaser','ehx-small-clone':'chorus','ehx-deluxe-mistress':'flanger',
 'ehx-holy-grail':'reverb','ehx-holy-grail-nano':'reverb','ehx-cathedral':'reverb','ehx-canyon':'delay','ehx-memory-boy':'delay','ehx-og-memory-man':'delay','ehx-memory-man-550-tt':'delay',
 'dunlop-dvp3':'volume','dunlop-dvp4':'volume','dunlop-jd4s':'vibrato','dunlop-uv1':'vibrato','mxr-m68':'vibrato','fulltone-mdv':'vibrato','digitech-ventura':'vibrato',
 'tc-polytune-3':'tuner','tc-poly3mini':'tuner','tc-poly3noir':'tuner','mooer-baby-tuner':'tuner',
 'tc-ditto':'looper','tc-ditto2':'looper','tc-ditto-2':'looper','digitech-jamman-stereo':'looper','digitech-trio':'looper','mooer-micro-looper':'looper','chasebliss-blooper':'looper',
 'tc-spark-booster':'boost','tc-spark':'boost','tc-mojomojo':'overdrive','tc-dark-matter':'distortion','tc-plethora':'multi',
 'tcelectronic-shaker':'vibrato','tcelectronic-helix':'phaser','tcelectronic-subnup':'octave',
 'walrus-julia':'chorus','walrus-slo':'reverb','walrus-arp87':'delay','walrus-fathom':'reverb','walrus-monument':'tremolo','walrus-deepsix':'compressor',
 'walrus-eras':'distortion','walrus-ironhorse':'distortion','walrus-lillian':'phaser','walrus-mayflower':'overdrive','walrus-voyager':'overdrive',
 'walrus-ages':'overdrive','walrus-kangra':'fuzz','walrus-julianna':'chorus','walrus-descent':'reverb','walrus-polychrome':'flanger','walrus-emissary':'overdrive',
 'jhs-morning-glory-v4':'overdrive','jhs-bonsai':'overdrive','jhs-angry-charlie-v3':'distortion','jhs-kilt-v1':'fuzz','jhs-kilt2':'fuzz','jhs-pulp-n-peel-v4':'compressor',
 'jhs-colour-box':'preamp','jhs-pg14':'distortion','jhs-superbolt-v2':'overdrive','jhs-clover':'preamp','jhs-packrat':'distortion','jhs-at':'distortion',
 'jhs-double-barrel-v4':'overdrive','jhs-spring-tank':'reverb','jhs-lucky-cat-pink':'delay','jhs-panther-cub':'delay','jhs-panther-cup-2':'delay',
 'jhs-bender':'fuzz','jhs-smiley':'fuzz','jhs-charlie-brown-v4':'overdrive','jhs-muffaletta':'fuzz','jhs-notaklon':'overdrive','jhs-hard-drive':'distortion',
 'keeley-compressor-plus':'compressor','keeley-dm-drive':'overdrive','keeley-super-phat-mod':'overdrive','keeley-halo':'delay','keeley-eccos':'delay',
 'keeley-caverns':'delay','keeley-oxblood':'overdrive','keeley-1962x':'overdrive','keeley-neutrino':'filter','keeley-monterey':'fuzz','keeley-dark-side':'fuzz',
 'keeley-blues-disorder':'overdrive','keeley-compressor-mini':'compressor','keeley-gc2':'compressor','keeley-aria':'compressor','keeley-tone-workstation':'overdrive',
 'keeley-super-mod-workstation':'chorus','keeley-red-dirt':'overdrive','keeley-katana':'boost','keeley-mini-katana':'boost','keeley-compressor-4-knob':'compressor',
 'keeley-seafoam':'chorus','keeley-noble-screamer':'overdrive',
 'fulltone-supa-trem':'tremolo','fulltone-plimsoul':'overdrive','fulltone-octafuzz':'fuzz','fulltone-69':'fuzz','fulltone-clyde':'wah',
 'xotic-ep':'boost','xotic-acbooster':'overdrive','xotic-bb':'overdrive','xotic-rcbooster':'boost','xotic-rcboosterv2':'boost','xotic-sl':'overdrive','xotic-sp':'compressor',
 'xotic-soul-driven':'overdrive','xotic-acplus':'overdrive','xotic-bbplus':'overdrive',
 'wampler-tumnus':'overdrive','wampler-tumnus-deluxe':'overdrive','wampler-pantheon':'overdrive','wampler-sovereign':'distortion','wampler-plexidrive':'overdrive',
 'wampler-plexideluxe':'overdrive','wampler-euphoria':'overdrive','wampler-ratsbane':'distortion','wampler-miniego':'compressor','wampler-tweed57':'overdrive',
 'wampler-belle':'overdrive','wampler-terraform':'multi','wampler-paisley':'overdrive','wampler-ego':'compressor','wampler-dualfusion':'overdrive','wampler-tapeecho':'delay',
 'wampler-ego-76':'compressor','wampler-minifaux':'reverb','wampler-triplewreck':'distortion',
 'earthquaker-plumes':'overdrive','earthquaker-afterneath':'reverb','earthquaker-avalanche-run':'delay','earthquaker-dispatch-master':'delay','earthquaker-palisades':'overdrive',
 'earthquaker-hoof':'fuzz','earthquaker-westwood':'overdrive','earthquaker-ghost-echo-v1':'reverb','earthquaker-arrows':'boost','earthquaker-data-corrupter':'synth',
 'earthquaker-space-spiral':'delay','earthquaker-rainbow-machine':'pitch','earthquaker-spires':'fuzz','earthquaker-special-cranker':'overdrive','earthquaker-sea-machine':'chorus',
 'earthquaker-dunes':'overdrive','earthquaker-tone-job':'boost','earthquaker-swiss-things':'utility','earthquaker-bit-commander':'synth','earthquaker-disaster-transport-sr':'delay',
 'earthquaker-astral-destiny':'reverb','earthquaker-black-eye':'utility',
 'darkglass-microtubes-b7k':'bass-preamp','darkglass-microtubes-b7k-ultra':'bass-preamp','darkglass-vintage-microtubes':'bass-preamp','darkglass-alpha-omega':'bass-preamp',
 'darkglass-alpha-omega-ultra':'bass-preamp','darkglass-vintage-ultra':'bass-preamp','darkglass-hyper-luminal':'compressor','darkglass-microtubes-x':'bass-preamp',
 'darkglass-microtubes-x7':'bass-preamp','darkglass-element':'utility','darkglass-harmonic-booster':'bass-preamp','darkglass-b3k':'bass-preamp',
 'darkglass-microtubes-x-ultra':'bass-preamp','darkglass-dfz':'fuzz',
 'tech21-sansamp-gt2':'amp-sim','tech21-flyrig-5':'multi','tech21-sansamp-classic':'amp-sim','tech21-bass-driver-di':'bass-preamp','tech21-vtbassdi':'bass-preamp','tech21-sansamp-bass-driver':'bass-preamp',
 'digitech-whammy':'pitch','digitech-whammy-dt':'pitch','digitech-ricochet':'pitch','digitech-drop':'pitch','digitech-whammy-4':'pitch','digitech-polara':'reverb',
 'digitech-obscura':'delay','digitech-bad-monkey':'overdrive','digitech-grunge':'distortion','digitech-death-metal':'distortion','digitech-digidelay':'delay','digitech-rv7':'reverb',
 'klon-centaur':'overdrive','klon-ktr':'overdrive','analogman-king-of-tone':'overdrive','analogman-prince-of-tone':'overdrive','analogman-beano-boost':'boost','analogman-sunface':'fuzz',
 'analogman-bi-chorus':'chorus','analogman-mini-chorus':'chorus','analogman-ardx20':'delay','analogman-bi-comprossor':'compressor',
 'catalinbread-dirty-little-secret':'overdrive','catalinbread-belle':'boost','catalinbread-echorec':'delay','catalinbread-sabbra-cadabra':'overdrive','catalinbread-galileo':'boost',
 'catalinbread-topanga':'reverb','catalinbread-many-worlds':'phaser','catalinbread-rah':'overdrive','catalinbread-naga-viper':'boost','catalinbread-formula5':'overdrive',
 'catalinbread-supercharged':'overdrive','catalinbread-talisman':'reverb','catalinbread-soft-focus':'reverb',
 'chasebliss-mood':'multi','chasebliss-mood-mk2':'multi','chasebliss-dark-world':'reverb','chasebliss-thermae':'delay','chasebliss-generation-loss-mk2':'vibrato',
 'chasebliss-warped-vinyl-mk2':'vibrato','chasebliss-brothers':'overdrive','chasebliss-habit':'delay','chasebliss-onward':'multi','chasebliss-lossy':'multi','chasebliss-clean':'compressor',
 'eventide-h9-dark':'multi','eventide-space':'reverb','eventide-timefactor':'delay','eventide-pitchfactor':'pitch','eventide-modfactor':'multi','eventide-blackhole':'reverb',
 'eventide-ultratap':'delay','eventide-rose':'delay','eventide-riptide':'overdrive','eventide-knife-drop':'distortion','eventide-h90':'multi',
 'source-audio-collider':'delay','source-audio-c4':'synth','source-audio-eq2':'eq','source-audio-spectrum':'filter','source-audio-atlas':'compressor',
 'source-audio-kingmaker':'fuzz','source-audio-mercury':'multi','source-audio-nemesis':'delay','source-audio-ventris':'reverb','source-audio-true-spring':'reverb',
 'mooer-ocean-machine':'delay','mooer-black-secret':'distortion','mooer-green-mile':'overdrive','mooer-hustle-drive':'overdrive','mooer-ensemble-king':'chorus',
 'mooer-pure-octave':'octave','mooer-reecho':'delay','mooer-shimverb':'reverb','mooer-yellow-comp':'compressor','mooer-blues-crab':'overdrive','mooer-ninety-orange':'phaser','mooer-radar':'amp-sim',
 'fender-ht-distortion':'distortion','fender-ht-overdrive':'overdrive','fender-ht-delay':'delay','fender-ht-reverb':'reverb','fender-ht-fuzz':'fuzz','fender-ht-chorus':'chorus',
 'fender-bends':'compressor','fender-pugilist':'distortion','fender-santa-ana':'overdrive','fender-marine-layer':'reverb','fender-mirror-image':'delay','fender-engager':'boost','fender-mtgla-tube':'distortion',
 'wayhuge-redllama':'overdrive','wayhuge-porkloin':'overdrive','wayhuge-whe707':'delay','wayhuge-echopuss':'delay','wayhuge-conquistador':'fuzz','wayhuge-saucybox':'overdrive','wayhuge-fat-sandwich':'distortion',
 'wayhuge-wm41':'fuzz','wayhuge-swollenpickle':'fuzz','wayhuge-wm22':'overdrive','wayhuge-wm23':'overdrive','wayhuge-wm71':'delay','wayhuge-wm32':'overdrive',
 'line6-hx-stomp':'multi','line6-hx-stomp-xl':'multi','line6-hx-one':'multi','line6-helix':'multi','line6-helix-lt':'multi',
 'line6-dl4':'delay','line6-dl4-mk2':'delay','line6-dm4':'distortion','line6-mm4':'multi','line6-fm4':'filter','line6-verbzilla':'reverb','line6-echo-park':'delay',
 'vox-wah':'wah','vox-bigbadwah':'wah','vox-satchurator':'distortion','vox-ice9':'overdrive','vox-valvenergy-silk-drive':'overdrive',
 'danelectro-back-talk':'delay','danelectro-3699-fuzz':'fuzz','danelectro-the-breakdown':'overdrive','danelectro-fab-tone':'distortion','danelectro-cool-cat':'tremolo',
 'danelectro-daddy-o':'overdrive','danelectro-spring-king':'reverb',
 'aguilar-tone-hammer':'bass-preamp','aguilar-tlc':'compressor','aguilar-octamizer':'octave','aguilar-agro':'overdrive','aguilar-fuzzistor':'fuzz','aguilar-filter-twin':'filter','aguilar-chorusaurus':'chorus',
 'ampeg-sgt-di':'preamp','ampeg-classic-analog-bass-preamp':'bass-preamp','ampeg-octo-comp':'compressor','ampeg-scrambler':'overdrive','ampeg-liquifier':'chorus',
 'origin-cali76-compact-deluxe':'compressor','origin-cali76-bass':'compressor','origin-cali76-stacked':'compressor','origin-revivaldrive':'overdrive','origin-revivaldrivecompact':'overdrive',
 'origin-bassrig-64':'bass-preamp','origin-bassrig':'bass-preamp','origin-cali76-fet-comp':'compressor','origin-sliderig-compact-deluxe-mk2':'compressor','origin-halcyon-gold':'overdrive','origin-dcx-bass':'bass-preamp',
 'zvex-fuzzfactory':'fuzz','zvex-boxofrock':'distortion','zvex-superhardon':'boost','zvex-mastotron':'fuzz','zvex-fuzzfactory-vexter':'fuzz','zvex-boxofrock-vexter':'distortion','zvex-superduper2in1':'boost',
 'dod-250':'overdrive','dod-looking-glass':'overdrive','behringer-to800':'overdrive','behringer-sf300':'fuzz','behringer-uv300':'vibrato','behringer-nr300':'noise-gate',
 'mxr-m75':'distortion','mxr-m101':'phaser','mxr-m102':'compressor','mxr-m103':'fuzz','mxr-m104':'distortion','mxr-m107':'phaser','mxr-m108-black':'eq','mxr-m109-black':'eq',
 'mxr-m117r':'flanger','mxr-m132':'compressor','mxr-m133':'boost','mxr-m134':'chorus','mxr-m135':'noise-gate','mxr-m148':'chorus','mxr-m305':'tremolo','mxr-m169':'delay',
 'mxr-m193':'overdrive','mxr-m234':'chorus','mxr-m288':'octave','mxr-m80':'bass-preamp','mxr-m82':'filter','mxr-m87':'compressor','mxr-m292':'delay','mxr-m299':'delay',
 'mxr-m300':'reverb','mxr-m77':'overdrive','mxr-m78':'distortion','mxr-m116':'distortion','mxr-m290':'phaser','mxr-joshua':'delay','mxr-m173':'fuzz','mxr-m267':'fuzz',
 'mxr-m291':'compressor','mxr-m281':'bass-preamp','mxr-m84':'fuzz','mxr-m195':'noise-gate','mxr-csp027':'overdrive',
 'proco-rat-2':'distortion','proco-turbo-rat':'distortion','proco-lil-rat':'distortion','pro-co-big-box-rat':'distortion',
 'dunlop-gcb95':'wah','dunlop-cbm95':'wah','dunlop-535q':'wah','dunlop-95Q':'wah','dunlop-105q':'wah','dunlop-sc95':'wah',
 'dunlop-ffm1':'fuzz','dunlop-ffm2':'fuzz','dunlop-ffm3':'fuzz','dunlop-jhf1':'fuzz','dunlop-ejf1':'fuzz',
 'ua-golden':'reverb','ua-astra':'multi','ua-starlight':'delay','ua-dream':'amp-sim','ua-ruby':'amp-sim','ua-woodrow':'amp-sim','ua-lion':'amp-sim',
 'ua-1176':'compressor','ua-max':'compressor','ua-teletronix':'compressor','ua-del-verb':'multi','ua-orion':'delay','ua-galaxy':'delay',
 'maxon-od808':'overdrive','maxon-od9':'overdrive','maxon-ad999':'delay','maxon-od808x':'overdrive',
}
KW = [
 (r'tuner|polytune', 'tuner'), (r'loop', 'looper'), (r'wah', 'wah'), (r'volume', 'volume'),
 (r'reverb|verb|hall of fame|spring|cathedral|holy grail|skysurfer|bigsky|blue ?sky|nightsky|cloudburst|flint|space', 'reverb'),
 (r'delay|echo|memory|flashback|timeline|el ?cap|dig|volante|carbon copy|reecho', 'delay'),
 (r'chorus|clone|corona|afterglow|ensemble|dimension', 'chorus'), (r'flang|vortex|mistress', 'flanger'), (r'phase|phaser|stone|helix phaser', 'phaser'),
 (r'trem', 'tremolo'), (r'vibe|vibrato|shaker|rotary|lex', 'vibrato'), (r'octav|pog|sub', 'octave'),
 (r'comp|sustainer', 'compressor'), (r'gate|noise|suppressor|clamp', 'noise-gate'), (r'eq|equaliz', 'eq'),
 (r'boost|booster', 'boost'), (r'fuzz|muff', 'fuzz'), (r'distortion|metal|rat', 'distortion'), (r'overdrive|drive|screamer|blues', 'overdrive'),
 (r'mobius|ola|deco|brigadier|riverside|sunset|compadre|iridium|orbit', None),
]
STRYMON = {'strymon-timeline':'delay','strymon-bigsky':'reverb','strymon-mobius':'multi','strymon-elcap':'delay','strymon-bluesky':'reverb','strymon-flint':'tremolo',
 'strymon-deco':'delay','strymon-brigadier':'delay','strymon-ola':'chorus','strymon-lex':'vibrato','strymon-iridium':'amp-sim','strymon-volante':'delay',
 'strymon-riverside':'overdrive','strymon-sunset':'overdrive','strymon-compadre':'compressor','strymon-cloudburst':'reverb','strymon-bigsky-mx':'reverb','strymon-nightsky':'reverb',
 'strymon-dig':'delay','strymon-orbit':'flanger','strymon-deco-v2':'delay','strymon-elcap-v2':'delay','strymon-flint-v2':'tremolo','strymon-bluesky-v2':'reverb','strymon-dig-v2':'delay'}
EXPLICIT.update(STRYMON)
EXPLICIT.update({'boss-dd3':'delay','boss-dd8':'delay','boss-dd7':'delay','boss-dm2w':'delay','boss-dd500':'delay','boss-ce2w':'chorus','boss-ch1':'chorus','boss-rv6':'reverb',
 'boss-ph3':'phaser','boss-bf3':'flanger','ehx-nano-big-muff-pi':'fuzz','ehx-big-muff-pi-tone-wicker':'fuzz','ehx-op-amp':'fuzz','ehx-bass-big-muff-pi':'fuzz',
 'ehx-big-muff-box':'fuzz','ehx-green-russian':'fuzz','ehx-rams-head-big-muff-pi-j-mascis':'fuzz','ehx-little-big-muff-pi':'fuzz','ehx-black-russian':'fuzz','ehx-germanium-big-muff-pi':'fuzz',
 'ibanez-ts9':'overdrive','ibanez-ts808':'overdrive','ibanez-tube-screamer-mini':'overdrive','ibanez-ts808hw':'overdrive','ibanez-ts9dx':'overdrive','ibanez-ts10':'overdrive',
 'ibanez-ad9':'delay','ibanez-analog-delay-mini':'delay','ibanez-cs9':'chorus','ibanez-ph7':'phaser','ibanez-fl9':'flanger',
 'tc-corona':'chorus','tc-vortex':'flanger','tc-halloffame2':'reverb','tc-hof2-mini':'reverb','tc-flashback2':'delay','tc-flashback2mini':'delay','tc-spectra-comp':'compressor',
 'tc-hypergravity':'compressor','tc-iron-curtain':'noise-gate','tc-sentry':'noise-gate','tc-afterglow':'chorus','tc-skysurfer':'reverb',
 'jhs-3-series-overdrive':'overdrive','jhs-3-series-reverb':'reverb','jhs-3-series-delay':'delay','jhs-3-series-dist':'distortion','jhs-3-series-comp':'compressor','jhs-3-series-fuzz':'fuzz','jhs-3-series-screamer':'overdrive',
 'fulltone-ocd':'overdrive','fulltone-ocd-v2':'overdrive','fulltone-full-drive-v2':'overdrive','fulltone-full-drive-fd-3':'overdrive'})

def category(x):
    pid = x['Image'][:-4]
    if pid in EXPLICIT: return EXPLICIT[pid]
    n = x['Name'].lower()
    for pat, cat in KW:
        if cat and re.search(pat, n): return cat
    return None

if __name__ == '__main__':
    miss = [(x['Image'][:-4], x['Name']) for x in sel if category(x) is None]
    print(len(sel), 'missing', miss)
