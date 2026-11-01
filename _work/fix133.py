# -*- coding: utf-8 -*-
"""第 133 輪：第十一線添「四面索引」＋凡例改約（鏡隨文自見、面別立於地圖）。

三面散在七章，讀者無目可尋；凡例又稱兩式「處數隨文自見，此不別計」——鏡已收表，面獨無錄，
此語今須改。三刀：甲・第十一線導言補一句；乙、本線之末（現代維度之前）立四面之索引；
丙・凡例處數之約如實分說。
自查：指針四條須為書中實存之案例（mapchk 新增散文指針之檢，先於刀內同規試量）・
      U+30FB 須 0・簡形須 0・面名須與實有之面對合（pentachk 未軸）。
用法：python -X utf8 _work/fix133.py [--go]
"""
import io
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _simpmap
import _simpdict

import hulan_path as HP

GO = u"--go" in sys.argv
NL = chr(13) + chr(10)
BOOK = HP.SRC
raw0 = io.open(BOOK, encoding="utf-8", newline=u"").read()
raw = raw0
LOG = []
MAP = {}
MAP.update(getattr(_simpdict, "MAP", {}))
MAP.update(getattr(_simpmap, "MAP", {}))

IDX = (u"**五部多棱鏡四面。** 鏡以一對一，面則一面並列數部，同題而校其異："
       u"五錢（第五章案例二·盜戒的死線）、人之始（第五章案例三·人從何時算起）、"
       u"四藥（第七章案例十七·藥之四限）、屏處（第八章案例五·私密的界定）。"
       u"四面共引他部五典（根有於四藥一面仍俟考），其引文各與本部語料逐字對過，"
       u"其卷次俱由卷別索引自該部本文反查而得；卷次不可核之部（四分·巴利）於面內不標卷次。")

# ── 自查（先於寫檔）────────────────────────────────────────────
L0 = raw.split(NL)
cases = set()
cur = None
for l in L0:
    m = re.match(u"^# 第([一二三四五六七八九十]+)章", l)
    if m:
        cur = m.group(1)
    m = re.match(u"^#### 案例([一二三四五六七八九十]+)[：:]", l)
    if m and cur:
        cases.add(u"第%s章案例%s" % (cur, m.group(1)))
pts = re.findall(u"第([一二三四五六七八九十]+)章案例([一二三四五六七八九十]+)", IDX)
assert pts, u"索引無指針"
for a, b in pts:
    key = u"第%s章案例%s" % (a, b)
    assert key in cases, u"指針查無：%s" % key
print(u"指針自證｜%d 條俱實存（%s）" % (len(pts), u"、".join(sorted({u"第%s章案例%s" % (a, b) for a, b in pts}))))
names = re.findall(u"([^、；：（）\\s]{2,4})（第[一二三四五六七八九十]+章案例", IDX)
act = re.findall(u"【五部多棱鏡·([^】]+)】", raw)
assert sorted(names) == sorted(set(act)), u"面名與實有不合：%s vs %s" % (names, sorted(set(act)))
assert chr(0x30FB) not in IDX, u"索引含 U+30FB"
assert not [c for c in IDX if c in MAP], u"索引含簡形"


def rep(tag, old, new):
    global raw
    n = raw.count(old)
    assert n == 1, u"%s 錨命中 %d（宜 1）" % (tag, n)
    raw = raw.replace(old, new)
    LOG.append(tag)


rep(u"甲・導言補一句",
    u"下表依書中次序，取差異最清楚者；其餘各章之鏡，各隨文自見。",
    u"下表依書中次序，取差異最清楚者；其餘各章之鏡，各隨文自見。另有【五部多棱鏡】四面，"
    u"一面並列數部，其索引列於本線之末。")
rep(u"乙・線末立四面之索引",
    NL + NL + u"**現代維度**：比較兩套制度，先分清「硬核」與「筆法」。",
    NL + NL + IDX + NL + NL + u"**現代維度**：比較兩套制度，先分清「硬核」與「筆法」。")
rep(u"丙・凡例處數之約如實分說",
    u"其處數隨文自見，此不別計。",
    u"其處數：鏡隨文自見，面別立於第十一線之末；卷次之目，隨文自見，此不別計。")

L1 = raw.split(NL)
print(u"共 %d 刀" % len(LOG))
for t in LOG:
    print(u"  " + t)
for i, l in enumerate(L1):
    if l.startswith(u"**五部多棱鏡四面。"):
        print(u"—— 目視・L%d ——\n%s" % (i + 1, l))
print(u"行 %d → %d｜B %d → %d" % (len(L0), len(L1), len(raw0.encode("utf-8")), len(raw.encode("utf-8"))))
if not GO:
    print(u"（乾跑：未寫檔）")
    sys.exit(0)
bk = HP.bakpath(u"133")
io.open(bk, "wb").write(raw0.encode("utf-8"))
io.open(BOOK, "wb").write(raw.encode("utf-8"))
assert io.open(BOOK, "rb").read().decode("utf-8") == raw
print(u"已入冊｜備份 %s｜回讀全等" % os.path.relpath(bk, HP.ROOT))
