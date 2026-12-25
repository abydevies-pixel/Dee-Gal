"""Build the character bible, voice script and shot prompts. Change STYLE to change the look everywhere."""
import json,csv,pathlib,re
H=pathlib.Path(__file__).parent
V=json.loads((H/'voice_lines.json').read_text()); L={v['id']:v for v in V}
STYLE=("photorealistic cinematic film still from a contemporary Nigerian family drama, natural skin texture, true-to-life deep brown skin tones, "
 "soft motivated light, gentle film grain, shallow depth of field, warm restrained colour grade, 16:9 frame, no text, no captions, no watermark")
# key: (name, look, wardrobe default, voice)
C={
'AMARA':("Amara Effiong, 30","a 30-year-old Nigerian woman, slim, oval face, high cheekbones, deep brown skin, large watchful almond eyes, a tiny mole under the left eye, long black braids","plain well-cut clothes in cream, olive and charcoal, small gold studs","Low, controlled, precise. Calabar professional woman, soft Nigerian accent. Short breaths when hurt. Warmth leaks out only when she laughs."),
'DAVID':("David Ekanem, 33","a 33-year-old Nigerian man, tall, broad-shouldered, medium brown skin, open friendly face, short neat beard, low fade haircut, laugh lines","rolled-sleeve cotton shirts in blue and white, a plain steel watch","Warm mid-baritone, unhurried, a smile inside the voice. Soft Nigerian accent. Gets quieter, never louder, when upset."),
'MARGARET':("Margaret Ekanem, 60","a 60-year-old Nigerian woman, full figure, round kind face, warm brown skin, short silver-grey natural hair, reading glasses on a beaded chain","elegant printed boubou gowns in indigo and gold","Rich, slow, rounded. A retired principal: clear diction, gentle authority, dry humour. Nigerian accent."),
'ELIZABETH':("Elizabeth Ekanem-Udo, 36","a 36-year-old Nigerian woman, tall, strong jaw, warm brown skin, tired intelligent eyes, hair in a neat low bun","simple blouses and trousers, or a pressed white nurse's uniform at work","Direct, level alto, brisk. No sugar, but no malice. Nigerian accent."),
'SAMUEL':("Samuel Ekanem, 31","a 31-year-old Nigerian man, lean, medium brown skin, mischievous eyes, clean-shaven, short twists","bright patterned short-sleeve shirts","Quick, playful tenor with comic timing. Drops lower and slower when serious. Nigerian accent."),
'RUTH':("Ruth Ekanem, 26","a 26-year-old Nigerian woman, petite, warm brown skin, dimples, big expressive eyes, short curly afro","colourful casual clothes, a camera strap across her body","Bright, fast, musical. Audibly wounded when hurt. Nigerian accent."),
'BEATRICE':("Beatrice Effiong, 57","a 57-year-old Nigerian woman, thin, upright, deep brown skin, sharp cheekbones like Amara's, deep lines beside the mouth, greying hair under a tightly tied scarf","faded but perfectly pressed wrapper and blouse","Dry, clipped, flat. Statements land like receipts. Almost never raises her voice. Stronger Nigerian accent."),
'TARA':("Tara Udo, 8","an 8-year-old Nigerian girl, round cheeks, warm brown skin, a missing front tooth, two puffs with yellow ribbons","a yellow cotton dress, or a green-checked school uniform","Clear, curious, matter-of-fact child. Never cute on purpose."),
'INE':("Ine, 29","a 29-year-old Nigerian woman, curvy, dark brown skin, bold round glasses, short copper-tinted hair","bold prints with a tape measure round her neck","Lively, teasing, frank. Softens when it matters. Nigerian accent."),
'MRS. ETIM':("Mrs. Etim, 45","a 45-year-old Nigerian woman, composed, medium brown skin, cropped natural hair, calm steady gaze","a plain teal dress and simple pearl earrings","Even, quiet, spacious. Leaves room after every question."),
'MRS. OKON':("Mrs. Okon, 50s","a Nigerian woman in her fifties, short and stout, broad smile, dark brown skin, headscarf tied sideways","mismatched wrapper and T-shirt","Loud, sunny, breathless. Strong Nigerian accent."),
'CHIEF MRS. BASSEY':("Chief Mrs. Bassey, 60s","a Nigerian woman in her sixties, stately, dark brown skin, silver hair in an elegant wrap, coral beads","a tailored burgundy lace outfit","Slow, regal, curious."),
'FATHER':("Amara's father, 40s (flashback)","a Nigerian man in his forties, thin moustache, tired eyes, deep brown skin","a short-sleeved office shirt with a pen in the pocket","Distracted, flat, already half out of the room."),
'YOUNG AMARA':("Amara, age 9 (flashback)","a 9-year-old Nigerian girl, slim, oval face, deep brown skin, large watchful eyes, a tiny mole under the left eye, plain cornrows","a faded blue cotton dress","Small, hopeful, careful."),
'TEENAGE AMARA':("Amara, age 16-17 (flashback)","a teenage Nigerian girl, slim, oval face, deep brown skin, large watchful eyes, a tiny mole under the left eye, short plaited hair","a white-and-navy school uniform","Guarded, eager to please."),
}
MINOR={'CLERK':"Helpful, bored office voice.",'CLIENT':"Confident businesswoman on a phone line.",'SUPPLIER':"Busy market trader on a phone line.",'HOTEL MANAGER':"Polished host at a microphone.",'EVERYBODY':"Four overlapping, delighted voices: Margaret, Elizabeth, Samuel, Ruth."}
LOC={
'suite':"a modest bridal suite in a Calabar family compound, cream walls, one tall window, an ivory wedding dress hanging beside it",
'reception':"an outdoor Nigerian wedding reception under a white canopy, coral and teal fabrics, round tables, palm trees",
'apt':"a small stylish Calabar apartment sitting room, cream walls, wooden shelf with framed photographs, olive curtains, low coffee table",
'dining':"Margaret's dining room, a long worn wooden table for eight, yellow walls crowded with family photographs, lace curtains, a sideboard with her late husband's framed portrait, a doorway to the kitchen",
}
# scene: (mood, {character: delivery})
M=dict(x.split('|',1) for x in '''1|cold tenderness, nerves|AMARA=hopeful, then guarded;BEATRICE=brisk, critical;RUTH=bubbly, sensitive
2|joy, laughter|SAMUEL=playful toast, pauses for laughs;MARGARET=heartfelt, then teasing
3|intimate, sleepy, then a small chill|DAVID=tender, teasing;AMARA=relaxed, later tense
4|warm bustle around one closed person|AMARA=polite, stiff;MARGARET=easy, welcoming;TARA=innocent
5|domestic strain|DAVID=patient, puzzled;AMARA=suspicious, flat
6|private, secretive|DAVID=gentle through a door;AMARA=quiet, almost softened
7|brisk work talk with an edge|INE=amused, then pointed;AMARA=defensive;MARGARET=light, cheerful voice note
8|wariness over a small kindness|AMARA=clipped;DAVID=careful;BEATRICE=accusing, echoing
9|romantic comedy in the rain|AMARA=combative, then surprised;DAVID=mock-formal, charmed
10|cosy, playful, then a sudden hush|SAMUEL=showman;RUTH=eager;AMARA=laughs once, then shuts down;MARGARET=nostalgic
11|confrontation met with an apology|AMARA=sharp, shaking;MARGARET=startled, humble;DAVID=apologetic, firm
12|old guilt|BEATRICE=wounded sarcasm;AMARA=tired, dutiful
13|sunny, then awkward|RUTH=cheerful, then stung;AMARA=amused, then cold
14|lonely childhood memory|YOUNG AMARA=hopeful;TEENAGE AMARA=proud, then deflated;BEATRICE=distracted, flat;FATHER=impersonal
15|banter that turns brittle|SAMUEL=joking;DAVID=patient, frustrated;AMARA=exposed, evasive
16|sunset tenderness|AMARA=slow, confessing;DAVID=soft, steady
17|excitement soured by doubt|INE=thrilled, then honest;AMARA=controlled, prickly
18|disarming lunch|SAMUEL=easy, straightforward;AMARA=probing, slowly amused
19|late-night pressure and relief|AMARA=exhausted, stubborn;INE=kind
20|tender comedy|AMARA=wary, then gentle;ELIZABETH=urgent, later exhausted;TARA=solemn, factual
21|a visit full of pinpricks|BEATRICE=needling;DAVID=courteous, then firm;AMARA=tense
22|quiet after the visit|AMARA=torn, vulnerable;DAVID=low, careful
23|affectionate family planning|RUTH=eager, then uncertain;MARGARET=wise, light;ELIZABETH=practical
24|celebration that breaks|AMARA=rising panic turned to attack;RUTH=apologetic, tearful;MARGARET=steady boundary;DAVID=warning, low
25|marital argument, no shouting|DAVID=tired, firm;AMARA=cornered
26|morning after|RUTH=subdued;MARGARET=clear, loving;DAVID=ashamed
27|careful counselling|MRS. ETIM=measured;AMARA=resistant, then honest;DAVID=earnest
28|sleepless memory|TEENAGE AMARA=pleading;BEATRICE=threatening, casual;FATHER=dismissive
29|a child's honesty, a first apology|TARA=direct;AMARA=humbled;RUTH=polite, hurt
30|fragile truce|AMARA=halting;DAVID=tired, tender
31|remembrance, a test passed|MARGARET=wistful;SAMUEL=fond, comic;AMARA=curious, then alarmed;ELIZABETH=kind, plain
32|poisoned advice, new doubt|BEATRICE=ominous;AMARA=searching
33|triumph crosscut with dread|AMARA=calm, visionary;CHIEF MRS. BASSEY=intrigued
34|medical urgency|ELIZABETH=calm command;BEATRICE=faint, confused;SAMUEL=breathless;DAVID=panicked on a bad line
35|fear and relief|AMARA=breathless, guilty;ELIZABETH=gentle, exact;DAVID=soothing, evasive
36|hushed pre-dawn truth|MARGARET=almost whispering;BEATRICE=weak, suspicious, then bare
37|discovery and betrayal|AMARA=icy, hurt;DAVID=caught, sincere;BEATRICE=bitter
38|the breaking point|AMARA=hard, level, then vicious;MARGARET=wounded, quiet authority;RUTH=furious, shaking;SAMUEL=stunned
39|heartbreak on the steps|DAVID=crying, controlled;AMARA=panicking
40|leaving|FATHER=flat;AMARA=barely a whisper
41|cold welcome|BEATRICE=flat, a flicker of worry
42|brothers at midnight|DAVID=broken, wry;SAMUEL=soft, truthful
43|an emptied table|MARGARET=honest, weary;RUTH=protective
44|a friend tells the truth|INE=blunt, loving;AMARA=numb, then breaking
45|seeing the pattern from outside|BEATRICE=dismissive, later secretly happy;AMARA=dawning realisation;MRS. OKON=cheerful, then hurt
46|discovery alone|AMARA=wondering whisper
47|breakthrough|AMARA=raw, slow;MRS. ETIM=very gentle
48|mother and daughter, finally|AMARA=calm, brave;BEATRICE=defensive, then stripped bare
49|reconciliation, honest and unhurried|AMARA=plain, steady, no excuses;DAVID=hurt, loving
50|the apology|AMARA=trembling, direct;MARGARET=honest, tender
51|facing everyone|AMARA=humble, clear;ELIZABETH=frank;SAMUEL=gentle humour;RUTH=guarded;MARGARET=warm, dry
52|victory shared|AMARA=joyful;INE=ecstatic;DAVID=booming with pride;RUTH=cautious, professional
53|ordinary happiness|AMARA=easy, surprised at herself;MARGARET=light;DAVID=hopeful comedy
54|pride and homecoming|AMARA=open;RUTH=moved;SAMUEL=teasing;BEATRICE=stiff, curious;MRS. OKON=gleeful
55|public celebration, small thaw|AMARA=self-assured;MARGARET=gracious;BEATRICE=reluctant, sincere at the end
56|a place at the table|MARGARET=tender;SAMUEL=theatrical;AMARA=unguarded
57|peace|AMARA=soft, happy;DAVID=loving, amused;MARGARET=moved'''.split('\n'))
rows=[]
for v in V:
    mood,ds=M[str(v['scene'])].split('|'); d=dict(x.split('=') for x in ds.split(';'))
    dirn=', '.join(x for x in (v['cue'],d.get(v['character'],mood)) if x)
    if v['source']=='phone or memory': dirn+=' (filtered: phone line, voice note or memory echo)'
    if v['source']=='off screen': dirn+=' (muffled, from another room)'
    rows.append([v['id'],v['character'],dirn,v['text'],round(max(1,len(v['text'].split())/140*60),1)])
