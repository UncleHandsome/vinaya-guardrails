# -*- coding: utf-8 -*-
"""第 129 輪：【化地部鏡像·反教調象】之敘事歸真（辰軸現形之病）。

病：舊撰「其師知弟子將反，七日之內教象聽反話……及至王前，叛者號令全數失靈」——
    五分律卷第二十五實作：弟子盡受其術，往說於王言己勝於師；師請却後七日現調象法，
    於七日中更調諸象（反其教）；及至王前，二人初無一異，師發反教，象皆從之，
    王於是始知弟子前言為虛。師非「知其將反」，乃「以其詐而驗其虛」。
兼記：此典通稱「調達」（全典 0 見「提婆達多」），依凡例「各從其語」之例標其異名。
用法：python -X utf8 _work/fix129.py [--go]
"""
import io
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hulan_path as HP
import _tk
import wufen
import propernames as PN

GO = u"--go" in sys.argv
NL = chr(13) + chr(10)
BOOK = HP.SRC
raw0 = io.open(BOOK, encoding="utf-8", newline=u"").read()
raw = raw0

HEAD = u"> **【化地部鏡像·反教調象】**"
NEW = (HEAD + u" 《五分律》卷第二十五載調象本生（此典通稱「調達」）：弟子盡受其術，反詣王言己勝於師；"
       u"師請「却後七日現調象法」，於七日中「更調諸象」——「語進而退，語退而進，語坐而立，語立而坐，"
       u"作如是等反教調象」。及至王前，二人初無一異，師乃發反教，象皆從之，「王於是始知弟子前言為虛」。"
       u"佛言：「彼象師者我身是也，弟子者調達是也」。本律不記此本生；化地部以此示："
       u"**奪權者借用正統的技術，制之者改的是底層的語法。**")

# 落刀前先核：每一「」引文須在五分（或四分）連寫之中，專名須與引文同段共見
qs = re.findall(u"「([^」]+)」", NEW)
for q in qs:
    n = len(wufen.norm(q))
    ok = wufen.has(q) or (n >= 4 and wufen.norm(q) in _tk.VINAYA)
    assert ok, u"五分・四分俱無據：%s" % q[:20]
n, miss, un = PN.cooccur(u"五分", NEW, [q for q in qs if len(wufen.norm(q)) >= 6])
assert not miss and not un, u"專名未落同段：%s（未置 %d）" % (miss, un)

L = raw.split(NL)
idx = [i for i, l in enumerate(L) if l.startswith(HEAD)]
assert len(idx) == 1, u"錨 %d" % len(idx)
i = idx[0]
print(u"舊（L%d・%d 字）：" % (i + 1, len(L[i])))
print(L[i])
L[i] = NEW
print(u"新（%d 字）：" % len(NEW))
print(NEW)
raw = NL.join(L)
print(u"行 %d → %d｜B %d → %d" % (len(raw0.split(NL)), len(L), len(raw0.encode("utf-8")),
                                  len(raw.encode("utf-8"))))
if not GO:
    print(u"（乾跑：未寫檔）")
    sys.exit(0)
bk = HP.bakpath(u"129")
io.open(bk, "wb").write(raw0.encode("utf-8"))
io.open(BOOK, "wb").write(raw.encode("utf-8"))
assert io.open(BOOK, "rb").read().decode("utf-8") == raw
print(u"已入冊｜備份 %s｜回讀全等" % os.path.relpath(bk, HP.ROOT))
