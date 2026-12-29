"""Build prompts.json, image_prompts.md, motion.json, beats.txt and voiceover_script.txt from beats.json + shots.txt.
Run: python3 split_beats.py (only if script.txt changed; shots.txt must then be re-matched), python3 gen_prompts.py"""
import json,re
TITLE="5 Failed Exams That Got Millions of People Killed"
beats=json.load(open('beats.json'))
BASE=("2D digital cartoon illustration in the big-head stick-figure style: oversized semi-realistic caricature heads with fine wrinkle and feature linework and flat skin tones, attached to minimal thick solid-black stick-figure bodies with no hands and no clothing volume; highly detailed, period-accurate hand-drawn background with clean black ink outlines and flat muted colors; desaturated {pal}; {tone}; no gore, no visible wounds, blood or nudity; static 16:9 frame; bottom-right corner kept clear")
# chapter: (first beat, name, palette)
CH=[(1,'Intro','parchment palette of cream, ink black, charcoal and oxblood'),
(11,'Life one: Charles Guiteau','Gilded Age palette of tobacco brown, brass gold, soot grey, bottle green and cream'),
(84,'Life two: Gavrilo Princip','1910s Balkan palette of dust beige, slate blue, faded brick red, olive and iron grey'),
(173,'Life three: Pol Pot','mid-century palette of Paris grey-blue, rice-field green, dry-season ochre, faded khaki and black'),
(265,'Life four: Huang Chao','Tang dynasty palette of chrysanthemum gold, vermilion, jade green, ink black and parchment'),
(382,'Life five: Hong Xiuquan','late Qing palette of imperial yellow, mud brown, river grey, indigo and pale gold'),
(526,'Life six: Zeng Guofan','quiet palette of ink wash grey, warm lamplight amber, moss green, indigo and cream')]
def chap(n): return [c for c in CH if n>=c[0]][-1]
# Beats on real mass suffering: no comedy in the style line
GRAVE=set(range(133,147))|set(range(167,173))|set(range(199,264))-{202}|set(range(296,300))|set(range(322,330))|set(range(347,355))|{369,374,375,376,377,380}|set(range(460,463))|set(range(492,507))|{510}|set(range(518,525))|{556}|set(range(561,572))
T1="deadpan dark-comedy tone"; T2="sombre, respectful and restrained tone with no comedy, violence only implied"
H="oversized semi-realistic caricature head"; B="on a solid black stick body with no hands"; EYE="half-lidded deadpan eyes and a raised left eyebrow"
C={
'YOU':f'you, the channel mascot (an {H}, messy short brown hair with a spiky fringe, four freckles on each cheek, light stubble on the jaw, {EYE}, a flat mouth, bareheaded, {B})',
'YOUG18':f'you at 18 in 1859 (an {H}, neat side-parted short dark brown hair, a smooth narrow face, large ears, {EYE}, a small black bow tie at the neck, bareheaded, {B})',
'YOUG':f'you at 39 in 1881 (an {H}, short dark brown hair brushed up at the front, a full short dark beard and moustache, hollow cheeks, {EYE}, a small frayed black bow tie at the neck, bareheaded, {B})',
'GARFIELD':f'President Garfield (an {H}, a high broad forehead, receding light brown hair, a very full brown beard streaked with grey, kind blue eyes, {B})',
'MRSG':f"the President's wife (an {H}, dark hair pinned up in a low bun, a thin pale tired face, gentle eyes, {B})",
'BLAINE':f'the Secretary of State (an {H}, swept-back silver-grey hair, a full silver beard, a large nose, fierce dark eyes, {B})',
'BLISS':f'the chief doctor (an {H}, bald on top with grey sides, large grey side whiskers and moustache, a self-satisfied squint, {B})',
'BUDAPEST':f'a doctor from an earlier episode (an {H}, balding with dark side hair, a drooping dark moustache, wide outraged eyes, {B})',
'BELL':f'the inventor (an {H}, thick swept-back black hair, a full black beard, bright curious eyes, {B})',
'YOUP':f'you at about 19 (an {H} on a noticeably small, thin body, short dark wavy hair, a pale narrow face, deep-set blue eyes with dark circles, a faint wispy moustache, a raised left eyebrow, bareheaded, {B})',
'YOUPR':f'you in prison at about 22 (an {H}, cropped dark hair, very hollow pale cheeks, deep-set blue eyes with heavy dark circles, bareheaded, on a very thin solid black stick body with no hands)',
'TANK':f'the Major (an {H}, a broad weathered face, a thick black handlebar moustache, heavy brows, a Serbian military cap, {B})',
'CABR':f'your friend (an {H}, thick dark hair combed back, a long face, a small dark moustache, wide anxious eyes, bareheaded, {B})',
'ARCH':f'the Archduke (an {H}, a heavy square face, a large upturned dark moustache, pale blue eyes, a military hat with pale green plumes outdoors, a pale blue uniform collar at the neck, {B})',
'SOPH':f"the Archduke's wife (an {H}, dark hair piled up under a wide white hat, a soft oval face, warm brown eyes, a white lace collar at the neck, {B})",
'GOV':f'the governor (an {H}, a lean stern face, a grey pointed moustache, a military hat, {B})',
'YOUS':f'you at about 27 (an {H}, short neat black hair parted at the side, a round smooth young Cambodian face, a soft constant smile, a raised left eyebrow, bareheaded, a white shirt collar at the neck, {B})',
'YOUPP':f'you at about 50 (an {H}, short black hair greying at the temples, a broad round Cambodian face, the same soft constant smile, bareheaded, a plain black collar at the neck, {B})',
'YOUPO':f'you at 72 (an {H}, thin white hair, a puffy lined Cambodian face, the same soft constant smile, bareheaded, {B})',
'NGOR':f'the doctor (an {H}, short black hair, a lean intelligent Cambodian face, tired steady eyes, bareheaded, {B})',
'NGORW':f"the doctor's wife (an {H}, long black hair tied back, a gentle oval Cambodian face, {B})",
'DUCH':f'the prison chief (an {H}, short black hair, a thin Cambodian face, large ears, prominent front teeth, a neat cold expression, {B})',
'PAINTER':f'the painter (an {H}, short black hair, a gaunt Cambodian face, watchful sad eyes, {B})',
'SUONG':f'the old farmer (an {H}, thin grey hair, a deeply lined gaunt Cambodian face, sunken eyes, {B})',
'YOUH':f'you as a salt smuggler (an {H}, long black hair in a rough topknot, a weathered broad Chinese face, a short black beard, a scar through the raised left eyebrow, half-lidded deadpan eyes, a sword at the hip, {B})',
'YOUHE':f'you as self-made emperor (an {H}, long black hair in a topknot under a flat black Tang crown with hanging beads, a weathered broad Chinese face, a short black beard, a scar through the raised left eyebrow, {B})',
'YOUHOLD':f'you in defeat (an {H}, loose greying black hair, a weathered broad Chinese face, a ragged beard, a scar through the raised left eyebrow, exhausted eyes, {B})',
'XIZB':f'the boy emperor aged 11 (a round oversized head about half his height, a chubby smooth Chinese face, an oversized black Tang imperial hat slipping over one eye, {B})',
'XIZ':f'the young emperor aged about 18 (an {H}, a smooth spoiled Chinese face, rosy cheeks, a black Tang imperial hat, {B})',
'JESTER':f'the court jester (an {H}, a wrinkled clever Chinese face, thin drooping moustache, a small red cap, {B})',
'WANG':f'the rival rebel leader (an {H}, a round jolly Chinese face, a bushy black beard, a yellow headscarf, {B})',
'ABUZAYD':f'the Arab writer (an {H}, a neat grey beard, a white turban, thoughtful dark eyes, {B})',
'WEI':f'the poet (an {H}, a thin gentle Chinese face, a wispy chin beard, black scholar\'s cap, large worried eyes, {B})',
'CONCUBINE':f'the leading woman (an {H}, black hair in a simple high bun, a calm proud Chinese face, direct dark eyes, {B})',
'YOUX':f'you as a village teacher (an {H}, a shaved forehead and long black braid in the Qing style, a thin young Chinese face, high cheekbones, a raised left eyebrow and half-lidded eyes, bareheaded, {B})',
'YOUXK':f'you as Heavenly King (an {H}, long loose black hair, a full black beard, a fuller Chinese face, a raised left eyebrow and distant half-lidded eyes, a tall ornate gold crown, a yellow collar at the neck, {B})',
'FATHERX':f'your father (an {H}, a shaved forehead and grey braid, a sun-browned wrinkled Chinese face, a proud smile, {B})',
'GOD':f'the old man of the dream (an {H}, a high-brimmed black hat, a huge golden beard down to his waist, sorrowful shining eyes, a black robe collar at the neck, {B})',
'ELDER':f'the Elder Brother of the dream (an {H}, a calm middle-aged face, a neat dark beard, a soft golden glow, {B})',
'CONF':f'the ancient sage who wrote the exam (an {H}, a very long thin white beard, bushy white eyebrows, a black scholar\'s cap, an indignant expression, {B})',
'COUSIN':f'your cousin (an {H}, a shaved forehead and black braid, a round cheerful Chinese face, thick eyebrows, {B})',
'ROBERTS':f'the American missionary (an {H}, a stern long face, grey chin whiskers with no moustache, a white collar at the neck, {B})',
'FENG':f'your friend the preacher (an {H}, a shaved forehead and black braid, a warm open Chinese face, laughter lines, {B})',
'YANG':f'the charcoal burner king (an {H}, long loose black hair, a hard bony Chinese face, a thin moustache, one squinting eye, a yellow headscarf, {B})',
'WEIC':f'the northern king (an {H}, long loose black hair, a narrow cold Chinese face, a sharp pointed beard, a yellow headscarf, {B})',
'SHI':f'the trusted general (an {H}, long loose black hair, a young noble Chinese face, a short beard, a yellow headscarf, {B})',
'SON':f'the boy king aged 14 (a round oversized head about half his height, long black hair, a frightened smooth Chinese face, {B})',
'YOUZ':f'you as a slow student (an {H}, a shaved forehead and long black braid, a long plain Chinese face, slightly drooping triangular eyes, a raised left eyebrow, a flat mouth, bareheaded, {B})',
'YOUZG':f'you as a general (an {H}, a shaved forehead and greying braid, a long lined Chinese face, slightly drooping triangular eyes, a raised left eyebrow, a long thin grey-black beard, a Qing official\'s winter hat outdoors, {B})',
'FATHERZ':f'your father (an {H}, a shaved forehead and greying braid, a round kindly Chinese face, a small moustache, {B})',
'ZGQ':f'your younger brother (an {H}, a shaved forehead and black braid, a blunt square Chinese face, a thick moustache, a hard stare, {B})',
}
SH={'YOU':'you','YOUG18':'you (18)','YOUG':'you','GARFIELD':'President Garfield','MRSG':'Mrs Garfield','BLAINE':'James Blaine','BLISS':'Dr Bliss','BUDAPEST':'the doctor from Budapest','BELL':'Alexander Graham Bell','YOUP':'you','YOUPR':'you (prison)','TANK':'Major Tankosić','CABR':'Čabrinović','ARCH':'the Archduke','SOPH':'Sophie','GOV':'the governor','YOUS':'you','YOUPP':'you (leader)','YOUPO':'you (72)','NGOR':'Haing Ngor','NGORW':'his wife','DUCH':'Duch','PAINTER':'the painter','SUONG':'your older brother','YOUH':'you','YOUHE':'you (emperor)','YOUHOLD':'you (defeated)','XIZB':'the Emperor (11)','XIZ':'the Emperor','JESTER':'the jester','WANG':'the rebel leader','ABUZAYD':'the Arab writer','WEI':'Wei Zhuang','CONCUBINE':'the leading woman','YOUX':'you','YOUXK':'you (Heavenly King)','FATHERX':'your father','GOD':'the old man','ELDER':'the Elder Brother','CONF':'Confucius','COUSIN':'your cousin','ROBERTS':'the missionary','FENG':'Feng Yunshan','YANG':'Yang Xiuqing','WEIC':'the northern king','SHI':'the best general','SON':'your son','YOUZ':'you','YOUZG':'you (general)','FATHERZ':'your father','ZGQ':'your little brother'}
D='flat even daylight, ';A='flat even ambient light, '
S={
'void':('a plain dark parchment-textured backdrop with almost nothing in it',A+'soft single-source tint'),
'examhall':('a large bare exam hall with rows of small wooden desks',D+'pale grey tint'),
'gallery':('a quiet picture gallery with empty frames',A+'dusty cream tint'),
'cell':('a tiny brick exam cell in Qing China, barely wider than a person, with a plank for a desk, an ink stone and a brush',A+'dim lamp tint'),
'wall':('a long plain plaster wall with a sheet of names pasted on it',D+'cold morning tint'),
'michigan':('a wood-panelled hall at the University of Michigan in 1859 with tall windows and long desks',D+'warm wood tint'),
'street_us':('an American city street in the 1880s with brick buildings, gas lamps, telegraph poles and horse carts',D+'dusty brown tint'),
'commune':('the dining hall of a large 1860s American religious commune with long tables',D+'warm cream tint'),
'boarding':('a shabby 1880s boarding house room with a narrow iron bed, peeling wallpaper and a washstand',A+'dim yellow tint'),
'whitehouse':('the White House and its waiting rooms in 1881 with carpets, benches and tall doors',D+'pale cream tint'),
'office':("a grand 1881 government office with a carved desk, maps and leather chairs",A+'warm brass tint'),
'gunshop':('an 1880s Washington gun shop with glass counters and wooden racks',A+'warm brown tint'),
'river_us':('a muddy bank of the Potomac river with reeds and saplings',D+'grey-green tint'),
'church_us':('a plain 1880s Washington church with wooden pews and tall windows',D+'pale tint'),
'station_us':("a Washington railway station waiting room in 1881 with wooden benches, a big clock and arched windows",D+'warm summer tint'),
'sickroom':('a White House bedroom turned sickroom in 1881 with a large bed, basins, bottles and heavy curtains',A+'stuffy yellow tint'),
'workshop':("an 1880s inventor's workshop full of coils, batteries and wires",A+'warm lamp tint'),
'cell_us':('an 1880s American jail cell with iron bars and a small window',A+'cold grey tint'),
'court_us':('a packed 1881 Washington courtroom with a high bench, a jury box and a gallery',D+'warm wood tint'),
'gallows_us':('the inside of a brick prison with a plain wooden platform and a small silent crowd',D+'cold grey tint'),
'congress':('the chamber of the United States Congress in 1883',D+'cream tint'),
'road':('a stony mountain track between Bosnia and Serbia in 1912',D+'dusty beige tint'),
'belgrade':('the streets of Belgrade in 1912 with low houses, cobbles, tram rails and church towers',D+'dusty warm tint'),
'bosnia':('Bosnia in 1912 with steep hills, minarets, church towers and Austro-Hungarian public buildings',D+'slate blue tint'),
'school':('a formal 1912 secondary school in Belgrade with high ceilings, a noticeboard and rows of desks',D+'pale tint'),
'recruit':('a 1912 volunteer recruiting office with crates, rifles on racks and a map on the wall',D+'olive tint'),
'attic':('a bare freezing attic room with a cot, a small window and frost on the glass',A+'cold blue tint'),
'cafe':('a smoky 1910s Belgrade cafe with small tables, newspapers on sticks and coffee cups',A+'amber tint'),
'park':('a quiet wooded park near Belgrade in spring 1914',D+'soft green tint'),
'cellar':('a windowless back room with a candle on a table and a dark flag on the wall',A+'dim candle tint'),
'border':('a marshy river border at night with reeds and a distant farmhouse',A+'dark blue tint'),
'sarajevo':('Sarajevo in June 1914: a riverside road and old stone bridge, shuttered shops, minarets and a crowd in summer hats',D+'bright summer tint'),
'townhall':('the ornate Moorish-style town hall of Sarajevo with striped arches and red carpets',D+'warm tint'),
'beach':('a 1914 seaside resort with striped bathing tents and parasols',D+'bright holiday tint'),
'cabinet':('a 1914 council room with a huge map of Europe, heavy desks and gilded chairs',A+'cold brass tint'),
'court_bih':('a cramped military courtroom in Sarajevo in October 1914 with benches, guards and tall windows',D+'cold grey tint'),
'corridor':('a bare stone prison corridor with one barred window',A+'cold grey tint'),
'fortress':('the brick fortress prison of Theresienstadt, with thick walls, arches and barred windows',A+'cold brick tint'),
'graveyard':('a flat Bohemian cemetery with bare trees',A+'dark blue lantern tint'),
'paris':('Paris in the early 1950s with zinc rooftops, bookstalls by the Seine and wet pavements',D+'grey-blue tint'),
'cambodia':('a Cambodian riverside village around 1950 with stilt houses, palms and wooden boats',D+'warm green tint'),
'flat':('a small 1950s Paris student flat with shutters, a crowded table, books and ashtrays',A+'smoky amber tint'),
'ship':('the deck of a passenger ship leaving Marseille in winter',D+'cold grey tint'),
'classroom':('a private school classroom in 1950s Phnom Penh with wooden desks, shutters, a globe and a blackboard',D+'warm ochre tint'),
'alley_kh':('a narrow back street in Phnom Penh at dusk',A+'dusky blue tint'),
'jungle':('a hidden camp of thatched huts under dense Cambodian jungle',A+'deep green tint'),
'border_kh':('the flat green countryside of eastern Cambodia with rice fields and palms',D+'hazy grey-green tint'),
'phnompenh':('Phnom Penh in 1975 with wide French-era boulevards, balconies and palm trees',D+'hot ochre tint'),
'exodus':('a crowded road out of Phnom Penh in the April heat with dust, carts and bicycles',D+'harsh hot tint'),
'empty_pp':('a completely deserted Phnom Penh boulevard with shuttered shops and dry leaves',D+'bleached tint'),
'fields':('huge Cambodian rice fields with earth dykes under a wide sky',D+'dull green-grey tint'),
'hut':('a small dark thatched hut in the Cambodian countryside',A+'dim lamp tint'),
'oscars':('a 1985 Hollywood awards stage with curtains',A+'soft gold tint'),
's21':('a three-storey concrete school in Phnom Penh turned into a prison, with tiled classrooms and a bare courtyard',D+'cold bleached tint'),
'museum':('the same school today as a quiet memorial museum, with tiled classrooms, open shutters and palm trees outside',D+'soft morning tint'),
'canteen':('an open-sided village communal canteen with long tables and a thatched roof',D+'dull ochre tint'),
'un':('the General Assembly hall of the United Nations around 1980',A+'cool green-grey tint'),
'changan_night':("a street beside a high palace wall in Tang dynasty Chang'an before dawn",A+'dark blue lantern tint'),
'changan':("Tang dynasty Chang'an with walled wards, very wide avenues, pagodas and tiled roofs",D+'golden dawn tint'),
'examcorridor':('a long open palace corridor in Tang China with straw mats, low tables and candles',A+'cold candle tint'),
'saltroad':('a rough back road in eastern Tang China with pine trees, carts and a walled farmhouse',A+'moonlit blue tint'),
'wall_tang':("a high plaster wall in Tang Chang'an with a long sheet of names pasted on it",D+'cold gold dawn tint'),
'court_tang':('a Tang government hall with red pillars, painted screens and low desks',D+'vermilion tint'),
'lake':("a lakeside garden in Chang'an with peonies, willows and pavilions",D+'soft spring tint'),
'gate_tang':("a great tiled city gate of Tang Chang'an in late autumn",D+'cold gold tint'),
'polo':('a palace polo ground with banners, a small throne and painted walls',D+'bright spring tint'),
'famine':('parched farmland in eastern China in the 870s with cracked earth and bare trees',D+'harsh dry tint'),
'rebels':('a rebel camp in Tang China with rough tents, horses and banners',D+'dusty gold tint'),
'march':('a vast landscape of southern China with misty mountains and the Yangtze river',D+'misty jade tint'),
'town':('a narrow street in a southern Tang town at night',A+'dark torchlit tint'),
'guangzhou':('the port of Guangzhou in 879 with foreign dhows, warehouses, a mosque tower and market stalls',D+'bright sea tint'),
'siege':('a commander\'s tent outside the walls of Guangzhou in 879',A+'warm lamp tint'),
'baghdad':('a ninth-century Persian Gulf port and its houses with arches, lamps and date palms',A+'warm amber tint'),
'guangzhou_after':('the port of Guangzhou in 879, abandoned and silent, with drifting smoke',D+'grey tint'),
'mulberry':('terraced mulberry groves outside Guangzhou',D+'grey-green tint'),
'fever':('a humid southern army camp with sagging tents and rain',D+'steamy green tint'),
'pass':('a fortified mountain pass in winter with steep cliffs and a gate tower',D+'cold snow tint'),
'palace_tang':("the imperial palace in Chang'an with red pillars, a high throne and long empty halls",A+'dim gold tint'),
'entry':("the main avenue of Chang'an in winter sunshine, lined with townspeople",D+'bright gold tint'),
'sack':("the streets of Chang'an at night during the sack of 881, with smoke and distant fire",A+'smoky orange tint'),
'hideout':("a cramped loft above a Chang'an shop with bundles and a small window",A+'dim firelit tint'),
'poem':('an ink-wash landscape painted on an old scroll',A+'faded ink tint'),
'study_wei':("a Tang scholar's modest study with scroll shelves and a stove",A+'warm lamp tint'),
'cave':('a sealed desert cave temple at Dunhuang stacked with old scrolls',A+'dusty lamp tint'),
'siege_ca':("the walls of Chang'an surrounded by army camps",D+'grey tint'),
'valley':('a narrow wooded valley in Shandong at dusk',A+'dusky blue-gold tint'),
'chengdu':("the exiled emperor's audience hall in Chengdu",A+'cold vermilion tint'),
'collapse':('a cracked map of China on an old palace floor',A+'dim grey tint'),
'river_ca':("the misty Wei river beside the ruins of Chang'an",D+'pale mist tint'),
'wall_qing':('the wall outside the Guangzhou examination hall in the Qing dynasty, with a long list pasted on it and a jostling crowd',D+'grey morning tint'),
'harbour_qing':('the harbour of Guangzhou around 1840 with junks and European sailing ships',D+'river grey tint'),
'village':('a poor Hakka village near Guangzhou in the 1830s and 1840s with mud-brick houses, rice fields and a one-room school',D+'warm mud tint'),
'examgate':('the great gate of the Guangzhou examination hall before dawn',A+'dark lantern tint'),
'street_gz':('a busy Guangzhou street in 1836 with shop signs and sedan chairs',D+'warm grey tint'),
'road_qing':('a raised path between flooded rice fields',D+'pale grey tint'),
'bedroom':('a plain mud-walled bedroom with a wooden bed and a paper screen',A+'dim candle tint'),
'heaven':('a dream heaven of golden clouds, jade halls and enormous pillars',A+'glowing pale gold tint'),
'mission':("a small American mission house in 1840s Guangzhou with a desk, benches and shelves of tracts",D+'plain cream tint'),
'mountain':('the steep misty mountains of Guangxi around 1850 with terraced slopes and charcoal kilns',D+'misty green tint'),
'kingdom':('a hillside village in Guangxi in 1851 filled with yellow and red banners',D+'gold tint'),
'battle_qing':('a muddy southern Chinese battlefield in the 1850s with banners and low hills',D+'grey tint'),
'yangtze':('the wide Yangtze river in 1853',D+'river grey tint'),
'nanjing':('Nanjing in 1853 with immense brick city walls and gates',D+'grey-gold tint'),
'heavenrules':('a street in Taiping-ruled Nanjing with yellow banners and wooden fences',D+'yellow tint'),
'palace_tp':("the Heavenly King's enormous yellow palace in Nanjing with high walls and painted dragons",A+'yellow-gold tint'),
'examhall_tp':('an examination hall in Taiping Nanjing with yellow banners and rows of desks',D+'yellow tint'),
'court_tp':('the Taiping throne room with gold pillars and polished floor tiles',A+'deep gold tint'),
'purge':('Taiping Nanjing before dawn in 1856, with palace gates and torches',A+'dark blue torch tint'),
'ruin':('the lower Yangtze countryside after years of war, with empty villages and overgrown fields',D+'ashen grey tint'),
'siege_nj':('besieged Nanjing in 1864 with a long trench, walls and hungry streets',D+'dull grey tint'),
'garden':('an overgrown palace garden in Nanjing in 1864',A+'grey-green tint'),
'hills':('lonely wooded hills in Jiangxi in autumn 1864',D+'cold brown tint'),
'cannonhill':('a hill outside Nanjing with an old cannon',D+'pale dawn tint'),
'wall_hn':('the wall outside an examination hall in Hunan in 1832, with a list pasted on it',D+'soft grey tint'),
'study_hn':("a plain farmhouse study in Hunan with a table, an oil lamp and stacks of books",A+'warm lamplight tint'),
'fork':('a fork in a country road in Hunan at dusk',A+'dusky amber tint'),
'beijing':('the examination hall and its results wall in 1830s Beijing',D+'cold blue-grey tint'),
'bookshop':('a snowy street in Nanjing with a lamplit bookshop',A+'snowy amber tint'),
'camp':('a Qing army command tent in the 1850s with maps and banners',A+'warm lamp tint'),
'river_hn':('a wide river in Hunan with war junks after a battle',D+'cold grey tint'),
'nanjing_fire':('Nanjing burning in July 1864, seen from a distance',A+'smoky orange tint'),
'wall_all':('an endless exam wall in China with a list pasted along it',D+'soft morning tint'),
'tavern_cn':('a cosy old Chinese tavern with wine jars and wooden tables',A+'warm amber tint'),
'homes':('a village lane and simple homes at dusk with lamplit windows and cooking smoke',A+'warm dusk tint'),
'bedroom_now':('a small modern bedroom at night with a desk lamp and textbooks',A+'dark blue tint with a golden glow'),
}
CAM={'W':'Wide establishing shot, eye level','M':'Medium shot, eye level','C':'Close-up, eye level','ECU':'Extreme close-up','HA':'High-angle shot looking down','TD':'Top-down overhead shot','LA':'Low-angle shot looking up','POV':'First-person point-of-view shot','OTS':'Over-the-shoulder shot'}
SHAKE={36,52,119,133,137,151,305,435,461,517}
def cap(s): return s[0].upper()+s[1:]
rows=[]
for line in open('shots.txt'):
    if not line.strip(): continue
    n,sc,cam,mood,act,vo=line.rstrip('\n').split('|',5); n=int(n)
    sub=lambda d:re.sub(r'\{(\w+)\}',lambda m:d[m.group(1)],act)
    env,light=S[sc]
    st=BASE.format(pal=chap(n)[2],tone=T2 if n in GRAVE else T1)
    rows.append(dict(n=n,chapter=chap(n)[1],seg=beats[n-1],prompt=f"{CAM[cam]} of {sub(C)}. Setting: {env}. Lighting: {light}. Mood: {mood}. Style: {st}.",
        cam=CAM[cam],light=light,mood=mood,action=cap(sub(SH)),vo=vo.strip()))
