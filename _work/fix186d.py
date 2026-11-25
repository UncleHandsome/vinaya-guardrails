# -*- coding: utf-8 -*-
"""第 186 輪・L3919 內層閉合引號補刀（--go 閘）。

corpslice.Q(tail=True) 只吞句末標點，不吞其後之閉引號；本刀從原檔確認下一字為 U+300D 後一併回切。
用法：python -X utf8 _work/fix186d.py [--go]
"""
import hashlib
import io
import os
import sys

_R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
for _p in (_R, os.path.join(_R, "_work")):
    if _p not in sys.path:
        sys.path.insert(0, _p)
import hulan_path as HP
import corpslice as CS

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
GO = u"--go" in sys.argv
NL = chr(13) + chr(10)
raw = io.open(HP.SRC, "rb").read()
T = raw.decode("utf-8")
L = T.split(NL)
assert len(L) == 6848 and T.count(chr(13)) == T.count(chr(10)) == 6847

needle = u"瞻病者厭患，即與非藥令命過。疑，佛問言：汝以何心？答言：殺心。佛言：波羅夷"
f, seg = CS.slice_raw(needle, True)
txt = next(t for ff, t, _n, _m in CS.FILES if ff == f)
i = txt.find(seg)
assert i >= 0 and txt[i + len(seg)] == u"」", u"原檔下一字非閉引號"
closed = seg + u"」"
q3919b = closed.replace(u"「", u"『").replace(u"」", u"』")
old = u"佛言：『波羅夷。」**（受戒犍度）"
new = u"佛言：『波羅夷。』」**（受戒犍度）"
assert L[3918].count(old) == 1 and T.count(old) == 1
L[3918] = L[3918].replace(old, new, 1)
assert q3919b in L[3918]
T2 = NL.join(L)
assert L[3918].count(u"『") == L[3918].count(u"』") == 3
assert len(L) == 6848 and T2.count(chr(13)) == T2.count(chr(10)) == 6847
print(u"L3919｜補 U+3009 閉合號｜原檔 %s 下一字 U+300D" % f)
print(u"新：%s" % L[3918])
if not GO:
    print(u"\n[乾跑] 未寫檔。加 --go 落刀。")
    sys.exit(0)
bak = HP.bakpath(u"r186d")
io.open(bak, "wb").write(raw)
io.open(HP.SRC, "wb").write(T2.encode("utf-8"))
rb = io.open(HP.SRC, "rb").read()
assert rb == T2.encode("utf-8")
print(u"\n落刀成｜%d→%d B・sha %s→%s" % (
    len(raw), len(rb), hashlib.sha256(raw).hexdigest()[:12], hashlib.sha256(rb).hexdigest()[:12]))
print(u"備份 %s" % bak)
