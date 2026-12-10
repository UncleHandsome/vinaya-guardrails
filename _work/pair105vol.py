# -*- coding: utf-8 -*-
"""卷次粗核（只報不改）：以引文首 16 字在本地六十卷分段檔定位，
   取所在檔之卷範圍，與標注卷次比對；標注不在該範圍者報『越段』。"""
import re, unicodedata
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
SRC=Path("C:/Users/lionc/OneDrive/桌面/XW/律本/01_原文/四分律")
def norm(s):
    s=unicodedata.normalize("NFKC",s); return re.sub(r"[^\u4e00-\u9fff]","",s)
files=[]
for p in sorted(SRC.glob("*.txt")):
    m=re.match(r"(\d+)-(\d+)",p.name)
    files.append((int(m.group(1)),int(m.group(2)),norm(p.read_text(encoding="utf-8")),p.name))
CN={"一":1,"二":2,"三":3,"四":4,"五":5,"六":6,"七":7,"八":8,"九":9,"十":10,"十一":11,"十二":12,"十三":13,"十四":14,"十五":15,"十六":16,"十七":17,"十八":18,"十九":19,"二十":20,"二十一":21,"二十二":22,"二十三":23,"二十四":24,"二十五":25,"二十六":26,"二十七":27,"二十八":28,"二十九":29,"三十":30,"三十一":31,"三十二":32,"三十三":33,"三十四":34,"三十五":35,"三十六":36,"三十七":37,"三十八":38,"三十九":39,"四十":40,"四十一":41,"四十二":42,"四十三":43,"四十四":44,"四十五":45,"四十六":46,"四十七":47,"四十八":48,"四十九":49,"五十":50,"五十一":51,"五十二":52,"五十三":53,"五十四":54,"五十五":55,"五十六":56,"五十七":57,"五十八":58,"五十九":59,"六十":60}
def cn2i(s):
    s=s.strip().replace("第","").replace("卷","")
    if s.isdigit(): return int(s)
    return CN.get(s)
def locate(q):
    qn=norm(q)
    for n in (16,14,12):
        for i in range(0,max(1,len(qn)-n+1)):
            w=qn[i:i+n]
            if len(w)<n: break
            for a,b,txt,name in files:
                if w in txt: return a,b,name,w
    return None
F2=(ROOT/"原稿/如法推尋：僧伽憲政、法權審理與修復正義.txt").read_text(encoding="utf-8")
rows=[(i+1,l) for i,l in enumerate(F2.split("\n")) if l.startswith("| **〔案例")]
bad=[]
for ln,l in rows:
    cells=[c.strip() for c in l.strip("|").split("|")]
    if len(cells)<3: continue
    m=re.search(r"卷\s*([一二三四五六七八九十百]+|\d+)",cells[1])
    if not m: continue
    vol=cn2i(m.group(1))
    if not vol: continue
    loc=locate(cells[2])
    if not loc: continue
    a,b,name,w=loc
    if not (a<=vol<=b): bad.append((ln,cells[0][:26],vol,a,b,name,w))
print("越段",len(bad))
for x in bad: print("  L%d %s 標卷%d 實段%d-%d %s | %s"%x)