assert [r['n'] for r in rows]==list(range(1,len(beats)+1)),"shots.txt and beats.json do not match"
assert not [r['n'] for r in rows if re.search(r'[{}]',r['prompt'])]
json.dump(rows,open('prompts.json','w'),indent=1,ensure_ascii=False)
starts={c[0] for c in CH}
json.dump({str(n):('fade' if n in starts else 'shake' if n in SHAKE else ["push","push","pan","push","pull"][n%5]) for n in range(1,len(rows)+1)},open('motion.json','w'))
with open('image_prompts.md','w') as f:
    f.write(f"# {TITLE} — Image + Voiceover Prompts\n\n{len(rows)} beats · about 7 s each · Visual Style Profile locked · one colour palette per life\n\n"
    "**Voiceover:** every beat has a direction in [emotion] tag form plus pace and emphasis notes. Keep the base voice calm, deadpan and close-mic, and let the tags shift it.\n\n"
    "**Headwear rule:** headwear fits the character's class and the scene. The top hat never appears; crowns, plumes and turbans belong only to the characters described with them.\n\n"
    "**Tone rule:** beats about mass killing, famine and executions switch to a sombre style line with no comedy. Violence is implied, never shown.\n\n"
    "**Character lock**\n\n| Story role | Sheet |\n|---|---|\n| You (intro and closing) | Mascot, bareheaded |\n| You, in each of the six lives | A fixed description per life. The raised left eyebrow links most of them |\n| Everyone else | Not on a sheet (fixed descriptions) |\n\n")
    last=None
    for r in rows:
        if r['chapter']!=last: f.write(f"# {r['chapter']}\n\n"); last=r['chapter']
        f.write(f"## Beat {r['n']}\n**[Script Segment]** \"{r['seg']}\"\n\n**Image Prompt:** {r['prompt']}\n\n- **Camera Angle:** {r['cam']}\n- **Lighting:** {r['light']}\n- **Mood:** {r['mood']}\n- **Action:** {r['action']}\n- **Voiceover direction:** {r['vo']}\n\n")
t=0;b=[f"{TITLE.upper()} - {len(rows)} BEATS\n"];v=[f"{TITLE.upper()} - VOICEOVER SCRIPT WITH DIRECTIONS","Base voice: calm, deadpan, close-mic. [Tags] work in ElevenLabs v3; otherwise read as acting notes.\n"]
for r in rows:
    if r['n'] in starts: b.append(f"\n== {r['chapter']} ==");v.append(f"== {r['chapter']} ==\n")
    ts=f"[{int(t//60):02d}:{t%60:04.1f}]"
    b.append(f"{r['n']:03d}  {ts}  {r['seg']}");v.append(f"{r['n']:03d} {ts}  {r['vo']}\n     {r['seg']}\n")
    t+=max(1.2,len(r['seg'].split())/2.4)
open('beats.txt','w').write('\n'.join(b)+'\n');open('voiceover_script.txt','w').write('\n'.join(v)+'\n')
unused=set(S)-{l.split('|')[1] for l in open('shots.txt')}
print(len(rows),'beats',round(t/60,1),'min; unused scenes:',unused)
