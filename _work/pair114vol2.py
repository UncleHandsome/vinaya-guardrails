# -*- coding: utf-8 -*-
"""卷二正文引文塊卷次粗核（只報不改）。"""
import re, unicodedata
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
SRC=Path("C:/Users/lionc/OneDrive/桌面/XW/律本/01_原文/四分律")
def norm(s):
    s=unicodedata.normalize("NFKC",s); return re.sub(r"[^\u4e00-\u9fff]","",s)
files=[]
for p in sorted(SRC.glob("*.txt")):
    m=re.match(r"(\d+)-(\d+)",p.name)
    files.append((int(m.group(1)),int(m.group(2)),norm(p.read_text(encoding="utf-8")),p.name))
CN={c:i for i,c in enumerate("一二三四五六七八九",1)}
def cn2i(s):
    s=s.replace("第","").replace("卷","").strip()
    if s.isdigit(): return int(s)
    if s=="十": return 10
    if s.startswith("十"): return 10+CN.get(s[1:],0)
    if "十" in s:
        a,b=s.split("十",1); return CN.get(a,0)*10+(CN.get(b,0) if b else 0)
    return CN.get(s)
def locate(q):
    qn=norm(q)
    for n in (16,14,12,10):
        for i in range(0,max(1,len(qn)-n+1)):
            w=qn[i:i+n]
            if len(w)<n: break
            for a,b,txt,name in files:
                if w in txt: return a,b,name,w
    return None
L=(ROOT/"如法推尋：僧伽憲政、法權審理與修復正義.txt").read_text(encoding="utf-8").split("\n")
bad=[];ok=0;skip=0
for i,l in enumerate(L):
    if not (l.startswith("> **「") or l.startswith("> 「")): continue
    nxt=L[i+1] if i+1<len(L) else ""
    if "——" not in nxt: continue
    m=re.search(r"卷\s*(第?[一二三四五六七八九十]+|\d+)(?:\s*至\s*(第?[一二三四五六七八九十]+|\d+))?",nxt)
    if not m: skip+=1; continue
    v1=cn2i(m.group(1)); v2=cn2i(m.group(2)) if m.group(2) else v1
    loc=locate(l)
    if not loc: skip+=1; continue
    a,b,name,w=loc
    if not (v1<=b and a<=v2):
        bad.append((i+1,v1,v2,a,b,name,nxt[:40],w))
    else: ok+=1
print("相符",ok,"越段",len(bad),"未定位",skip)
for x in bad: print("  L%d 標卷%d-%d 實段%d-%d %s | %s | %s"%x)
