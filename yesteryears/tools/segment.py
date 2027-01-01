#!/usr/bin/env python3
"""Split script.txt into 3-5 second beats (max 12 words) -> beats.json.
Lines in [BRACKETS] are chapter markers: not beats, recorded in chapters.json.
Also writes paragraphs.json: for each paragraph, its chapter and beat range."""
import re, json, math, sys, os
ep=sys.argv[1]; MAX=12
t=open(os.path.join(ep,'script.txt')).read()
def even(w):
    n=math.ceil(len(w)/MAX); k=math.ceil(len(w)/n)
    return [' '.join(w[i:i+k]) for i in range(0,len(w),k)]
def splitlong(s):
    w=s.split()
    if len(w)<=MAX: return [s]
    parts=[];buf=[]
    for c in re.split(r'(?<=,)\s+',s):
        cw=c.split()
        if buf and len(buf)+len(cw)>MAX: parts.append(buf); buf=[]
        buf=buf+cw
    if buf: parts.append(buf)
    out=[]
    for p in parts: out+= even(p) if len(p)>MAX else [' '.join(p)]
    res=[]
    for o in out:
        if res and (len(o.split())<3 or len(res[-1].split())<3) and len(res[-1].split())+len(o.split())<=MAX: res[-1]+=' '+o
        else: res.append(o)
    if any(len(r.split())<3 for r in res): return even(w)
    return res
beats=[];chapters=[];paras=[];chap=None
for p in [x.strip() for x in t.split('\n') if x.strip()]:
    m=re.match(r'^\[(.*)\]$',p)
    if m: chap=m.group(1); chapters.append(dict(title=chap,first_beat=len(beats)+1)); continue
    start=len(beats)+1; cur=[]
    for s in re.split(r'(?<=[.!?])\s+',p):
        for pt in splitlong(s):
            pw=pt.split()
            if cur and len(cur)+len(pw)>MAX: beats.append(' '.join(cur)); cur=[]
            cur+=pw
    if cur: beats.append(' '.join(cur))
    paras.append(dict(n=len(paras)+1,chapter=chap,first=start,last=len(beats),text=p))
json.dump(beats,open(os.path.join(ep,'beats.json'),'w'),indent=0)
json.dump(chapters,open(os.path.join(ep,'chapters.json'),'w'),indent=1)
json.dump(paras,open(os.path.join(ep,'paragraphs.json'),'w'),indent=1)
print(len(beats),'beats',len(paras),'paragraphs',len(chapters),'chapters')
