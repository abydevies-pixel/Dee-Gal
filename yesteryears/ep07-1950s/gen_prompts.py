#!/usr/bin/env python3
"""Episode 7 (1950s): build image prompts + voiceover directions for every beat.
Inputs: beats.json, paragraphs.json (from tools/segment.py), paragraph_tags.txt.
Each beat's image illustrates its own narration line, inside its paragraph's locked scene and cast."""
import json, re
beats = json.load(open('beats.json'))
paras = json.load(open('paragraphs.json'))
chapters = json.load(open('chapters.json'))

STYLE = ("2D digital cartoon illustration in the big-head stick-figure style: oversized semi-realistic caricature heads with fine wrinkle "
         "and feature linework and flat skin tones, attached to minimal thick solid-black stick-figure bodies with no hands and no clothing volume; "
         "highly detailed, period-accurate hand-drawn 1950s American background with clean black ink outlines and flat colors; cheerful 1950s "
         "palette of turquoise, cherry red, butter yellow, mint green, cream, chrome silver and sky blue; warm nostalgic tone with deadpan humour; "
         "no gore, no nudity; static 16:9 frame; bottom-right corner kept clear")

NARR_BASE = ("an oversized semi-realistic caricature head, short neat brown hair combed with a side part, four freckles on each cheek, "
             "a clean-shaven jaw, half-lidded deadpan eyes, a raised left eyebrow and a friendly half-smile, __HAT__on a solid black stick body with no hands")
