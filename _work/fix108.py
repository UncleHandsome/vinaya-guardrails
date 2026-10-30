# -*- coding: utf-8 -*-
"""第 108 輪：九種得施之鏡歸位（移於分隔線之前）＋十一線導言自明其為選目。

病：二十二塊鏡像中，二十一面皆在「案例正文→鏡像→分隔線→下一案」之內；唯九種得施一塊落於
    分隔線之後、下一案標題之前，讀之似下一案之開頭（下一案為四比丘私分公產，題旨亦別）。
刀：將該塊移至分隔線之前；並於十一線導言補「其餘各章之鏡，各隨文自見」，以免「索引」之說
    被讀為全錄。
"""
import io
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, "_work"))
import hulan_path as HP

GO = u"--go" in sys.argv
NL = chr(13) + chr(10)
BOOK = HP.SRC
raw0 = io.open(BOOK, encoding="utf-8", newline=u"").read()
raw = raw0
LOG = []

m = re.search(u"(?m)^> \\*\\*【化地部鏡像·九種得施】[^" + NL + u"]+", raw)
assert m, u"九種得施塊查無"
BLOCK = m.group(0)
old = NL + u"---" + NL + NL + BLOCK + NL + NL + u"#### 案例二：房舍犍度"
assert raw.count(old) == 1, u"歸位錨 %d" % raw.count(old)
raw = raw.replace(old, NL + NL + BLOCK + NL + NL + u"---" + NL + NL + u"#### 案例二：房舍犍度")
LOG.append(u"一・九種得施移於分隔線之前")

OLD2 = u"下表依書中次序，取差異最清楚者。"
NEW2 = u"下表依書中次序，取差異最清楚者；其餘各章之鏡，各隨文自見。"
assert raw.count(OLD2) == 1, u"導言錨 %d" % raw.count(OLD2)
raw = raw.replace(OLD2, NEW2)
LOG.append(u"二・十一線導言補『其餘各隨文自見』")

print(u"共 %d 刀" % len(LOG))
for t in LOG:
    print(u"  " + t)
L0, L1 = raw0.split(NL), raw.split(NL)
print(u"行 %d → %d｜B %d → %d" % (len(L0), len(L1), len(raw0.encode()), len(raw.encode())))
if not GO:
    print(u"（乾跑：未寫檔）")
    sys.exit(0)
bk = HP.bakpath(u"108")
io.open(bk, "wb").write(raw0.encode("utf-8"))
io.open(BOOK, "wb").write(raw.encode("utf-8"))
assert io.open(BOOK, "rb").read().decode("utf-8") == raw
print(u"已入冊｜備份 %s｜回讀全等" % os.path.relpath(bk, HP.ROOT))
