# -*- coding: utf-8 -*-
"""卷一引文之逐字覆核（只報不改）：以 `> **「` 起、下一行含「——」者為引文塊；
   去標點後 12 字滑窗，整塊無命中者報『未證』。"""
import re, unicodedata
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
SRC=Path("C:/Users/lionc/OneDrive/桌面/XW/律本/01_原文/四分律")
def norm(s):
    s=unicodedata.normalize("NFKC",s)
    return re.sub(r"[^\u4e00-\u9fff]","",s)
corpus="".join(norm(p.read_text(encoding="utf-8")) for p in sorted(SRC.glob("*.txt")))
F1=(ROOT/"原稿/起心動念：四分律的心智顯微鏡與唯識解剖.txt").read_text(encoding="utf-8")
L=F1.split("\n")
blocks=[]
for i,l in enumerate(L):
    if l.startswith("> **「") and i+1<len(L) and "——" in L[i+1]:
        blocks.append((i+1,l,L[i+1][:40]))
print("引文塊",len(blocks))
bad=[]
for ln,l,src in blocks:
    qn=norm(l)
    if len(qn)<12: continue
    wins=[qn[i:i+12] for i in range(0,len(qn)-11)]
    hit=sum(1 for w in wins if w in corpus)
    if hit==0: bad.append((ln,src,qn[:30]))
print("整塊未證",len(bad))
for ln,src,head in bad: print("  L%d %s | %s"%(ln,src,head))