C = {
 'NARR': "the narrator, a 1950s factory worker in his late twenties (mascot: " + NARR_BASE + ")",
 'NARR21': "the narrator at 21, just home from the war (mascot, younger: " + NARR_BASE.replace("a friendly half-smile", "a shy half-smile") + ", in a slightly too-big army collar)",
 'NARR34': "the narrator at 34 (mascot, older: " + NARR_BASE.replace("short neat brown hair", "short neat brown hair greying at the temples").replace("a clean-shaven jaw", "faint smile lines") + ")",
 'WIFE': "his wife (adult woman variant, 1950s style: a slimmer oval oversized head, soft dark brown curls tied with an oxblood ribbon, lashes, red lipstick and a warm knowing smile, on a solid black stick body with no hands)",
 'TOMMY': "Tommy, the eldest son (boy variant: a rounder oversized head about half his total height, a messy brown fringe, freckles, a gap tooth and a big grin, __CAP__on a short solid black stick body with no hands)",
 'SUSIE': "Susie, the daughter (girl variant: a rounder oversized head, auburn braids tied with oxblood bows, freckles, lashes and bright eyes, on a short solid black stick body with no hands)",
 'DANNY': "Danny, the youngest son (boy variant, smaller: a round oversized head, a tuft of blond hair, chubby cheeks and wide curious eyes, on a very short solid black stick body with no hands)",
 'KIDS': "a group of neighbourhood kids with oversized round heads, freckles, crew cuts, ponytails and gap-toothed grins, on short solid black stick bodies",
 'TEENS': "1950s teenagers with oversized heads, a boy with a slicked-back quiff and a girl with a high ponytail, on solid black stick bodies",
 'FRANK': "Frank, a burly factory worker about fifty with a grey crew cut, a big square laughing face and bushy eyebrows, on a thick solid black stick body with no hands",
 'WALT': "Walt, the narrator's brother-in-law, a lanky cheerful shopkeeper with slicked-back dark hair, horn-rimmed glasses and a wide grin, on a tall solid black stick body with no hands",
 'BOSS': "the factory boss, a friendly round-faced man in his fifties with thinning grey hair and rimless glasses, on a solid black stick body with no hands",
 'UNCLE': "the narrator's uncle, a weathered man with a grey moustache and a kind, squinting face, on a solid black stick body with no hands",
 'MOTHER': "the narrator's mother (old woman variant without the cap: an oversized wrinkled head, grey hair in a bun, round spectacles and a tearful proud smile, on a stooped solid black stick body with no hands)",
 'INLAWS': "the wife's parents: a stern balding father with a thick moustache and a fussy mother with permed grey hair, on solid black stick bodies with no hands",
 'SISTER': "the narrator's sister, a young woman with a neat 1950s bob and cat-eye glasses, on a solid black stick body with no hands",
 'NEPHEW': "the narrator's teenage nephew with a crew cut and big ears, on a solid black stick body with no hands",
 'TEENGIRL': "a teenage soda-fountain girl with a ponytail and a paper hat, on a solid black stick body with no hands",
 'ATTENDANT': "a smiling gas station attendant with a neat moustache and a small peaked cap, on a solid black stick body with no hands",
 'SALESMAN': "a beaming real-estate salesman with a pencil moustache and a straw boater hat, on a solid black stick body with no hands",
 'BANKER': "a kindly bank manager with white hair and half-moon glasses, on a solid black stick body with no hands",
 'BILLY': "cousin Billy, a skinny 19-year-old with a fresh army crew cut and a brave, nervous face, on a solid black stick body with no hands",
 'MILLER': "Mr. Miller, the next-door neighbour (old man variant: a bald lined crown, white side tufts, white mutton-chop whiskers, round spectacles, on a stooped solid black stick body with no hands)",
 'KOWALSKI': "old Mrs. Kowalski (old woman variant: an oversized wrinkled head, a white linen cap with an oxblood band, grey hair in a bun, round spectacles, on a stooped solid black stick body with no hands)",
 'NEIGHBOURS': "friendly 1950s neighbours with oversized heads, men with crew cuts and women with curled hair, on solid black stick bodies with no hands",
 'WORKERS': "construction workers with oversized heads and hard hats, on solid black stick bodies with no hands",
 'MILKMAN': "a cheerful milkman with a white peaked cap and a carrier of glass milk bottles, on a solid black stick body with no hands",
 'DOCTOR': "a kindly family doctor with grey hair, round glasses and a little black bag, on a solid black stick body with no hands",
 'POLITICIANS': "1950s politicians with oversized heads, slick side-parted hair and big smiles, on solid black stick bodies with no hands",
 'IKE': "President Dwight D. Eisenhower, a bald, round-faced man with a broad warm grin, on a solid black stick body with no hands",
 'SALK': "Dr. Jonas Salk, a thoughtful scientist with dark receding hair and round glasses, on a solid black stick body with no hands",
 'KROC': "Ray Kroc, a dapper salesman with slicked-back grey hair and a confident grin, on a solid black stick body with no hands",
 'DISNEY': "Walt Disney, a smiling man with a neat pencil moustache and slicked dark hair, on a solid black stick body with no hands",
 'WILSON': "Kemmons Wilson, a determined businessman with wavy dark hair and a friendly square face, on a solid black stick body with no hands",
 'MARSHALL': "George Marshall, a dignified grey-haired statesman with a calm, serious face, on a solid black stick body with no hands",
 'NONE': "",
}
S = {
 'factory_gate': ("a 1950s car-parts factory gate in small-town Ohio with brick buildings, a tall chimney and workers streaming out", "flat even daylight, warm late-afternoon tint", True),
 'pay_window': ("a factory pay window with a clerk's booth and a line of workers holding brown pay envelopes", "flat even ambient light, warm tint", False),
 'factory_line': ("a busy 1950s car-parts assembly line with conveyor belts, machines and crates", "flat even ambient light, warm industrial tint", False),
 'factory_break': ("a corner of the factory at lunch, with upturned crates, lunch pails and a thermos", "flat even ambient light, warm tint", False),
 'factory_office': ("a small 1950s factory hiring office with a wooden desk, a calendar and a window onto the factory floor", "flat even ambient light, warm tint", False),
 'union_hall': ("a union hall with folding chairs, a banner and men in shirtsleeves raising their arms", "flat even ambient light, warm tint", False),
 'town_street': ("a small-town Ohio main street in 1950 with brick shops, striped awnings, parked rounded cars and a movie marquee", "flat even daylight, sunny tint", True),
 'town_street_winter': ("the same small-town street on a snowy Christmas morning with wreaths on the doors", "flat even daylight, crisp winter tint", True),
 'corner_store': ("a 1950s corner store with a soda cooler, candy jars, newspapers and a cash register", "flat even ambient light, warm tint", False),
 'gas_station': ("a 1950s gas station with round-topped pumps, a red canopy and a rounded car", "flat even daylight, sunny tint", True),
 'grocery': ("a 1950s grocery store with tidy shelves of cans, cereal boxes and a checkout counter", "flat even ambient light, bright tint", False),
 'movies': ("a 1950s movie theatre with a glowing marquee, red velvet seats and a popcorn stand", "flat even ambient light, warm golden tint", False),
 'kitchen': ("a bright 1950s suburban kitchen with a rounded refrigerator, checkered floor, pastel cabinets and a table", "flat even ambient light, cheerful tint", False),
 'kitchen_inlaws': ("an older-style kitchen in the in-laws' house with floral wallpaper and a wooden table", "flat even ambient light, warm tint", False),
 'kitchen_empty': ("an empty new 1950s kitchen at night with bare walls, the window open and moonlight on the floor", "flat even ambient light, soft blue night tint", False),
 'dining': ("a 1950s dining room with a family table, a roast dinner and a patterned tablecloth", "flat even ambient light, warm lamp tint", False),
 'living': ("a 1950s living room with a wooden television cabinet, a patterned sofa, a lamp and a rug", "flat even ambient light, warm tint", False),
 'christmas': ("a cozy 1950s living room on Christmas morning with a tinsel tree, wrapped presents and a red bicycle", "flat even ambient light, warm festive tint", False),
 'bedroom_night': ("a simple 1950s bedroom at night with a quilt and moonlight through the curtains", "flat even ambient light, soft blue night tint", False),
 'bedroom_kids': ("a kids' bedroom in the attic with bunk beds, a baseball pennant and a window onto the street", "flat even ambient light, soft night tint", False),
 'home_ext': ("a small 1950s suburban house with a green lawn, a young tree, a white fence and a rounded car in the driveway", "flat even daylight, sunny tint", True),
 'suburb_street': ("a leafy 1950s suburban street of small matching houses with lawns, bicycles and kids playing", "flat even daylight, sunny tint", True),
 'porch': ("the front porch of a small 1950s house in the evening, with two chairs and fireflies over the lawn", "flat even ambient light, warm dusk tint", True),
 'porch_sunset': ("the front porch of a small 1950s house at sunset in summer 1959, orange and pink sky, streetlights about to come on", "flat even ambient light, warm orange-pink sunset tint", True),
 'bank': ("a small-town 1950s bank with a marble counter, a teller's window and a friendly manager's desk", "flat even ambient light, warm tint", False),
 'car_lot': ("a 1950s car dealership with shiny two-tone cars, bunting and a price sign", "flat even daylight, sunny tint", True),
 'modern2026': ("a split scene: on one side the narrator in his 1950s setting speaking straight to camera, on the other a busy present-day 2026 city with phones, price tags and traffic", "flat even ambient light, warm 1950s tint on one side and cool modern grey tint on the other", False),
 'train_1946': ("a small-town Ohio train platform in 1946 with a steam train, families waiting and soldiers stepping down", "flat even daylight, soft nostalgic tint", True),
 'college': ("a 1940s college campus with brick buildings and veterans carrying books", "flat even daylight, warm tint", True),
 'office_downtown': ("a 1950s downtown office with rows of desks, typewriters and filing cabinets", "flat even ambient light, bright tint", False),
 'soda_fountain': ("a 1950s soda fountain with a chrome counter, red stools, milkshakes and a jukebox", "flat even ambient light, bright cheerful tint", False),
 'company_picnic': ("a sunny company picnic in a park with a grill, picnic tables, a three-legged race and bunting", "flat even daylight, sunny tint", True),
 'inlaws': ("a small bedroom in the in-laws' house with dolls on a shelf and floral wallpaper", "flat even ambient light, warm tint", False),
 'inlaws_porch': ("the front porch of the in-laws' older house with a swing seat", "flat even ambient light, warm evening tint", True),
 'newspaper': ("a close view of a 1949 newspaper advertisement for brand new homes with no money down for veterans", "flat even ambient light, warm paper tint", False),
 'car_road': ("a country road in 1950s Ohio with a rounded car driving past fields", "flat even daylight, sunny tint", True),
 'construction': ("a former potato farm turned into a 1950s suburb under construction, with rows of house frames, trucks and lumber", "flat even daylight, dusty sunny tint", True),
 'model_home': ("a small model home in 1949 with a big living-room window, a new refrigerator and bare walls", "flat even ambient light, bright tint", False),
 'truck': ("a borrowed pickup truck loaded with a bed, a table, four chairs and boxes outside a new house", "flat even daylight, sunny tint", True),
 'townhall': ("a small-town hall dance in 1946 with a swing band, paper lanterns and couples dancing", "flat even ambient light, warm golden tint", False),
 'church': ("a white small-town church with stained glass, wooden pews and flowers", "flat even ambient light, soft warm tint", False),
 'niagara': ("Niagara Falls with mist, a railing and couples in raincoats", "flat even daylight, fresh blue tint", True),
 'world_map': ("a large 1950s-style world map with arrows, little factory and ship icons", "flat even ambient light, warm paper tint", False),
 'train_station': ("a train station in 1950 with a steam train and families seeing young soldiers off", "flat even overcast daylight, grey tint", True),
 'classroom': ("a crowded 1950s classroom with wooden desks, a chalkboard and a flag", "flat even ambient light, warm tint", False),
 'tv_news': ("a black-and-white 1950s television screen framed by a wooden TV cabinet", "flat even ambient light, grey screen glow", False),
 'rally': ("a 1952 campaign rally with balloons, banners and I LIKE IKE signs", "flat even daylight, festive tint", True),
 'highway': ("a brand new 1950s interstate highway stretching to the horizon with a few rounded cars", "flat even daylight, sunny tint", True),
 'polling': ("a school gym used as a polling place with voting booths, curtains and a line of neighbours", "flat even ambient light, warm tint", False),
 'backyard_bbq': ("a suburban backyard barbecue with a grill, lawn chairs and a picnic table", "flat even daylight, sunny tint", True),
 'backyard_night': ("a suburban backyard at night with a family looking up at a starry sky", "flat even ambient light, deep blue night tint", True),
 'vacant_lot': ("an empty lot and woods at the end of a suburban street with a dirt baseball diamond, a fort and a creek", "flat even daylight, sunny tint", True),
 'matinee': ("a noisy Saturday matinee in a small movie theatre with kids cheering at a cowboy film", "flat even ambient light, warm projector tint", False),
 'playground': ("a 1950s school playground with swings, a slide and kids playing", "flat even daylight, sunny tint", True),
 'backyard': ("a suburban back yard with a swing set, a washing line and a lawn", "flat even daylight, sunny tint", True),
 'hospital': ("a 1950s hospital ward with iron lung machines and worried nurses, calm and non-graphic", "flat even ambient light, cold pale tint", False),
 'pool_closed': ("a public swimming pool with a CLOSED sign on the gate and empty water", "flat even overcast daylight, grey tint", True),
 'school_gym': ("a school gym with a line of kids waiting for a vaccine shot and a nurse at a table", "flat even ambient light, warm tint", False),
 'pool': ("a sunny public swimming pool full of splashing kids", "flat even daylight, bright blue tint", True),
 'main_street': ("a 1950s Main Street with family shops: a bakery, a barber pole, a soda fountain and a hardware store", "flat even daylight, sunny tint", True),
 'hardware': ("Walt's Hardware, a cozy 1950s hardware store with shelves of tools, a candy jar by the till and men chatting at the counter", "flat even ambient light, warm wood tint", False),
 'motel': ("an early 1950s roadside Holiday Inn with a big green sign and a swimming pool", "flat even daylight, sunny tint", True),
 'burger_stand': ("a 1950s hamburger stand with golden arches, a walk-up window and a line of customers", "flat even daylight, sunny tint", True),
 'disneyland': ("opening day of a 1955 California theme park with a fairy-tale castle, crowds and balloons", "flat even daylight, bright magical tint", True),
 'shopping_centre': ("a new 1950s shopping centre with big stores and a huge car park full of rounded cars", "flat even daylight, sunny tint", True),
 'driveway': ("a suburban driveway with a brand new two-tone cream and turquoise car with tail fins and chrome", "flat even daylight, sunny tint", True),
 'drivein': ("a 1950s drive-in movie theatre at night with a giant screen, rows of cars and window speakers", "flat even ambient light, deep blue night tint with screen glow", True),
 'beach': ("a 1950s beach with teenagers, beach towels and a transistor radio", "flat even daylight, bright sunny tint", True),
 'diner_jukebox': ("a 1950s diner with a glowing jukebox, a checkered floor and teenagers dancing", "flat even ambient light, neon-warm tint", False),
 'airport': ("a 1958 airport with a shiny Boeing 707 jet and passengers climbing the stairs", "flat even daylight, bright tint", True),
 'bowling': ("a 1950s bowling alley with polished lanes and men in matching team shirts", "flat even ambient light, warm tint", False),
 'pta': ("a school hall PTA meeting with folding chairs, mothers taking notes and a bake-sale table", "flat even ambient light, warm tint", False),
 'elks': ("an Elks lodge dining room with long tables and men in shirtsleeves", "flat even ambient light, warm wood tint", False),
 'block_party': ("a Fourth of July block party on a suburban street with tables, flags, a grill and kids in sprinklers", "flat even daylight, sunny festive tint", True),
 'block_party_night': ("the same street at night with families on blankets watching fireworks", "flat even ambient light, deep blue night tint with firework colours", True),
 'ruins_europe': ("a bombed European city in 1945 with rubble, broken bridges and skeletal buildings", "flat even overcast daylight, grey tint", True),
 'ruins_asia': ("a devastated Japanese city in 1945 with burned buildings and rubble", "flat even overcast daylight, grey tint", True),
 'docks': ("a busy 1950s American dock with cargo ships loading crates for Europe", "flat even daylight, sunny tint", True),
 'japan_factory': ("a small late-1950s Japanese factory making transistor radios and small cars", "flat even ambient light, bright tint", False),
 'segregation': ("a 1950s suburban street with a sign at its entrance showing restrictions, and a Black family turned away by a salesman, calm and non-graphic", "flat even daylight, muted tint", True),
}
VO = {
 'W': "[warm, nostalgic] Easy storyteller pace, a gentle smile in the voice.",
 'P': "[proud] Steady, chest a little out; land the numbers clearly.",
 'F': "[fond, amused] A light chuckle in the voice.",
 'N': "[wistful, speaking straight to the listener] Slow down and lean into the mic. \"I hear that now, in 2026\" is personal: a grandfather talking to you.",
 'S': "[plain, informative] Simple and steady, like explaining it to a grandchild.",
 'T': "[tender] Soft and slower; let the pauses breathe.",
 'X': "[excited] Brighter and a little quicker.",
 'G': "[grave] Low and slow; no smile.",
 'A': "[anxious] Tighter and quieter.",
 'J': "[joyful] Open and warm, with a real laugh close to the surface.",
 'R': "[reflective] Slow and thoughtful, with a pause between sentences.",
 'Q': "[inviting] Ask it warmly, then leave a beat of silence.",
 'C': "[list rhythm] Crisp, even beats on each item; a small smile on the prices.",
}
CAM = {'W': 'Wide establishing shot, eye level', 'M': 'Medium shot, eye level', 'C': 'Close-up, eye level'}
tags = {}
for line in open('paragraph_tags.txt'):
    if line.strip():
        n, sc, ch, mood, vo = line.rstrip('\n').split('|')
        tags[int(n)] = dict(scene=sc, chars=[c for c in ch.split(',') if c], mood=mood, vo=vo)
