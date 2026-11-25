# -*- coding: utf-8 -*-
"""第 186 輪・L3922 敘事混樁補刀（--go 閘）。

厭患樁律作「即與非藥令命過」；「不宜食用的有害飲食」屬貪利樁之「非所應食」，
不可留在厭患樁之敘事。改用原檔實語，行數與 CRLF 不變。
用法：python -X utf8 _work/fix186e.py [--go]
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
old = u"暗中給予病僧不宜食用的有害飲食，導致其迅速死亡"
new = CS.Q(u"即與非藥令命過")
new = u"暗中" + new
assert T.count(old) == 1 and L[3921].count(old) == 1
L[3921] = L[3921].replace(old, new, 1)
T2 = NL.join(L)
assert old not in T2 and new in T2
assert len(L) == 6848 and T2.count(chr(13)) == T2.count(chr(10)) == 6847
print(u"L3922｜%s → %s" % (old, new))
if not GO:
    print(u"\n[乾跑] 未寫檔。加 --go 落刀。")
    sys.exit(0)
bak = HP.bakpath(u"r186e")
io.open(bak, "wb").write(raw)
io.open(HP.SRC, "wb").write(T2.encode("utf-8"))
rb = io.open(HP.SRC, "rb").read()
assert rb == T2.encode("utf-8")
print(u"\n落刀成｜%d→%d B・sha %s→%s" % (
    len(raw), len(rb), hashlib.sha256(raw).hexdigest()[:12], hashlib.sha256(rb).hexdigest()[:12]))
print(u"備份 %s" % bak)
