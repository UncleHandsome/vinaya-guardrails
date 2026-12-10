# -*- coding: utf-8 -*-
"""部派之鏡引文逐字覆核（只報不改）：按所標部派取對應語料，12 字滑窗。"""
import re, unicodedata
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
BASE=Path("C:/Users/lionc/OneDrive/桌面/XW/律本/01_原文")
MAP={"五分律":"五分律","十誦律":"十誦律","僧祇律":"摩訶僧祇律","摩訶僧祇律":"摩訶僧祇律","根本說一切有部":"根本說一切有部毘奈耶","根有律":"根本說一切有部毘奈耶"}
def norm(s):
    s=unicodedata.normalize("NFKC",s); return re.sub(r"[^\u4e00-\u9fff]","",s)
cache={}
def corpus(name):
    if name in cache: return cache[name]
    d=BASE/name
    t="".join(norm(p.read_text(encoding="utf-8")) for p in sorted(d.glob("*.txt"))) if d.exists() else ""
    cache[name]=t; return t
bad=[];tot=0
for book in ("原稿/起心動念：四分律的心智顯微鏡與唯識解剖.txt","原稿/如法推尋：僧伽憲政、法權審理與修復正義.txt"):
    L=(ROOT/book).read_text(encoding="utf-8").split("\n")
    for i,l in enumerate(L):
        if "部派之鏡" not in l: continue
        # 取本行與後兩行
        blk=" ".join(L[i:i+3])
        mm=re.search(r"《([^》]+)》",blk)
        if not mm: continue
        key=None
        for k in MAP:
            if k in mm.group(1): key=MAP[k]; break
        if not key: continue
        qs=re.findall(r"「([^」]{12,})」",blk)
        for q in qs:
            qn=norm(q)
            if len(qn)<12: continue
            tot+=1
            w=[qn[j:j+12] for j in range(len(qn)-11)]
            hit=sum(1 for x in w if x in corpus(key))
            if hit==0: bad.append((book[:4],i+1,key,qn[:34]))
print("引文",tot,"整段未證",len(bad))
for x in bad: print("  %s L%d %s | %s"%x)
