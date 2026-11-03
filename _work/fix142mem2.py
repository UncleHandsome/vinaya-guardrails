# -*- coding: utf-8 -*-
"""第 142 輪記帳二：索引之千分位・鏡像之塊數（22→23，由 wufenchk 實報取形）。"""
import io
import os
import re
import sys

sys.path.insert(0, u"_work")
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
import _simpmap as SM
import _simpdict as SD

MAP = dict(SD.MAP)
MAP.update(SM.MAP)
IDX = os.path.expanduser(u"~/.qoder/projects/C--Users-lionc-OneDrive-----------------/memory/MEMORY.md")
CUTS = [
    (u"**第 142 輪止：6630 行・838879 B・sha `48493fced1d6`",
     u"**第 142 輪止：6,630 行・838,879 B・sha `48493fced1d6`"),
    (u"鏡像 22 塊（俱已通讀・收於第十一線表）",
     u"鏡像 23 塊（前 22 俱已通讀・收於第十一線表；第 23 塊『七百集法』第 142 輪新立）"),
]
t = io.open(IDX, encoding="utf-8").read()
import subprocess
out = subprocess.run([sys.executable, "-X", "utf8", os.path.join(u"_work", u"wufenchk.py")],
                     capture_output=True, text=True, encoding="utf-8", errors="replace",
                     cwd=os.path.dirname(os.path.dirname(os.path.abspath(u"_work/x.py"))))
m = re.search(u"化地部鏡像：(\\d+) 塊", out.stdout or u"")
n = int(m.group(1)) if m else -1
bad = []
for a, b in CUTS:
    b = u"".join(MAP[c] if c in MAP else c for c in b)
    print(u"錨｜命中 %d｜%s" % (t.count(a), a[:34]))
    if t.count(a) != 1:
        bad.append(a[:20])
print(u"鏡像實數｜wufenchk 子目報 %d 塊（取形於器，不取記憶）" % n)
if n != 23:
    bad.append((u"鏡像塊數與索引之約不合", n))
if bad:
    print(u"停｜%s" % bad)
    sys.exit(1)
print(u"校目｜俱中%s" % (u"（乾跑）" if u"--go" not in sys.argv else u""))
if u"--go" in sys.argv:
    for a, b in CUTS:
        t = t.replace(a, b, 1)
    io.open(IDX, "w", encoding="utf-8", newline="\n").write(t)
    r = io.open(IDX, encoding="utf-8").read()
    i0 = r.find(u"第 142 輪止")
    print(u"覆讀｜%s" % r[i0:i0 + 96])
