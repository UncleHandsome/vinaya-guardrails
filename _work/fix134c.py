# -*- coding: utf-8 -*-
"""第 134 輪・K7：凡例立『喻之兩家』之約（K1／K3／K4／K6 之刀由此約而出，亦由此約而受校）。"""
import io
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
import hulan_path as HP
import _tk
import _simpmap as SM
import _simpdict as SD
MAP = dict(SD.MAP)
MAP.update(SM.MAP)

ANCHOR = u"**（部派對照兩式）"
D7 = chr(0xB7)          # 中隔號之正形（書中之約：U+00B7；U+30FB 為日式中黑，第四犯今由自校擋下）
NEW = (u"**（喻之兩家）** 律中之喻，以款①之式樣出之，其文須連寫見於語料；本書自設之喻，"
       u"必以『本書設喻』『今譯其意』自稱，不掛在宣讀" + D7 + u"宣告" + D7 + u"譏嫌之口上。二者之分，全在這一辭自稱——"
       u"自稱者有尺校之，未自稱而掛典據者，尺即點名。\n\n")

raw = io.open(HP.SRC, "rb").read()
txt = raw.decode("utf-8-sig").replace("\r\n", "\n")
idx = txt.find(ANCHOR)
assert txt.count(ANCHOR) == 1, u"錨不唯一：%d" % txt.count(ANCHOR)
assert u"喻之兩家" not in txt, u"已立過"
line_no = txt[:idx].count("\n") + 1
print(u"錨｜L%d（插入於此行之上）" % line_no)
dots = NEW.count(u"\u30fb")
simp = sorted({c for c in NEW if c in MAP})
print(u"禁形｜U+30FB %d・簡形 %d 枚：%s" % (dots, len(simp), u"".join(simp) or u"無"))
print(u"段長｜新段 %d 字（宜 ≤320）" % len(NEW))
assert not dots and not simp, u"字形有病，停刀"
if u"--go" in sys.argv:
    t2 = txt[:idx] + NEW + txt[idx:]
    out = t2.replace("\n", "\r\n").encode("utf-8")
    io.open(HP.bakpath(u"r134c"), "wb").write(raw)
    io.open(HP.SRC, "wb").write(out)
    r = io.open(HP.SRC, "rb").read()
    assert r == out
    back = r.decode("utf-8-sig").replace("\r\n", "\n").split("\n")
    ln = next(k + 1 for k, s in enumerate(back) if u"喻之兩家" in s)
    print(u"落刀｜L%d｜行 %d→%d（+%d）・位元組 %d→%d" % (
        ln, raw.count(b"\r\n"), r.count(b"\r\n"), r.count(b"\r\n") - raw.count(b"\r\n"), len(raw), len(r)))
    print(u"覆讀｜%s" % back[ln - 1])
else:
    print(u"乾跑｜未落刀")
