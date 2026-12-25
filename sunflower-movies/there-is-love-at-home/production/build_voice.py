"""Extract every spoken line from screenplay_v2.txt into voice_lines.json."""
import json,re,collections,pathlib
here=pathlib.Path(__file__).parent
t=(here.parent/'screenplay_v2.txt').read_text(); t=t[:t.index('\nTHE END')]
out=[];sc=0;head='';who=None;par='';buf=[];n=0
def flush():
    global who,par,buf,n
    if who and buf:
        n+=1; m=re.match(r"(.+?) \((V\.O\.|O\.S\.)\)$",who)
        out.append(dict(id=f'S{sc:02d}-{n:03d}',scene=sc,character=m[1] if m else who,
          source={'V.O.':'phone or memory','O.S.':'off screen'}[m[2]] if m else 'on screen',cue=par,text=' '.join(buf)))
    who=None;par='';buf=[]
for l in t.split('\n'):
    i=len(l)-len(l.lstrip()); s=l.strip()
    m=re.match(r'(\d+)\. ((?:INT|EXT).*) \([\d.]+ MIN\)$',l)
    if m: flush(); sc=int(m[1]);n=0
    elif not s: 
        if buf: flush()
    elif i==25: flush(); who=s
    elif i==19: par=s.strip('()')
    elif i==14: buf.append(s)
flush()
(here/'voice_lines.json').write_text(json.dumps(out,indent=1,ensure_ascii=False))
c=collections.Counter(x['character'] for x in out)
print(len(out),sum(len(x['text'].split()) for x in out),sum(len(x['text']) for x in out),c)
