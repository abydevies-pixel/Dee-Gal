"""Build the three Episode 7 thumbnails (1280x720) from the mascot vector head.
Run: python3 make_thumbs.py PATH_TO_ANTON.woff2   (Anton font, npm package @fontsource/anton)"""
import base64,random,re,subprocess,sys,os,tempfile
here=os.path.dirname(os.path.abspath(__file__))
font=base64.b64encode(open(sys.argv[1],'rb').read()).decode()
s=open(os.path.join(here,'../../characters/sheet.svg')).read()
k=s.find('</text>',s.rfind('Deadpan (default)',0,s.find('Skeptical')))+7
g=s[k:s.find('<text',k)]
inner=g[g.find('>')+1:g.rfind('</g>')]
a=inner.find('<g transform="rotate(-6 500 330)">'); b=inner.find('</g>',a)+4
HAIR='<path d="M318 430 C 292 300 360 205 500 205 C 645 205 712 300 682 430 C 668 400 655 385 640 372 L 612 402 L 592 352 L 566 398 L 540 350 L 512 400 L 484 350 L 458 398 L 432 354 L 408 402 L 384 362 C 355 380 332 402 318 430 Z" fill="#6B4226" stroke-width="9"/><path d="M430 250 q40 -22 90 -20 M400 290 q30 -25 60 -30 M560 245 q45 18 62 50" fill="none" stroke="#4a2c17" stroke-width="7"/>'
HEAD=inner[:a]+HAIR+inner[b:]
CROWN='<path d="M330 330 L 300 150 L 385 235 L 430 105 L 500 215 L 570 105 L 615 235 L 700 150 L 670 330 Z" fill="#E3B23C" stroke-width="10"/><path d="M328 325 Q500 365 672 325 L 674 285 Q500 322 326 285 Z" fill="#B98420" stroke-width="8"/><circle cx="500" cy="270" r="19" fill="#8E1616" stroke-width="7"/><circle cx="410" cy="262" r="12" fill="#8E1616" stroke-width="6"/><circle cx="590" cy="262" r="12" fill="#8E1616" stroke-width="6"/>'
def head(x,y,sc,extra='',arms='500,770 400,880 370,1000|500,770 600,880 630,1000'):
    body='<polyline points="500,690 500,1300" fill="none" stroke-width="34"/>'+''.join(f'<polyline points="{p}" fill="none" stroke-width="30"/>' for p in arms.split('|') if p)
    return f'<g transform="translate({x} {y}) scale({sc})" stroke="#1A1A1A" stroke-linecap="round" stroke-linejoin="round">{body}{HEAD}{extra}</g>'
def text(x,y,size,t,fill='#fff',anchor='start',rot=0,sw=16):
    return f'<text x="{x}" y="{y}" font-family="Anton" font-size="{size}" fill="{fill}" stroke="#120808" stroke-width="{sw}" stroke-linejoin="round" paint-order="stroke" text-anchor="{anchor}" transform="rotate({rot} {x} {y})">{t}</text>'
def lines(x,y,w,n,gap,col='#b9a98a',h=7,seed=1):
    r=random.Random(seed); return ''.join(f'<rect x="{x}" y="{y+i*gap}" width="{w*r.uniform(.6,1):.0f}" height="{h}" rx="3" fill="{col}"/>' for i in range(n))
def graves(y0,y1,seed=3):
    r=random.Random(seed);o='';y=y0;st=.35
    while y<y1:
        x=-20+r.uniform(0,20)
        while x<1300:
            o+=f'<path d="M{x-13*st:.0f} {y:.0f} v{-26*st:.0f} a{13*st:.1f} {13*st:.1f} 0 0 1 {26*st:.1f} 0 v{26*st:.0f} z" fill="#241210" stroke="#7a3a26" stroke-width="{1.6*st:.1f}"/>'; x+=62*st
        y+=30*st; st*=1.22
    return o
