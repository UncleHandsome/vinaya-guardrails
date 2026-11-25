# -*- coding: utf-8 -*-
"""第 188 輪・鏡像三枚錯部引號歸位（--go 閘）。

L2963／L4222 三段皆四分源文，卻用鏡像預留給五分之「」；改為『』，文字不動。
用法：python -X utf8 _work/fix188a.py [--go]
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
import _tk

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
GO = u"--go" in sys.argv
NL = chr(13) + chr(10)
PAIRS = [
    (2963, u"《四分律》以捨墮第三十「斷僧物而自入己」",
     u"《四分律》以捨墮第三十『斷僧物而自入己』", u"斷僧物而自入己"),
    (4222, u"本律作「腋已下、膝已上」", u"本律作『腋已下、膝已上』", u"腋已下、膝已上"),
    (4222, u"本律云「犯此八事故」", u"本律云『犯此八事故』", u"犯此八事故"),
]
raw = io.open(HP.SRC, "rb").read()
T = raw.decode("utf-8")
L = T.split(NL)
assert len(L) == 6848 and T.count(chr(13)) == T.count(chr(10)) == 6847
print(u"== 三引號歸位乾跑 ==")
for n, old, new, q in PAIRS:
    assert _tk.norm(q) in _tk.VINAYA, u"四分查無：%s" % q
    assert L[n - 1].count(old) == 1 and T.count(old) == 1
    L[n - 1] = L[n - 1].replace(old, new, 1)
    print(u"L%d｜%s → %s｜四分有據" % (n, old, new))
T2 = NL.join(L)
assert len(L) == 6848 and T2.count(chr(13)) == T2.count(chr(10)) == 6847
for _n, old, _new, _q in PAIRS:
    assert old not in T2
if not GO:
    print(u"\n[乾跑] 未寫檔。加 --go 落刀。")
    sys.exit(0)
bak = HP.bakpath(u"r188a")
io.open(bak, "wb").write(raw)
io.open(HP.SRC, "wb").write(T2.encode("utf-8"))
rb = io.open(HP.SRC, "rb").read()
assert rb == T2.encode("utf-8")
print(u"\n落刀成｜%d→%d B・sha %s→%s" % (
    len(raw), len(rb), hashlib.sha256(raw).hexdigest()[:12], hashlib.sha256(rb).hexdigest()[:12]))
print(u"備份 %s" % bak)