with open(H/'voice_script.csv','w',newline='',encoding='utf-8-sig') as f:
    w=csv.writer(f); w.writerow(['line_id','character','direction','text','est_seconds']); w.writerows(rows)
# ---- bible
b=['# There Is Love at Home: character and voice bible','',
 'Everyone here is fictional. Generate the reference portrait first, pick one, and attach that image to every shot the character is in. Text prompts alone will not keep a face the same.','',
 f'**Style lock:** {STYLE}','']
for k,(n,look,wd,vo) in C.items():
    c=sum(v['character']==k for v in V); ch=sum(len(v['text']) for v in V if v['character']==k)
    b+=[f'## {n}','',f'**Reference portrait prompt:** Character reference, front view and three-quarter view, chest up, neutral expression, plain grey background. {look[0].upper()+look[1:]}, wearing {wd}. Style: {STYLE}','',f'**Voice:** {vo}','',f'**Lines:** {c} ({ch:,} characters)','']
b+=['## Small voice parts','']+[f'- **{k.title()}:** {v}' for k,v in MINOR.items()]
(H/'character_bible.md').write_text('\n'.join(b)+'\n')
# ---- shots
WEAR={(1,'AMARA'):'an ivory silk robe, bridal makeup half finished',(1,'RUTH'):'a teal bridesmaid dress',(1,'BEATRICE'):'a stiff bronze lace outfit and headtie',
(2,'AMARA'):'a delicate ivory wedding dress',(2,'DAVID'):'an embroidered white traditional outfit with coral beads',(2,'MARGARET'):'a gold lace gown and teal headtie',(2,'SAMUEL'):'a teal embroidered outfit',(2,'BEATRICE'):'a stiff bronze lace outfit and headtie',(2,'RUTH'):'a teal bridesmaid dress',(2,'ELIZABETH'):'a teal lace gown',
(3,'AMARA'):'an oversized white T-shirt, bridal makeup still on',(3,'DAVID'):'a white vest and the trousers of his wedding outfit',
(4,'AMARA'):'a buttoned cream blouse and charcoal skirt',(4,'DAVID'):'a rolled-sleeve pale blue shirt',(4,'MARGARET'):'an indigo and gold boubou',(4,'ELIZABETH'):'a simple rust blouse',(4,'SAMUEL'):'a bright patterned short-sleeve shirt',(4,'RUTH'):'an orange sundress',(4,'TARA'):'a yellow cotton dress'}
SC={1:('suite','soft golden morning window light'),2:('reception','bright late-afternoon sun through white canopy'),3:('apt','one warm lamp at night, wedding clothes over the chairs'),4:('dining','bright Sunday noon light through lace')}
shots=[];cnt={}
for l in (H/'shots_01-04.txt').read_text().split('\n'):
    if not l.strip(): continue
    s,fr,ch,desc,ls,mv=[x.strip() for x in l.split('|')]; s=int(s); cnt[s]=cnt.get(s,0)+1
    ids=[]
    for p in filter(None,ls.split(',')):
        a,_,z=p.partition('-'); ids+=[f'S{s:02d}-{i:03d}' for i in range(int(a),int(z or a)+1)]
    for i in ids: assert i in L,i
    cs=[c for c in ch.split(',') if c]
    who='. '.join(f"{C[c][0].split(',')[0]}: {C[c][1]}, wearing {WEAR.get((s,c),C[c][2])}" for c in cs)
    loc,li=SC[s]
    prompt=f"{fr}. {desc}. "+(who+'. ' if who else '')+f"Setting: {LOC[loc]}. Light: {li}. Style: {STYLE}"
    sec=round(max(3,sum(len(L[i]['text'].split()) for i in ids)/140*60+.8*len(ids)+.5),1)
    shots.append(dict(id=f'S{s:02d}-{chr(35)}{cnt[s]:02d}'.replace('#','shot'),scene=s,ids=ids,prompt=prompt,move=mv,sec=sec,refs=cs))
