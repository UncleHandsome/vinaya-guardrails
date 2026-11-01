# -*- coding: utf-8 -*-
"""第 135 輪・K4（小磨）：『只1 見』之阿拉伯數字改回『只此一見』（同段已有漢字式，兩式相雜非體例）。"""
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

A = u"『欲說戒者當如此說』全六十卷只1 見"
B = u"『欲說戒者當如此說』全六十卷只此一見"
raw = io.open(HP.SRC, "rb").read()
txt = raw.decode("utf-8-sig").replace("\r\n", "\n")
print(u"錨命中｜%d" % txt.count(A))
assert txt.count(A) == 1
assert not [c for c in B if c in MAP] and B.count(u"\u30fb") == 0
if u"--go" in sys.argv:
    t2 = txt.replace(A, B, 1)
    assert A not in t2 and t2.count(B) == 1
    out = t2.replace("\n", "\r\n").encode("utf-8")
    io.open(HP.bakpath(u"r135c"), "wb").write(raw)
    io.open(HP.SRC, "wb").write(out)
    r = io.open(HP.SRC, "rb").read()
    assert r == out and r.count(b"\r\n") == raw.count(b"\r\n")
    back = r.decode("utf-8-sig").replace("\r\n", "\n").split("\n")
    ln = next(k + 1 for k, s in enumerate(back) if B in s)
    print(u"落刀｜L%d｜行 unchanged %d" % (ln, r.count(b"\r\n")))
    print(u"覆讀｜…%s…" % back[ln - 1].strip()[40:200])
else:
    print(u"乾跑｜未落刀")
