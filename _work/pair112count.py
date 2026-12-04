# -*- coding: utf-8 -*-
"""附錄一各軸／各階「共 N 案」宣稱 vs 實際列舉案號（只報不改）。"""
import re
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
L=(ROOT/"如法推尋：僧伽憲政、法權審理與修復正義.txt").read_text(encoding="utf-8").splitlines()
CN={c:i for i,c in enumerate("一二三四五六七八九",1)}
def cn2i(s):
    s=s.strip()
    if s.isdigit(): return int(s)
    if s=="十": return 10
    if s.startswith("十"): return 10+CN.get(s[1:],0)
    if "十" in s:
        a,b=s.split("十",1); return CN.get(a,0)*10+(CN.get(b,0) if b else 0)
    return CN.get(s)
a0=next(i for i,l in enumerate(L) if l.startswith("## 附錄一"))
a1=next(i for i,l in enumerate(L[a0+1:],a0+1) if l.startswith("## 附錄二"))
region=L[a0+1:a1]
idx=[i for i,l in enumerate(region) if re.search(r"共\s*[0-9一二三四五六七八九十]+\s*案",l)]
print("宣稱行",len(idx))
bad=[]
for n,i in enumerate(idx):
    end=len(region)
    for j in range(i+1,len(region)):
        l=region[j]
        if (re.match(r"^#{1,6}\s",l) or l.startswith("---") or
                re.search(r"共\s*[0-9一二三四五六七八九十]+\s*案",l)):
            end=j
            break
    seg="\n".join(region[i:end])
    decl=cn2i(re.search(r"共\s*([0-9一二三四五六七八九十]+)\s*案",region[i]).group(1))
    ids=re.findall(r"(?:案例\s*|〔)(\d+)",seg)
    uniq=sorted(set(ids),key=int)
    label=re.sub(r"^[#*\s]+","",region[i])[:34]
    if len(uniq)!=decl:
        bad.append((a0+i+2,label,decl,len(ids),len(uniq),uniq[:40]))
print("不合",len(bad))
for ln,label,decl,tot,uniq,lst in bad:
    print("  L%d %s｜宣%d 實列%d 去重%d"%(ln,label,decl,tot,uniq))
    print("      ",lst)
