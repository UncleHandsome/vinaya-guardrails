# -*- coding: utf-8 -*-
"""第 96 輪：開【化地部鏡像】一欄——凡例立款＋首例（隨方毘尼，五分律卷二十二）。
用法：python -X utf8 _work/fix96.py [--go]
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
LOG = []


def sub(tag, old, new):
    global raw
    c = raw.count(old)
    assert c == 1, u"%s：命中 %d" % (tag, c)
    raw = raw.replace(old, new)
    LOG.append(tag)


# ① 凡例立款（接於「用字一例」之後）
sub(u"凡例·部派對照",
    u"**（案例條次之序）** 本書案例引述學處條號，依事件發動之因果時序為序，不以條文序號之升冪為限。",
    u"**（部派對照一例）本書以《四分律》為骨架；凡引他部律典（今唯《五分律》）者，另立【化地部鏡像】一欄。**"
    u"欄內之引文不加粗體——粗體與引號相合之形仍專屬《四分律》；其逐字之核，別以《五分律》三十卷本文為尺，"
    u"不與四分律語料相混：兩典異譯，形不可互冒，義可以相參。"
    + NL + NL +
    u"**（案例條次之序）** 本書案例引述學處條號，依事件發動之因果時序為序，不以條文序號之升冪為限。")

# ② 首例：隨方毘尼（第十七章末，七葉窟一錘之後）
sub(u"鏡像·隨方",
    u"至於團體可否依法共議而改——律中無『隨方』之文（此形在此律 0 見），那正是七葉窟一錘之後留下的未決之題，也是第十八章漢地律師千年調和之問的起點。",
    u"至於團體可否依法共議而改——律中無『隨方』之文（此形在此律 0 見），那正是七葉窟一錘之後留下的未決之題，也是第十八章漢地律師千年調和之問的起點。"
    + NL + NL +
    u"> **【化地部鏡像·隨方毘尼】** 此題在他部律典中原有明文。《五分律》卷第二十二載佛語："
    u"「雖是我所制，而於餘方不以為清淨者，皆不應用；雖非我所制，而於餘方必應行者，皆不得不行。」"
    u"——《四分律》六十卷無其文（本書以「此形在此律 0 見」記之），化地部本典則明著此句。"
    u"兩典並觀，七葉窟那一錘並不是把一切調整封死，而是把調整之權從個人收歸大眾："
    u"**個別人不得自廢，大眾得依方土之宜共議。**")

print(u"共 %d 刀" % len(LOG))
for t in LOG:
    print(u"  " + t)
L0, L1 = raw0.split(NL), raw.split(NL)
print(u"行 %d → %d｜B %d → %d" % (len(L0), len(L1), len(raw0.encode()), len(raw.encode())))
if not GO:
    print(u"（乾跑：未寫檔）")
    sys.exit(0)
bk = HP.bakpath(u"96")
io.open(bk, "wb").write(raw0.encode("utf-8"))
io.open(BOOK, "wb").write(raw.encode("utf-8"))
chk = io.open(BOOK, "rb").read().decode("utf-8")
assert chk == raw
print(u"已入冊｜備份 %s｜回讀全等" % os.path.relpath(bk, HP.ROOT))
