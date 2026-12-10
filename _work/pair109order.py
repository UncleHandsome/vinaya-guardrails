# -*- coding: utf-8 -*-
"""篇聚內『條號→卷次』單調核（只報不改）：同一篇聚，條號增而卷次不應減。"""
import re
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
F2=(ROOT/"原稿/如法推尋：僧伽憲政、法權審理與修復正義.txt").read_text(encoding="utf-8").split("\n")
CN={c:i for i,c in enumerate("一二三四五六七八九",1)}
def cn2i(s):
    s=s.replace("第","").strip()
    if s.isdigit(): return int(s)
    if s=="十": return 10
    if s.startswith("十"): return 10+CN.get(s[1:],0)
    if "十" in s:
        a,b=s.split("十",1); return CN.get(a,0)*10+(CN.get(b,0) if b else 0)
    return CN.get(s)
rows=[]
for l in F2:
    if not l.startswith("| **〔案例"): continue
    c=[x.strip() for x in l.strip("|").split("|")]
    if len(c)<3: continue
    m=re.search(r"卷\s*(第?[一二三四五六七八九十百]+|\d+)",c[1])
    n=re.search(r"第\s*([一二三四五六七八九十百]+|\d+)\s*條",c[1])
    if not m or not n: continue
    vol=cn2i(m.group(1)); num=cn2i(n.group(1))
    if not vol or not num: continue
    # 篇聚名：取「·」後、「第」前
    seg=c[1]
    pm=re.search(r"[·・]\s*([^·・]*?)(?:法)?第",seg)
    fam=pm.group(1).strip() if pm else "?"
    fam=re.sub(r"卷.*","",fam)[:12]
    rows.append((fam,num,vol,c[0][:22]))
from collections import defaultdict
g=defaultdict(list)
for fam,num,vol,name in rows: g[fam].append((num,vol,name))
bad=[]
for fam,items in g.items():
    items.sort()
    for i in range(1,len(items)):
        if items[i][1] < items[i-1][1]:
            bad.append((fam,items[i-1],items[i]))
print("分組",len(g),"項",len(rows),"逆序",len(bad))
for fam,a,b in bad: print("  %s：第%d條卷%d（%s）→ 第%d條卷%d（%s）"%(fam,a[0],a[1],a[2],b[0],b[1],b[2]))
