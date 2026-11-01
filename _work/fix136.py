# -*- coding: utf-8 -*-
"""第 136 輪・K5：篇名歸名——計數宣稱所指之篇，須與窗表（canonseg）同名，且以兩端篇題自定界。

紅之來由：occchk 立後即點名三枚——『尼戒本』非窗表之名（宣稱不可複查）・『凡13 見』以全局對得 163。
治：把『尼戒本捨墮一篇』改稱『尼三十捨墮之篇』，並标其界（自『三十捨墮法』至『一百七十八單提法』）。
"""
import io
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
import hulan_path as HP
import _simpmap as SM
import _simpdict as SD
MAP = dict(SD.MAP)
MAP.update(SM.MAP)

CUTS = [
    (u"K5a・只一見之篇名",
     u"（此語於尼戒本全段只此一見，餘皆作『當如是說』）",
     u"（此語於尼三十捨墮之篇只此一見，餘皆作『當如是說』）"),
    (u"K5b・計數之篇名與界",
     u"（本地語料之計）尼戒本捨墮一篇之中，",
     u"（本地語料之計）尼三十捨墮之篇——自『三十捨墮法』起、至『一百七十八單提法』止——之中，"),
]
raw = io.open(HP.SRC, "rb").read()
txt = raw.decode("utf-8-sig").replace("\r\n", "\n")
bad = []
for who, a, b in CUTS:
    n = txt.count(a)
    print(u"%-14s｜錨命中 %d｜段長 %d→%d" % (who, n, len(a), len(b)))
    if n != 1:
        bad.append((who, n))
NEW = u"".join(b for _w, _a, b in CUTS)
dots = NEW.count(u"\u30fb")
simp = sorted({c for c in NEW if c in MAP})
print(u"禁形｜U+30FB %d・簡形 %d 枚：%s" % (dots, len(simp), u"".join(simp) or u"無"))
if dots or simp:
    bad.append((u"字形", u"%d/%d" % (dots, len(simp))))
if bad:
    print(u"校目｜病：%s，停刀" % bad)
    sys.exit(1)
print(u"校目｜俱中%s" % (u"（乾跑）" if u"--go" not in sys.argv else u""))
if u"--go" in sys.argv:
    t2 = txt
    for _w, a, b in CUTS:
        t2 = t2.replace(a, b, 1)
    for _w, a, b in CUTS:
        assert a not in t2 and t2.count(b) == 1, u"未淨或不唯一：%s" % a[:14]
    out = t2.replace("\n", "\r\n").encode("utf-8")
    io.open(HP.bakpath(u"r136"), "wb").write(raw)
    io.open(HP.SRC, "wb").write(out)
    r = io.open(HP.SRC, "rb").read()
    assert r == out and r.count(b"\r\n") == raw.count(b"\r\n")
    back = r.decode("utf-8-sig").replace("\r\n", "\n").split("\n")
    print(u"落刀｜行 unchanged %d・位元組 %d→%d" % (r.count(b"\r\n"), len(raw), len(r)))
    for _w, a, b in CUTS:
        ln = next(k + 1 for k, s in enumerate(back) if b[:16] in s)
        print(u"   L%-5d …%s…" % (ln, back[ln - 1].strip()[max(0, back[ln - 1].find(b[:10]) - 20):
                                              back[ln - 1].find(b[:10]) + 90]))
