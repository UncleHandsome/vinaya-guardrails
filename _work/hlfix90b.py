# -*- coding: utf-8 -*-
"""第 90 輪之二刀：『㥲』之注移入卷首凡例（免第六章末頁溢出），並立用字之例。
用法：python -X utf8 _work/hlfix90b.py [--go]
"""
import io
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import hulan_path as HP

GO = u"--go" in sys.argv
NL = u"\r\n"
BOOK = HP.SRC
raw0 = io.open(BOOK, encoding="utf-8", newline=u"").read()
raw = raw0
EDITS = []


def rep(tag, old, new, n=1):
    global raw
    c = raw.count(old)
    assert c == n, u"%s：命中 %d（期 %d）" % (tag, c, n)
    raw = raw.replace(old, new)
    EDITS.append((tag, len(new) - len(old)))


# 一、撤第六章案例四之注（其處加兩行，第六章末頁即溢出為孤頁）
rep(u"撤㥲注",
    u"作是語者，僧伽婆尸沙。" + NL + NL +
    u"（按：『㥲』即『瞋』字，律文原形如此，本書引文存其舊，讀者不必疑為二字。）",
    u"作是語者，僧伽婆尸沙。")

# 二、卷首凡例立「用字一例」（異形存舊；磔手之注隨文在第十五章）
rep(u"凡例用字",
    u"* **條號依《四分律》戒本次第**，歷條在書中的位置見《附錄》。案例之分組從題不從號，故同一篇之條或分屬前後兩章，各章章首另有體例之說明。",
    u"* **條號依《四分律》戒本次第**，歷條在書中的位置見《附錄》。案例之分組從題不從號，故同一篇之條或分屬前後兩章，各章章首另有體例之說明。"
    + NL + NL +
    u"**（用字一例）律文之異形，存其舊而不改：** 一書之內同字異形者不止一二——僧殘第八、九條作『㥲恚』，他篇引文作『瞋恚』；尼單提第一〇二條作『磔手』，他篇作『搩手』。引文既逐字，形亦從其舊，非錯字，亦非二人二事；其隨文之注，見該條之下。")

print(u"共 %d 刀" % len(EDITS))
for t, d in EDITS:
    print(u"  %-8s %+5d 字" % (t, d))
L0 = raw0.split(NL)
L1 = raw.split(NL)
print(u"行數 %d → %d（%+d）" % (len(L0), len(L1), len(L1) - len(L0)))
if not GO:
    print(u"（乾跑：未寫檔）")
    sys.exit(0)
bk = HP.bakpath(u"90b")
io.open(bk, "wb").write(raw0.encode("utf-8"))
io.open(BOOK, "wb").write(raw.encode("utf-8"))
chk = io.open(BOOK, "rb").read().decode("utf-8")
assert chk == raw, u"回讀不等！備份 %s" % bk
print(u"已入冊｜備份 %s｜回讀全等" % os.path.relpath(bk, HP.ROOT))
