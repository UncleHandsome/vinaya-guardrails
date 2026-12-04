# -*- coding: utf-8 -*-
"""部派之鏡引文卷次粗核（只報不改）：按所標部派定位分檔，與所標卷次比對。"""
import re, unicodedata
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
BASE=Path("C:/Users/lionc/OneDrive/桌面/XW/律本/01_原文")
MAP={"五分律":"五分律","十誦律":"十誦律","僧祇律":"摩訶僧祇律","摩訶僧祇律":"摩訶僧祇律",
     "根本說一切有部":"根本說一切有部毘奈耶","根有律":"根本說一切有部毘奈耶"}
def norm(s):
    s=unicodedata.normalize("NFKC",s); return re.sub(r"[^\u4e00-\u9fff]","",s)
cache={}
def files(name):
    if name in cache: return cache[name]
    out=[]
    for p in sorted((BASE/name).glob("*.txt")):
        m=re.match(r"(\d+)-(\d+)",p.name)
        if not m: continue
        out.append((int(m.group(1)),int(m.group(2)),norm(p.read_text(encoding="utf-8")),p.name))
    cache[name]=out; return out
CN={c:i for i,c in enumerate("一二三四五六七八九",1)}
def cn2i(s):
    s=s.replace("第","").strip()
    if s.isdigit(): return int(s)
    if s=="十": return 10
    if s.startswith("十"): return 10+CN.get(s[1:],0)
    if "十" in s:
        a,b=s.split("十",1); return CN.get(a,0)*10+(CN.get(b,0) if b else 0)
    return CN.get(s)
def locate(q,fs):
    qn=norm(q)
    for n in (16,14,12):
        for i in range(0,max(1,len(qn)-n+1)):
            w=qn[i:i+n]
            if len(w)<n: break
            for a,b,txt,name in fs:
                if w in txt: return a,b,name,w
    return None
bad=[];ok=0;skip=0
for book in ("起心動念：四分律的心智顯微鏡與唯識解剖.txt","如法推尋：僧伽憲政、法權審理與修復正義.txt"):
    L=(ROOT/book).read_text(encoding="utf-8").split("\n")
    for i,l in enumerate(L):
        if "部派之鏡" not in l: continue
        blk=" ".join(L[i:i+3])
        mm=re.search(r"《([^》]+)》\s*卷\s*(第?[一二三四五六七八九十百]+|\d+)",blk)
        if not mm: continue
        key=next((v for k,v in MAP.items() if k in mm.group(1)),None)
        if not key: skip+=1; continue
        vol=cn2i(mm.group(2))
        qs=re.findall(r"「([^」]{10,})」",blk)
        if not qs: skip+=1; continue
        loc=None
        for q in qs:
            loc=locate(q,files(key))
            if loc: break
        if not loc: skip+=1; continue
        a,b,name,w=loc
        if not (a<=vol<=b): bad.append((book[:4],i+1,key,vol,a,b,name,w))
        else: ok+=1
print("相符",ok,"越段",len(bad),"未定位",skip)
for x in bad: print("  %s L%d %s 標卷%d 實段%d-%d %s | %s"%x)
