"""Split script.txt into beats of about 6 seconds (about 15 words at 2.4 words/s)."""
import json,re
T,MAX=16,24
paras=[p.strip() for p in open('script.txt').read().split('\n') if p.strip()]
units=[]  # (text, break cost after this unit)
for p in paras:
    ss=re.split(r'(?<=[.?!])\s+',p)
    for i,x in enumerate(ss):
        cl=re.split(r'(?<!Ann Arbor,)(?<!hurt,)(?<!once,)(?<=,)\s+',x) if len(x.split())>MAX-4 else [x]
        for j,c in enumerate(cl):
            end=i==len(ss)-1 and j==len(cl)-1
            units.append([c,0 if end else (12 if j==len(cl)-1 else 45),p.startswith('Life number') and end and False or end])
n=len(units);INF=1e18
best=[0]+[INF]*n;prev=[0]*(n+1)
for e in range(1,n+1):
    for b in range(e-1,-1,-1):
        w=sum(len(u[0].split()) for u in units[b:e])
        if w>MAX and e-b>1: break
        cross=sum(1 for u in units[b:e-1] if u[2])
        if any(u[0].startswith('Life number') for u in units[b+1:e]): break
        c=best[b]+(w-T)**2+units[e-1][1]+cross*25
        if c<best[e]: best[e]=c;prev[e]=b
out=[];e=n
while e: out.append(' '.join(u[0] for u in units[prev[e]:e]));e=prev[e]
out=out[::-1]
assert ' '.join(out).split()==open('script.txt').read().split()
json.dump(out,open('beats.json','w'),indent=0,ensure_ascii=False)
print(len(out),sum(len(b.split()) for b in out)/len(out)/2.4,max(len(b.split()) for b in out))
