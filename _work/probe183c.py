# -*- coding: utf-8 -*-
"""第 183 輪·丙探：三案之精確定位（草覆地之糞穢・蒜之藥性・五百尼之王妃）。

前兩探之窗或過寬（犍度段標稀疏）或錨錯位（『五百比丘尼』落在夏安居段），
本探改以「該宣稱所引之句」為錨，取其±900 字窗，並全庫掃寬軸之落點與其所屬段。
唯讀，不動正本。
"""
import io
import os
import re
import sys

_R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, _R)
sys.path.insert(1, os.path.join(_R, "_work"))
import hulan_path as HP
from corpslice import slice_raw

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
OUT = []


def p(s=u""):
    OUT.append(s)
    print(s)


CORP = {}
for f in sorted(os.listdir(os.path.join(_R, u"原文"))):
    if f.endswith(u".txt"):
        CORP[f] = re.sub(u"\\s*", u"", io.open(os.path.join(_R, u"原文", f),
                                              encoding="utf-8-sig", errors="replace").read())


def wide(k, win=900, axes=()):
    p(u"── 錨『%s』" % k)
    n = 0
    for f, t in CORP.items():
        for m in re.finditer(re.escape(k), t):
            n += 1
            i = m.start()
            p(u"   %s @%d" % (f, i))
            p(u"   窗：%s" % t[max(0, i - win):i + win])
            for a in axes:
                hits = [mm.start() for mm in re.finditer(re.escape(a), t[max(0, i - win):i + win + len(k)])]
                p(u"     軸『%s』%d 見 %s" % (a, len(hits), hits[:8]))
            p()
    if n == 0:
        p(u"   全庫 0 見")
    p(u"   共 %d 見" % n)
    p()


p(u"═══ 甲・草覆地：四分有無『糞穢』之喻 ═══")
wide(u"云何草覆地", 700, (u"糞", u"穢", u"臭", u"草"))
wide(u"猶如草覆", 700, (u"糞", u"穢", u"臭"))
p(u"全庫『草覆』之落點與其所近之糞／穢／臭：")
for f, t in CORP.items():
    for m in re.finditer(u"草覆", t):
        i = m.start()
        w = t[max(0, i - 1500):i + 1500]
        near = {a: w.count(a) for a in (u"糞", u"穢", u"臭") if a in w}
        p(u"   %s @%d｜±1500 內 %s" % (f, i, near if near else u"三軸俱 0"))
p()

p(u"═══ 乙・蒜：開緣之藥語（全段之宣稱須否收窄）═══")
wide(u"若比丘尼噉蒜者", 1500, (u"藥", u"病", u"差", u"瘡"))
p(u"回切『若餘藥所不治，唯須服蒜差聽服』：%s" % (slice_raw(u"若餘藥所不治，唯須服蒜差聽服"),))
p(u"回切『或有如是病，以餅裹蒜食』：%s" % (slice_raw(u"或有如是病，以餅裹蒜食"),))
p()

p(u"═══ 丙・五百尼之名單：有無王妃／公主之記 ═══")
for k in (u"大愛道為首", u"五百比丘尼，大愛道", u"王妃", u"公主", u"王女"):
    hits = [(f, m.start()) for f, t in CORP.items() for m in re.finditer(re.escape(k), t)]
    p(u"『%s』全庫 %d 見 %s" % (k, len(hits), hits[:10]))
wide(u"大愛道為首", 1200, (u"妃", u"公主", u"王女", u"夫人", u"剎利", u"釋種"))
p(u"── 全庫『五百比丘尼』之落點（判前探之錨是否錯位）")
for f, t in CORP.items():
    for m in re.finditer(u"五百比丘尼", t):
        i = m.start()
        p(u"   %s @%d｜%s" % (f, i, t[max(0, i - 70):i + 90]))
p()

io.open(os.path.join(_R, u"_work", u"_p183c.txt"), "w", encoding="utf-8", newline="\n").write(u"\n".join(OUT))
p(u"[寫出 _work/_p183c.txt・%d 字]" % len(u"\n".join(OUT)))