used=[i for x in shots for i in x['ids']]; want=[v['id'] for v in V if v['scene']<5]
assert used==want,(set(want)-set(used),[a for a,b in zip(used,want) if a!=b][:3])
o=['# Shot prompts: scenes 1 to 4 (look test)','',f"{len(shots)} shots, about {sum(x['sec'] for x in shots)/60:.1f} minutes. Attach the reference portrait of each character named in a shot. Add phone messages and cake lettering in the edit, because image tools misspell text.",'']
for x in shots:
    if not o or x['id'].endswith('shot01'): o+=[f"# Scene {x['scene']}",'']
    o+=[f"## {x['id']} ({x['sec']} s)",'',f"**Image prompt:** {x['prompt']}",'',f"**Movement:** {x['move']}",'',f"**References:** {', '.join(C[c][0].split(',')[0] for c in x['refs']) or 'none'}",'']
    o+=['**Voice:**','']+[f"- `{i}` {L[i]['character'].title()}: {L[i]['text']}" for i in x['ids']]+[''] if x['ids'] else ['**Voice:** none, music and room sound','']
(H/'shot_prompts_scenes_01-04.md').write_text('\n'.join(o))
with open(H/'shot_prompts_scenes_01-04.csv','w',newline='',encoding='utf-8-sig') as f:
    w=csv.writer(f); w.writerow(['shot_id','seconds','image_prompt','movement','references','voice_lines'])
    for x in shots: w.writerow([x['id'],x['sec'],x['prompt'],x['move'],'; '.join(x['refs']),' '.join(x['ids'])])
print(len(shots),cnt,sum(x['sec'] for x in shots)/60,'chars',sum(len(v['text']) for v in V))
