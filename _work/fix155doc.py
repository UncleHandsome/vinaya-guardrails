# -*- coding: utf-8 -*-
"""155・scicbk 頭注之戊目登記（行錨插入・印命中數・簡形自掃）。"""
import io
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, u"_work"))
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
import _simpdict as SD
try:
    import _simpmap as SM
except Exception:
    SM = None
MAP = dict(SD.MAP)
if SM is not None:
    MAP.update(SM.MAP)

P = os.path.join(ROOT, u"_work", u"scicbk.py")
raw = io.open(P, encoding="utf-8").read()
L = raw.split(u"\n")
CR = chr(13) + chr(10)
if u"\r" in raw:
    L = raw.split(CR)
    SEP = CR
else:
    SEP = u"\n"

ADD = [u"      戊・凡例自舉『全書 0 見』之形——第 155 輪併入：其句本身即含所舉之形，",
       u"          故計數須除陳稱之行；形自句中『』取（不另抄名單），本行外見數不為 0 者紅並點名。"]

i1 = [i for i, l in enumerate(L) if u"其比對之業未作" in l]
i2 = [i for i, l in enumerate(L) if l.strip() == u"②關鍵之稱須真在該句。"]
i3 = [i for i, l in enumerate(L) if l.startswith(u"負測：植四桩")]
print(u"錨｜%s %s %s（各宜 1）" % (i1, i2, i3))
assert len(i1) == 1 and len(i2) == 1 and len(i3) == 1
L[i2[0]] = u"    ②關鍵之稱須真在該句。戊每一枚須本行外 0 見，否則紅並點名其形。"
L[i3[0]] = (u"負測：植四桩——甲：無自限者須逮・帶自限者須放；丁：無邊者須逮・已限者須放；"
            u"戊另植一行稱『研究顯示』全書 0 見（此形今實在凡例），須逮。")
L[i1[0] + 1:i1[0] + 1] = ADD
out = SEP.join(L)
bad = [u"U+%04X %s" % (ord(c), c) for c in sorted({x for x in u"".join(ADD) if x in MAP})]
print(u"自掃｜新句簡形 %d 枚｜%s" % (len(bad), u"・".join(bad) or u"無"))
assert not bad
io.open(P, "wb").write(out.encode("utf-8"))
print(u"寫入｜%s｜%d 行→%d 行" % (os.path.basename(P), len(raw.split(SEP)), len(L)))
assert io.open(P, encoding="utf-8").read().replace(CR, u"\n") == out.replace(CR, u"\n")
