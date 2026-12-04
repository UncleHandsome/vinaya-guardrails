# -*- coding: utf-8 -*-
"""兩冊同案之「篇聚＋條號」對合（只報不改）。"""
import re
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
F1=(ROOT/"起心動念：四分律的心智顯微鏡與唯識解剖.txt").read_text(encoding="utf-8").split("\n")
F2=(ROOT/"如法推尋：僧伽憲政、法權審理與修復正義.txt").read_text(encoding="utf-8").split("\n")
# F1：卡 → 引文出处的篇聚条号
f1={}; cur=None
for l in F1:
    m=re.match(r"^####\s*【案卷\s*(\d+)",l)
    if m: cur=m.group(1); continue
    if cur and l.startswith("> ——") and ("條" in l or "僧殘" in l or "波逸提" in l):
        f1.setdefault(cur, l)
        cur=None
# F2：附錄二 案例 → 篇聚条号
f2={}
for l in F2:
    if not l.startswith("| **〔案例"): continue
    c=[x.strip() for x in l.strip("|").split("|")]
    m=re.search(r"案例\s*(\d+)",c[0])
    if m and len(c)>1: f2[m.group(1)]=c[1]
def num(s):
    m=re.search(r"第\s*([一二三四五六七八九十百]+|\d+)\s*(?:條|僧殘|波逸提|捨墮)",s)
    return m.group(1) if m else None
print("F1 卡出處",len(f1),"F2 案",len(f2))
for k in sorted(set(f1)&set(f2),key=int):
    a,b=f1[k],f2[k]
    na,nb=num(a),num(b)
    if na and nb and na!=nb:
        print("  案%s：F1「%s」 vs F2「%s」"%(k,a[:70],b[:70]))
