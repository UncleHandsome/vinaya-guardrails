# -*- coding: utf-8 -*-
"""卷一引文塊標點逐類覆核（只報統計，不改）：以「前6漢字」定位語料，比對該處標點。"""
import re
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
SRC=Path("C:/Users/lionc/OneDrive/桌面/XW/律本/01_原文/四分律")
raw="".join(p.read_text(encoding="utf-8") for p in sorted(SRC.glob("*.txt")))
def han(s): return re.sub(r"[^\u4e00-\u9fff]","",s)
L=(ROOT/"起心動念：四分律的心智顯微鏡與唯識解剖.txt").read_text(encoding="utf-8").split("\n")
from collections import Counter
stat=Counter(); miss=Counter(); samples={}
for i,l in enumerate(L):
    if not l.startswith("> **「"): continue
    if i+1>=len(L) or "——" not in L[i+1]: continue
    for m in re.finditer(r"[，。；：？！]",l):
        p=l[m.start()]
        pre=han(l[:m.start()])[-6:]
        if len(pre)<4: continue
        j=raw.find(pre)
        if j<0: miss[p]+=1; continue
        tail=raw[j+len(pre):j+len(pre)+3]
        # 取原典此處第一個標點
        k=next((c for c in tail if c in "，。；：？！"),"?")
        stat[(p,k)]+=1
        if p!=k and p in "；：" and (p,k) not in samples:
            samples[(p,k)]=(i+1,pre,l[max(0,m.start()-18):m.start()+4])
print("替換統計（書中標點→原典標點）")
for (p,k),c in sorted(stat.items(),key=lambda x:-x[1]):
    if p!=k: print("  %s → %s ：%d"%(p,k,c))
print("未定位",dict(miss))
print("樣本")
for (p,k),(ln,pre,ctx) in samples.items():
    print("  %s→%s L%d …%s%s | %s"%(p,k,ln,pre,p,ctx))
