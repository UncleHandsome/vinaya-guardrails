# -*- coding: utf-8 -*-
"""兩冊同案卷次對合（只報不改）：F1 案卷卡之引文卷次 vs F2 附錄二同案卷次。"""
import re
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
F1=(ROOT/"原稿/起心動念：四分律的心智顯微鏡與唯識解剖.txt").read_text(encoding="utf-8").split("\n")
F2=(ROOT/"原稿/如法推尋：僧伽憲政、法權審理與修復正義.txt").read_text(encoding="utf-8").split("\n")
def vols(s):
    return re.findall(r"卷\s*(第?[一二三四五六七八九十百]+|\d+)",s)
f1={}
cur=None
for i,l in enumerate(F1):
    m=re.match(r"#### 【案卷\s*(\d+)",l)
    if m: cur=m.group(1); continue
    if cur and l.startswith("> ——") and "卷" in l:
        v=vols(l)
        if v: f1.setdefault(cur,v)
        cur=None
f2={}
for l in F2:
    if not l.startswith("| **〔案例"): continue
    cells=[c.strip() for c in l.strip("|").split("|")]
    if len(cells)<3: continue
    m=re.search(r"案例\s*(\d+)",cells[0])
    if not m: continue
    v=vols(cells[1])
    if v: f2[m.group(1)]=v
print("F1卡",len(f1),"F2案",len(f2))
diff=[]
for k in sorted(set(f1)&set(f2),key=int):
    a=set(f1[k]); b=set(f2[k])
    if a!=b: diff.append((k,f1[k],f2[k]))
print("卷次不合",len(diff))
for x in diff: print("  案%s F1=%s F2=%s"%x)
