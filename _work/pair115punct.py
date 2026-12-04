# -*- coding: utf-8 -*-
"""卷一引文塊「！」是否原典所有（只報不改）。取「！」前 6 漢字定位語料，視其後 3 字內有無「！」。"""
import re, unicodedata
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
SRC=Path("C:/Users/lionc/OneDrive/桌面/XW/律本/01_原文/四分律")
raw="".join(p.read_text(encoding="utf-8") for p in sorted(SRC.glob("*.txt")))
def han(s): return re.sub(r"[^\u4e00-\u9fff]","",s)
L=(ROOT/"起心動念：四分律的心智顯微鏡與唯識解剖.txt").read_text(encoding="utf-8").split("\n")
bad=[];tot=0;unloc=0
for i,l in enumerate(L):
    if not l.startswith("> **「"): continue
    if i+1>=len(L) or "——" not in L[i+1]: continue
    body=l
    for m in re.finditer(r"！",body):
        tot+=1
        pre=han(body[:m.start()])[-6:]
        if len(pre)<4: continue
        j=raw.find(pre)
        if j<0: unloc+=1; continue
        tail=raw[j+len(pre):j+len(pre)+3]
        if "！" not in tail:
            bad.append((i+1,pre,body[max(0,m.start()-14):m.start()+3]))
print("引文塊叹号",tot,"未定位",unloc,"原典無叹号",len(bad))
for x in bad: print("  L%d …%s！ | %s"%(x[0],x[1],x[2]))
