# -*- coding: utf-8 -*-
"""第 141 輪記帳二：索引之數字加千分位・七檢之歸屬寫明屬 140 版（形制歸一）。"""
import io
import os
import sys

sys.path.insert(0, u"_work")
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
import _simpmap as SM
import _simpdict as SD

MAP = dict(SD.MAP)
MAP.update(SM.MAP)
IDX = os.path.expanduser(
    u"~/.qoder/projects/C--Users-lionc-OneDrive-----------------/memory/MEMORY.md")
CUTS = [
    (u"**第 141 輪止：6616 行・836074 B・sha `ead55fc8d9ed`・兩式 241 頁（21 章・125 案；印面仍 140 版）・29 尺綠・積輪 1（hlgrid 陳印鑑）",
     u"**第 141 輪止：6,616 行・836,074 B・sha `ead55fc8d9ed`・21 章・125 案・兩式 241 頁（140 版出，七檢俱中；印面即 140 版）・29 尺綠・積輪 1（hlgrid 陳印鑑）"),
]
t = io.open(IDX, encoding="utf-8").read()
bad = []
for a, b in CUTS:
    b = u"".join(MAP[c] if c in MAP else c for c in b)
    print(u"錨｜命中 %d｜%s" % (t.count(a), a[:30]))
    if t.count(a) != 1:
        bad.append(a[:20])
if bad:
    print(u"停｜%s" % bad)
    sys.exit(1)
print(u"校目｜俱中%s" % (u"（乾跑）" if u"--go" not in sys.argv else u""))
if u"--go" in sys.argv:
    for a, b in CUTS:
        t = t.replace(a, b, 1)
    io.open(IDX, "w", encoding="utf-8", newline="\n").write(t)
    r = io.open(IDX, encoding="utf-8").read()
    i = r.find(u"第 141 輪止")
    print(u"覆讀｜%s" % r[i:i + 150])
