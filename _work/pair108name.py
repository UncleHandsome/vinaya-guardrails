# -*- coding: utf-8 -*-
"""兩冊同案名對合（只報不改）：F1 案卷卡題 vs F2 附錄二案例名。"""
import re
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
F1=(ROOT/"原稿/起心動念：四分律的心智顯微鏡與唯識解剖.txt").read_text(encoding="utf-8").split("\n")
F2=(ROOT/"原稿/如法推尋：僧伽憲政、法權審理與修復正義.txt").read_text(encoding="utf-8").split("\n")
f1={}
for l in F1:
    m=re.match(r"#### 【案卷\s*(\d+)】([^：\n]*)",l)
    if m: f1[m.group(1)]=m.group(2).strip()
f2={}
for l in F2:
    if not l.startswith("| **〔案例"): continue
    c=[x.strip() for x in l.strip("|").split("|")]
    m=re.search(r"案例\s*(\d+)〕([^|]*)",c[0])
    if m: f2[m.group(1)]=re.sub(r"\*","",m.group(2)).strip()
print("F1",len(f1),"F2",len(f2))
diff=[]
for k in sorted(set(f1)&set(f2),key=int):
    a,b=f1[k],f2[k]
    if a==b: continue
    if a in b or b in a: continue
    diff.append((k,a,b))
print("名稱差異",len(diff))
for x in diff: print("  案%s｜F1：%s｜F2：%s"%x)