assert len(tags) == len(paras), (len(tags), len(paras))
BAD_MOODS = ('grave', 'tearful', 'fearful', 'anxious', 'sober')
def cast(keys, outdoor, bad):
    out = []
    for k in keys:
        d = C[k]
        if not d: continue
        hat = "wearing a grey felt fedora, " if (outdoor and not bad) else "bareheaded, "
        d = d.replace('__HAT__', hat).replace('__CAP__', "under a flat grey tweed cap, " if (outdoor and not bad) else "")
        out.append(d)
    return out
def narrative(t):
    t = re.sub(r"\bI'm\b", "the narrator is", t); t = re.sub(r"\bI've\b", "the narrator has", t)
    t = re.sub(r"\bI'll\b", "the narrator will", t); t = re.sub(r"\bI'd\b", "the narrator had", t)
    t = re.sub(r"\bI\b", "the narrator", t); t = re.sub(r"\bmy\b", "his", t); t = re.sub(r"\bMy\b", "His", t)
    t = re.sub(r"\bme\b", "him", t); t = re.sub(r"\bmyself\b", "himself", t)
    t = re.sub(r"\bwe\b", "the narrator and his wife", t); t = re.sub(r"\bWe\b", "The narrator and his wife", t)
    t = re.sub(r"\bour\b", "their", t); t = re.sub(r"\bOur\b", "Their", t)
    t = re.sub(r"(^|[.!?]\s+)the narrator", lambda m: m.group(1) + "The narrator", t)
    return t