def paper(x,y,w,h,rot,body): return f'<g transform="translate({x} {y}) rotate({rot})"><rect x="12" y="14" width="{w}" height="{h}" fill="#000" opacity=".35"/><rect width="{w}" height="{h}" fill="#F2E8D5" stroke="#1A1A1A" stroke-width="7"/>{body}</g>'
SKY='<defs><linearGradient id="s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2a0c0a"/><stop offset=".62" stop-color="#9c2c17"/><stop offset="1" stop-color="#e08a3a"/></linearGradient></defs>'
T={}
# A: the failed paper, with the consequence behind it
T['A_he_failed']=SKY+'<rect width="1280" height="430" fill="url(#s)"/><rect y="425" width="1280" height="300" fill="#5b2a1c"/>'+graves(436,740)+\
 head(690,-70,.78,arms='500,770 330,850 170,760|500,770 600,880 630,1000')+\
 paper(585,365,240,310,-9,lines(28,34,190,4,24)+lines(28,232,190,3,24,seed=4)+'<text x="125" y="228" font-family="Anton" font-size="190" text-anchor="middle" fill="#C41616">F</text>')+\
 text(44,180,158,'HE FAILED')+text(44,328,124,'20 MILLION','#FFD23F')+text(44,466,124,'DIED','#FFD23F')
# B: the list with your name missing
names=''.join(f'<rect x="70" y="{60+i*62}" width="{w}" height="26" rx="6" fill="#40352a"/>' for i,w in enumerate([390,330,420,0,360,400,310,380,340,400]) if w)
T['B_not_on_the_list']='<rect width="1280" height="720" fill="#7d7a66"/><g stroke="#646150" stroke-width="4">'+''.join(f'<path d="M0 {y}H1280"/>' for y in range(60,720,72))+'</g>'+\
 paper(60,40,520,760,-2,names+'<rect x="48" y="228" width="424" height="58" rx="6" fill="none" stroke="#C41616" stroke-width="11"/>')+\
 head(640,190,.72,arms='500,770 330,790 60,420|500,770 600,880 630,1000')+\
 text(925,125,104,'NOT ON THE LIST','#fff','middle')+text(925,238,84,'SO HE CAME BACK','#FFD23F','middle')
# C: failed student to king
T['C_failed_4_times']=SKY+'<rect width="640" height="720" fill="#8d947f"/><rect x="640" width="640" height="720" fill="url(#s)"/><g transform="translate(0,0)"><clipPath id="r"><rect x="640" y="0" width="640" height="720"/></clipPath><g clip-path="url(#r)"><rect x="640" y="520" width="640" height="200" fill="#5b2a1c"/>'+graves(530,740,5)+'</g></g>'+\
 head(-60,70,.72,arms='500,770 400,880 420,1000|500,770 600,860 640,760')+paper(370,480,170,215,8,lines(20,22,130,2,20)+lines(20,172,130,2,20,seed=6)+'<text x="85" y="160" font-family="Anton" font-size="125" text-anchor="middle" fill="#C41616">F</text>')+\
 head(590,70,.72,CROWN)+'<rect x="632" width="16" height="720" fill="#120808"/>'+\
 text(318,132,98,'FAILED 4 TIMES',anchor='middle')+text(964,132,98,'STARTED A WAR','#FFD23F','middle')
for n,b in T.items():
    html=f'<style>@font-face{{font-family:Anton;src:url(data:font/woff2;base64,{font})}}body{{margin:0}}</style><svg xmlns="http://www.w3.org/2000/svg" width="1280" height="720" viewBox="0 0 1280 720">{b}</svg>'
    f=tempfile.NamedTemporaryFile('w',suffix='.html',delete=False);f.write(html);f.close()
    js="const{chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1280,height:720}});await p.goto('file://'+process.argv[1]);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(200);await p.screenshot({path:process.argv[2]});await b.close()})()"
    subprocess.run(['node','-e',js,f.name,os.path.join(here,f'thumb_{n}.png')],check=True); os.unlink(f.name)
