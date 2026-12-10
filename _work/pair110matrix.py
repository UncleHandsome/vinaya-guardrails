# -*- coding: utf-8 -*-
"""附錄一矩陣案號 ⇔ 附錄二 102 案（只報不改）。"""
import re
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
L=(ROOT/"原稿/如法推尋：僧伽憲政、法權審理與修復正義.txt").read_text(encoding="utf-8").split("\n")
def idx(pat):
    for i,l in enumerate(L):
        if pat in l: return i
    return None
a=idx("## 附錄一"); b=idx("## 附錄二")
print("區段",a,b)
seg="\n".join(L[a:b])
m=set(re.findall(r"案例\s*(\d+)",seg))
apx=set()
for l in L:
    if l.startswith("| **〔案例"):
        mm=re.search(r"案例\s*(\d+)",l)
        if mm: apx.add(mm.group(1))
print("矩陣案號",len(m),"附錄二",len(apx))
print("矩陣有而附錄二無",sorted(m-apx,key=int))
print("附錄二有而矩陣無",sorted(apx-m,key=int))
