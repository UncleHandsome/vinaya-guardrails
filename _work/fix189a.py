# -*- coding: utf-8 -*-
"""第 189 輪・署名引文兩行歸真（--go 閘）。

L3026：明標非逐字之本書概括，去掉粗體，改由 hlregister 新標記登記。
L5624：刪「道宣向全體宣告」之無據直接歸屬，改為本書據南山判所作概括。
用法：python -X utf8 _work/fix189a.py [--go]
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

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
GO = u"--go" in sys.argv
NL = chr(13) + chr(10)
OLD3026 = (u"道宣律師在《行事鈔》中立威儀為心之表——此據其義，非《鈔》文逐字："
           u"**威儀者，心之表也。**")
NEW3026 = (u"道宣律師在《行事鈔》中立威儀為心之表——此據其義，非《鈔》文逐字："
           u"威儀者，心之表也。")
OLD5624 = (u"* 道宣律師向全體漢傳佛教徒宣告：**持守好比丘二百五十戒的每一個微細小節，"
           u"不僅不是小乘的著相，它恰恰是圓滿大乘菩薩三聚淨戒（攝律儀戒、攝善法戒、饒益有情戒）"
           u"最真實、最不可逾越的起手式。**")
NEW5624 = (u"* 本書據南山「四分通大乘」之判，將持守二百五十戒理解為大乘菩薩三聚淨戒"
           u"（攝律儀戒、攝善法戒、饒益有情戒）的起手式，而非小乘著相。")
raw = io.open(HP.SRC, "rb").read()
T = raw.decode("utf-8")
L = T.split(NL)
assert len(L) == 6848 and T.count(chr(13)) == T.count(chr(10)) == 6847
for n, old, new in ((3026, OLD3026, NEW3026), (5624, OLD5624, NEW5624)):
    assert L[n - 1].count(old) == 1 and T.count(old) == 1, u"錨不唯一 L%d" % n
    L[n - 1] = L[n - 1].replace(old, new, 1)
    print(u"L%d｜%d→%d 字" % (n, len(old), len(new)))
T2 = NL.join(L)
assert len(L) == 6848 and T2.count(chr(13)) == T2.count(chr(10)) == 6847
assert OLD3026 not in T2 and OLD5624 not in T2
if not GO:
    print(u"\n[乾跑] 未寫檔。加 --go 落刀。")
    sys.exit(0)
bak = HP.bakpath(u"r189a")
io.open(bak, "wb").write(raw)
io.open(HP.SRC, "wb").write(T2.encode("utf-8"))
rb = io.open(HP.SRC, "rb").read()
assert rb == T2.encode("utf-8")
print(u"\n落刀成｜%d→%d B・sha %s→%s" % (
    len(raw), len(rb), hashlib.sha256(raw).hexdigest()[:12], hashlib.sha256(rb).hexdigest()[:12]))
print(u"備份 %s" % bak)
