# -*- coding: utf-8 -*-
"""第 130 輪：四面敘事通讀之果——人之始面補十誦・僧祇兩欄，四藥面兩句歸真。

通讀所得（皆新取證）：
一・十誦非無起點之文——卷第二（比丘・求刀戒之釋）作「乃至胎中初得二根者謂身根命根迦羅羅時」，
    卷第四十五（式叉摩尼條）另有同形之「若母腹中初受二根身根命根迦羅羅中」；前條方可入面。
    僧祇無起點之文（初識・後識・似人・從識至識俱 0 見），但有要件之五事（卷第四）。
    故 125 輪之「十誦、僧祇此題俟考」一實可補、一須改判（所畫者非起點而是要件）。
二・四藥面舊撰「濾過乃可隔宿」——十誦但判漉與未漉，未言隔宿；期限之說今刪。
    又「四分不列名目而直判和合」——四分確無「何等四種／四種藥／時藥者」之目（俱 0 見），
    然和合之句自含四名，故改作「不設『何等為四』之問，逕於和合處立判」。
用法：python -X utf8 _work/fix130.py [--go]
"""
import io
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hulan_path as HP
import _tk
import shisong
import sengqi
import wufen
import genyou
import canonvol as CV
import propernames as PN

GO = u"--go" in sys.argv
NL = chr(13) + chr(10)
BOOK = HP.SRC
raw0 = io.open(BOOK, encoding="utf-8", newline=u"").read()
raw = raw0
LOG = []
MOD = {u"五分": wufen, u"十誦": shisong, u"僧祇": sengqi, u"根有": genyou}


def chk(canon, vol, quotes):
    got = set()
    for q in quotes:
        ok = (_tk.norm(q) in _tk.VINAYA) if canon == u"四分" else MOD[canon].has(q)
        assert ok, u"%s 無據：%s" % (canon, q[:26])
        got |= set(CV.vols(canon, q))
    assert vol in got, u"%s 卷 %d 不在實見 %s 之列" % (canon, vol, sorted(got))
    return u"、".join(CV.label(canon, x) for x in sorted(got))


def rep(tag, old, new):
    global raw
    n = raw.count(old)
    assert n == 1, u"%s 錨命中 %d（宜 1）" % (tag, n)
    raw = raw.replace(old, new)
    LOG.append(tag)


# ── 甲・人之始面：補十誦・僧祇，改收尾 ──────────────────────────
Q_SS = [u"乃至胎中初得二根者謂身根命根迦羅羅時"]
Q_SG = [u"一者人二者人想三者興方便四者殺心五者斷命"]
Q_W5 = [u"入母胎已後至四十九日名為似人，過此已後盡名為人"]
Q_WY = [u"言人者謂於母腹已具六根，所謂眼耳鼻舌身意", u"初入母腹但有三根，謂身命意"]
assert _tk.norm(u"人者從初識至後識而斷其命") in _tk.VINAYA, u"四分無據"
print(u"實見｜五分 %s｜十誦 %s｜僧祇 %s｜根有 %s" % (
    chk(u"五分", 2, Q_W5), chk(u"十誦", 2, Q_SS), chk(u"僧祇", 4, Q_SG), chk(u"根有", 7, Q_WY)))

OLD2 = (u"> **【五部多棱鏡·人之始】** 殺戒的對象是「人」，而人從何時算起，四部各有明文。四分：『人者從初識至後識而斷其命』。"
        u"五分（卷第二）：『" + Q_W5[0] + u"』。根有（卷第七）：『" + Q_WY[0] + u"』——其『人胎』則『" + Q_WY[1] + u"』。")
NEW2 = (u"> **【五部多棱鏡·人之始】** 殺戒的對象是「人」，而人從何時算起，六部各留一條可查之線——"
        u"其中一條畫的不是起點，而是要件。"
        u"四分：『人者從初識至後識而斷其命』。"
        u"五分（卷第二）：『" + Q_W5[0] + u"』。"
        u"十誦（卷第二）：『" + Q_SS[0] + u"』——初得身・命二根的那一剎（迦羅羅，即初胎）便是界。"
        u"僧祇（卷第四）不問起點而問要件：『" + Q_SG[0] + u"』。"
        u"根有（卷第七）：『" + Q_WY[0] + u"』——其『人胎』則『" + Q_WY[1] + u"』。")
rep(u"甲・人之始面補二欄", OLD2, NEW2)
rep(u"乙・人之始面改收尾",
    u"——初識現前，至死為限。同一條命，四把尺：初識至後識、四十九日、六根具足、初心起。十誦、僧祇此題俟考。",
    u"——初識現前，至死為限。**或數日、或數根、或數心識之起滅；還有一部數的是要件。**")

# ── 丙・四藥面：兩句歸真 ───────────────────────────────────────
rep(u"丙・四藥面濾句歸真", u"，濾過乃可隔宿；和合亦同判：", u"；和合亦同判：")
rep(u"丁・四藥面四分句歸真", u"四分不列名目而直判和合：", u"四分不設「何等為四」之問，逕於和合處立判：")

# ── 刀畢再自校：兩面之專名・部數自稱・拉丁殘跡 ───────────────────
for tag in (u"五部多棱鏡·人之始", u"五部多棱鏡·四藥"):
    ln = [l for l in raw.split(NL) if l.startswith(u"> **【" + tag)]
    assert len(ln) == 1, tag
    txt = ln[0]
    qs = re.findall(u"『([^』]+)』", txt)
    bare = re.sub(u"『[^』]*』", u"", txt)
    for w in (u"raho", u"paṭicchanne", u"Manussaviggaho", u"yāvakālikaṁ", u"yāvakāle",
              u"nidahitvā", u"bhuñjati", u"sattāhakālikaṁ", u"sattāhaṁ", u"pañcamāsakaṁ",
              u"atirekapañcamāsakaṁ", u"agghanakaṁ", u"adinnaṁ"):
        bare = bare.replace(w, u"")
    lat = sorted(set(re.findall(u"[A-Za-z]", bare)))
    assert not lat, u"%s 夾拉丁：%s" % (tag, lat)
    n, miss, un = PN.cooccur(u"五分", txt, [q for q in qs if len(wufen.norm(q)) >= 6])
    assert not miss, u"%s 專名無據：%s" % (tag, miss)
    for mm in re.finditer(u"([一二三四五六七八九十]+)[部典]", re.sub(u"五部多棱鏡", u"", txt)):
        assert CV.cn2int(mm.group(1)) <= 6, u"%s 自稱之部數逾六：%s" % (tag, mm.group(0))

print(u"共 %d 刀" % len(LOG))
for t in LOG:
    print(u"  " + t)
for l in raw.split(NL):
    if l.startswith(u"> **【五部多棱鏡·人之始") or l.startswith(u"> **【五部多棱鏡·四藥"):
        print(u"—— 目視 ——")
        print(l)
L0, L1 = raw0.split(NL), raw.split(NL)
print(u"行 %d → %d｜B %d → %d" % (len(L0), len(L1), len(raw0.encode("utf-8")), len(raw.encode("utf-8"))))
if not GO:
    print(u"（乾跑：未寫檔）")
    sys.exit(0)
bk = HP.bakpath(u"130")
io.open(bk, "wb").write(raw0.encode("utf-8"))
io.open(BOOK, "wb").write(raw.encode("utf-8"))
assert io.open(BOOK, "rb").read().decode("utf-8") == raw
print(u"已入冊｜備份 %s｜回讀全等" % os.path.relpath(bk, HP.ROOT))
