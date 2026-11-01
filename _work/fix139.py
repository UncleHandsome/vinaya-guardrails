# -*- coding: utf-8 -*-
"""第 139 輪・K6/K7：兩枚弱證之書中自註（義同字異・附比端原句）。

逐字之文不重打：比端原句自 `canonseg.formulas` 之實句切出（去『若比丘』頭・去『尼薩耆波逸提』尾），
再 assert 其 norm 連寫見於語料——方入「」＋粗體之款①式樣。
自校四目同前：逐字・U+30FB・簡形・指針（本章之條號不動，指針未增）。
"""
import io
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
import hulan_path as HP
import _tk
import canonseg
import _simpmap as SM
import _simpdict as SD
MAP = dict(SD.MAP)
MAP.update(SM.MAP)

FT = dict(canonseg.formulas(u"甲三十捨墮之篇"))


def src_phrase(k, pick):
    """自語料實句取本條之戒相（不重打）：FORM 放寬後一句可能自更早之『若』起（如『若不知者不犯…』），
       故退取『最後一個若比丘/若比丘尼』為起點，再戒『尼薩耆波逸提』為終點。"""
    for s in FT[k]:
        if pick in s:
            i = max(s.rfind(u"若比丘尼"), s.rfind(u"若比丘"))
            assert i >= 0, u"無若比丘頭：%s" % s[:40]
            t = s[i:]
            head = len(u"若比丘尼") if t.startswith(u"若比丘尼") else len(u"若比丘")
            out = t[head:].replace(u"尼薩耆波逸提", u"")
            assert pick in out, u"取句不含所拾：%s / %s" % (pick, out[:30])
            return out
    raise AssertionError(u"語料無含『%s』之式（比%d 條）" % (pick, k))


P18 = src_phrase(18, u"自手捉金銀")
P30 = src_phrase(30, u"知是僧物")
print(u"語料取句｜比18『%s』(%d 字)｜比30『%s』(%d 字)" % (P18, len(P18), P30, len(P30)))
assert _tk.norm(P18) in _tk.norm(_tk.VINAYA) and _tk.norm(P30) in _tk.norm(_tk.VINAYA)

CUTS = [
    (u"K6・金銀條自註",
     u"——同甲部第18條，見第七章案例十二；「**若口可受**」四字是授權的最短形式。",
     u"——同甲部第18條，見第七章案例十二；「**若口可受**」四字是授權的最短形式；"
     u"比端作**「" + P18 + u"」**，義同字異。"),
    (u"K7・僧物條自註",
     u"十、「**若比丘尼，知物向僧，自求入己，尼薩耆波逸提。**」——同甲部第30條，見第七章案例十八。",
     u"十、「**若比丘尼，知物向僧，自求入己，尼薩耆波逸提。**」——同甲部第30條，見第七章案例十八；"
     u"比端作**「" + P30 + u"」**，亦義同字異。"),
]
raw = io.open(HP.SRC, "rb").read()
txt = raw.decode("utf-8-sig").replace("\r\n", "\n")
bad = []
for who, a, b in CUTS:
    n = txt.count(a)
    print(u"%-12s｜錨命中 %d｜段長 %d→%d" % (who, n, len(a), len(b)))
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
        assert a not in t2 and t2.count(b) == 1
    out = t2.replace("\n", "\r\n").encode("utf-8")
    io.open(HP.bakpath(u"r139"), "wb").write(raw)
    io.open(HP.SRC, "wb").write(out)
    r = io.open(HP.SRC, "rb").read()
    assert r == out and r.count(b"\r\n") == raw.count(b"\r\n"), u"復讀不合"
    back = r.decode("utf-8-sig").replace("\r\n", "\n").split("\n")
    print(u"落刀｜行 unchanged %d・位元組 %d→%d" % (r.count(b"\r\n"), len(raw), len(r)))
    for _w, a, b in CUTS:
        ln = next(k + 1 for k, s in enumerate(back) if b[30:52] in s)
        i = back[ln - 1].find(b[30:52])
        print(u"   L%-5d …%s…" % (ln, back[ln - 1][max(0, i - 40):i + 70]))
