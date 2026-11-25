# -*- coding: utf-8 -*-
"""第 186 輪・L1463 同型混拼補刀（--go 閘）。

外層評語中之引文不屬 probe186a 的逐字管轄，故由 verify186 的「舊混拼形全檔 0」另守。
律形自 corpslice 回切；行數與 CRLF 不變。
用法：python -X utf8 _work/fix186c.py [--go]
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
old = u"瞻病者厭患，與非所應食令斷命"
new = CS.Q(u"瞻病者厭患，即與非藥令命過")
assert T.count(old) == 1, u"舊形須恰一見（L3919 已修，今應僅 L1463）"
assert L[1462].count(old) == 1
L[1462] = L[1462].replace(old, new, 1)
T2 = NL.join(L)
assert T2.count(old) == 0 and T2.count(new) >= 2
assert len(L) == 6848 and T2.count(chr(13)) == T2.count(chr(10)) == 6847
print(u"L1463｜%s → %s" % (old, new))
print(u"行數 %d｜CRLF %d" % (len(L), T2.count(NL)))
if not GO:
    print(u"\n[乾跑] 未寫檔。加 --go 落刀。")
    sys.exit(0)
bak = HP.bakpath(u"r186c")
io.open(bak, "wb").write(raw)
io.open(HP.SRC, "wb").write(T2.encode("utf-8"))
rb = io.open(HP.SRC, "rb").read()
assert rb == T2.encode("utf-8")
print(u"\n落刀成｜%d→%d B・sha %s→%s" % (
    len(raw), len(rb), hashlib.sha256(raw).hexdigest()[:12], hashlib.sha256(rb).hexdigest()[:12]))
print(u"備份 %s" % bak)