chap_first = {c['first_beat']: c['title'] for c in chapters}
rows = []
for p in paras:
    tg = tags[p['n']]; env, light, outdoor = S[tg['scene']]
    bad = any(b in tg['mood'] for b in BAD_MOODS)
    people = cast(tg['chars'], outdoor, bad)
    for i, b in enumerate(range(p['first'], p['last'] + 1)):
        text = beats[b - 1]
        cam = 'W' if i == 0 else ('C' if (re.search(r"\d|cents|dollars|\$", text) or i % 3 == 2) else 'M')
        direct = bool(re.search(r"\byou\b|\byour\b", text, re.I)) or tg['vo'] in ('N', 'Q')
        if direct and any(k.startswith('NARR') for k in tg['chars']):
            scene_line = "the narrator looking straight at the camera and speaking warmly to the viewer as he says \"" + text + "\""
            prompt_lead = f"{CAM[cam]} of {scene_line}."
        else:
            scene_line = narrative(text)
            prompt_lead = f"{CAM[cam]} of a scene illustrating the narration line \"{scene_line}\"."
        who = (" Show " + "; ".join(people) + ".") if people else ""
        prompt = (f"{prompt_lead}{who} Setting: {env}. "
                  f"Lighting: {light}. Mood: {tg['mood']}. Style: {STYLE}.")
        vo = VO[tg['vo']]
        w = len(text.split())
        if '2026' in text and tg['vo'] != 'N': vo = VO['N']
        if w <= 4: vo += " Say it slowly and let it land."
        if '?' in text: vo += " Let the question hang."
        if b == p['last']: vo += " Short pause after."
        if (b + 1) in chap_first or b == len(beats): vo += " Longer pause: end of chapter."
        rows.append(dict(n=b, seg=text, prompt=prompt, cam=CAM[cam], light=light, mood=tg['mood'],
                         action=scene_line[0].upper() + scene_line[1:], vo=vo,
                         chapter=p['chapter']))
