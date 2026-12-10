# -*- coding: utf-8 -*-
"""卷一引文卷次粗核（只報不改）：引文首 16 字定位分段檔，與「卷N」比對。"""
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
    for n in (16,14,12):
        for i in range(0,max(1,len(qn)-n+1)):
            w=qn[i:i+n]
            if len(w)<n: break
            for a,b,txt,name in files:
                if w in txt: return a,b,name,w
    return None
L=(ROOT/"原稿/起心動念：四分律的心智顯微鏡與唯識解剖.txt").read_text(encoding="utf-8").split("\n")
bad=[]
for i,l in enumerate(L):
    if l.startswith("> **「") and i+1<len(L) and "——" in L[i+1]:
        src=L[i+1]
        m=re.search(r"卷\s*(第?[一二三四五六七八九十]+|\d+)",src)
        if not m: continue
        vol=cn2i(m.group(1))
        if not vol: continue
        loc=locate(l)
        if not loc: continue
        a,b,name,w=loc
        if not (a<=vol<=b): bad.append((i+1,vol,a,b,name,src[:40],w))
print("越段",len(bad))
for x in bad: print("  L%d 標卷%d 實段%d-%d %s | %s | %s"%x)
