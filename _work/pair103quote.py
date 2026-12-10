# -*- coding: utf-8 -*-
"""附錄二 102 案引文之逐字覆核（只報不改）：以本地四分律六十卷語料為底，
   去標點後取 12 字滑窗；一行之中若無任何滑窗命中，報『整行未證』；
   若命中率低於 0.5，報『低覆蓋』。"""
import re, unicodedata
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
SRC=Path("C:/Users/lionc/OneDrive/桌面/XW/律本/01_原文/四分律")
def norm(s):
    s=unicodedata.normalize("NFKC",s)
    return re.sub(r"[^\u4e00-\u9fff]","",s)
corpus="".join(norm(p.read_text(encoding="utf-8")) for p in sorted(SRC.glob("*.txt")))
F2=(ROOT/"原稿/如法推尋：僧伽憲政、法權審理與修復正義.txt").read_text(encoding="utf-8")
rows=[(i+1,l) for i,l in enumerate(F2.split("\n")) if l.startswith("| **〔案例")]
print("附錄二列數",len(rows))
bad=[];low=[]
for ln,l in rows:
    cells=[c.strip() for c in l.strip("|").split("|")]
    if len(cells)<3: continue
    qn=norm(cells[2])
    if len(qn)<12: continue
    wins=[qn[i:i+12] for i in range(0,len(qn)-11)]
    hit=sum(1 for w in wins if w in corpus)
    rate=hit/len(wins)
    name=re.sub(r"[*〔〕]","",cells[0])[:24]
    if hit==0: bad.append((ln,name,len(qn)))
    elif rate<0.5: low.append((ln,name,rate,len(qn)))
print("整行未證",len(bad))
for ln,name,n in bad: print("  L%d %s len=%d"%(ln,name,n))
print("低覆蓋",len(low))
for ln,name,r,n in low: print("  L%d %s rate=%.2f len=%d"%(ln,name,r,n))