assert [r['n'] for r in rows] == list(range(1, len(beats) + 1))
json.dump(rows, open('prompts.json', 'w'), indent=1)
with open('image_prompts.md', 'w') as f:
    f.write(f"# Why the 1950s Were the Best Time to Live — Image + Voiceover Prompts\n\n{len(rows)} beats · ~3–5 s each · narrated in the first person by the father\n\n"
            "**Voiceover:** the narrator is the man in the story. Warm, plain-spoken, Midwestern, a little proud, a grandfather telling you how it was. "
            "Whenever he talks about the present he says \"I hear that now, in 2026…\" and speaks straight to the listener. [Tags] work in ElevenLabs v3; otherwise read them as acting notes.\n\n"
            "**Headwear rule:** outdoors in good times the narrator wears a grey felt fedora and the boys a tweed cap. Nobody wears a hat indoors or in a sad or frightening scene.\n\n"
            "**Character lock**\n\n| Story role | Sheet |\n|---|---|\n| The narrator (21 / late 20s / 34) | Mascot |\n| His wife | Adult woman variant |\n| Tommy / Danny | Boy variant |\n| Susie | Girl variant |\n| Mr. Miller | Old man variant |\n| Mrs. Kowalski, the narrator's mother | Old woman variant |\n"
            "| Frank, Walt, the boss and the other townspeople, plus real figures (Eisenhower, Salk, Kroc, Disney, Wilson, Marshall) | Not on a sheet (fixed descriptions) |\n\n")
    cur = None
    for r in rows:
        if r['chapter'] != cur:
            cur = r['chapter']; f.write(f"\n# {cur.title()}\n\n")
        f.write(f"## Beat {r['n']}\n**[Script Segment]** \"{r['seg']}\"\n\n**Image Prompt:** {r['prompt']}\n\n"
                f"- **Camera Angle:** {r['cam']}\n- **Lighting:** {r['light']}\n- **Mood:** {r['mood']}\n- **Action:** {r['action']}\n- **Voiceover direction:** {r['vo']}\n\n")
print(len(rows))
