# -*- coding: utf-8 -*-
"""第 127 輪：三面補他部卷次・十誦城名歸真・凡例加一卷次之例。

四刀：甲・五錢面（十誦「舍衛城」誤，實作王舍城；五分・十誦・僧祇補卷）；
      乙・人之始面（五分・根有補卷）；
      丙・屏處面（五分・十誦・僧祇兩句・根有補卷，僧祇矩陣與見證人各為一句）；
      丁・凡例（兩式卷次之來歷與二部不標之故）。
口徑：每處卷次落刀前先以 canonvol 反查，其卷不在引文實見之列者，刀即不舉（斷頭之防）。
用法：python -X utf8 _work/fix127.py [--go]
"""
import io
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hulan_path as HP
import canonvol as CV
import _tk
import shisong

GO = u"--go" in sys.argv
NL = chr(13) + chr(10)
BOOK = HP.SRC
raw0 = io.open(BOOK, encoding="utf-8", newline=u"").read()
raw = raw0
LOG = []


def chk(canon, vol, quotes):
    """卷次須為該部某段引文實見之卷，否則不舉刀。"""
    got = set()
    for q in quotes:
        got |= set(CV.vols(canon, q))
    assert vol in got, u"%s 卷 %d 不在實見 %s 之列｜引文：%s" % (
        canon, vol, sorted(got), quotes[0][:20])
    return u"、".join(CV.label(canon, x) for x in sorted(got))


def rep(tag, old, new):
    global raw
    n = raw.count(old)
    assert n == 1, u"%s 錨命中 %d（宜 1）" % (tag, n)
    raw = raw.replace(old, new)
    LOG.append(tag)


# ── 甲・五錢面 ──────────────────────────────────────────────────
Q5A = [u"人盜齊幾便得死罪", u"五錢已上便與死罪"]
QSS = [u"盜至幾許摩竭國主阿闍世王便與大罪", u"盜至五錢若五錢直便與大罪"]
QSG = [u"減五錢偷蘭遮，滿五錢波羅夷"]
for q in QSS:
    assert shisong.has(q), u"十誦無據：%s" % q
print(u"實見｜五分 %s｜十誦 %s｜僧祇 %s" % (
    chk(u"五分", 1, Q5A), chk(u"十誦", 1, QSS), chk(u"僧祇", 25, QSG)))
rep(u"甲・五錢面補卷・城名歸真",
    u"五分：佛問比丘『人盜齊幾便得死罪』，答『五錢已上便與死罪』。"
    u"十誦：阿難於舍衛城問眾人，答『盜至五錢若五錢直便與大罪』。"
    u"僧祇不以問答起，逕於判例言『減五錢偷蘭遮，滿五錢波羅夷』。",
    u"五分（卷第一）：佛問比丘『" + Q5A[0] + u"』，答『" + Q5A[1] + u"』。"
    u"十誦（卷第一）：佛令阿難入王舍城街巷市里問眾人『" + QSS[0] + u"』，答『" + QSS[1] + u"』。"
    u"僧祇（卷第二十五）不以問答起，逕於判例言『" + QSG[0] + u"』。")

# ── 乙・人之始面 ────────────────────────────────────────────────
QW5 = [u"入母胎已後至四十九日名為似人，過此已後盡名為人"]
QWY = [u"言人者謂於母腹已具六根，所謂眼耳鼻舌身意", u"初入母腹但有三根，謂身命意"]
print(u"實見｜五分 %s｜根有 %s" % (chk(u"五分", 2, QW5), chk(u"根有", 7, QWY)))
rep(u"乙・人之始面補卷",
    u"五分：『入母胎已後至四十九日名為似人，過此已後盡名為人』。"
    u"根有：『言人者謂於母腹已具六根，所謂眼耳鼻舌身意』",
    u"五分（卷第二）：『" + QW5[0] + u"』。"
    u"根有（卷第七）：『" + QWY[0] + u"』")

# ── 丙・屏處面 ──────────────────────────────────────────────────
QF5 = [u"屏處者：眼所不見處"]
QFS = [u"屏處者，是處有壁、有籬席障、薄障、衣幔障"]
QFG1 = [u"室者，同障同覆", u"有覆半障，越毘尼罪", u"有覆無障，無罪"]
QFG2 = [u"設有餘人，若眠、若狂、若嬰兒、非人、畜生，亦名獨"]
QFY = [u"若在屏障中，堪行婬欲處，及在非障處，無有第三人"]
print(u"實見｜五分 %s｜十誦 %s｜僧祇矩陣 %s｜僧祇見證 %s｜根有 %s" % (
    chk(u"五分", 4, QF5), chk(u"十誦", 4, QFS), chk(u"僧祇", 19, QFG1),
    chk(u"僧祇", 7, QFG2), chk(u"根有", 16, QFY)))
rep(u"丙・屏處面補卷・僧祇分二句",
    u"五分於此只立一眼：『" + QF5[0] + u"』。"
    u"十誦把定義交給土木：『" + QFS[0] + u"』。"
    u"僧祇開出一張覆障之矩陣：『" + QFG1[0] + u"』，再依完整度分檔——『" + QFG1[1] + u"』、『" + QFG1[2] +
    u"』，並定見證人之資格：『" + QFG2[0] + u"』。"
    u"根有以四句之頌總括：『" + QFY[0] + u"』。",
    u"五分於此只立一眼（卷第四）：『" + QF5[0] + u"』。"
    u"十誦把定義交給土木（卷第四）：『" + QFS[0] + u"』。"
    u"僧祇開出一張覆障之矩陣（卷第十九）：『" + QFG1[0] + u"』，再依完整度分檔——『" + QFG1[1] +
    u"』、『" + QFG1[2] + u"』。僧祇（卷第七）又定見證人之資格：『" + QFG2[0] + u"』。"
    u"根有以四句之頌總括（卷第十六）：『" + QFY[0] + u"』。")

# ── 丁・凡例：兩式卷次之來歷 ────────────────────────────────────
rep(u"丁・凡例卷次之例",
    u"義可以相參。其處數與卷次，隨文自見，此不別計。",
    u"義可以相參。兩式所標之卷次，俱由卷別索引自該部本文反查而得；"
    u"《四分律》本地之檔無逐卷之題、巴利律無卷，故二部於兩式內不標卷次。"
    u"其處數隨文自見，此不別計。")

print(u"共 %d 刀" % len(LOG))
for t in LOG:
    print(u"  " + t)
L0, L1 = raw0.split(NL), raw.split(NL)
print(u"行 %d → %d｜B %d → %d" % (len(L0), len(L1), len(raw0.encode("utf-8")), len(raw.encode("utf-8"))))
if not GO:
    print(u"（乾跑：未寫檔）")
    for i, l in enumerate(L1):
        if l.startswith(u"> **【五部多棱鏡") or l.startswith(u"**（部派對照兩式）"):
            print(u"—— L%d 新形 ——\n%s" % (i + 1, l))
    sys.exit(0)
bk = HP.bakpath(u"127")
io.open(bk, "wb").write(raw0.encode("utf-8"))
io.open(BOOK, "wb").write(raw.encode("utf-8"))
chk_txt = io.open(BOOK, "rb").read().decode("utf-8")
assert chk_txt == raw
print(u"已入冊｜備份 %s｜回讀全等" % os.path.relpath(bk, HP.ROOT))
