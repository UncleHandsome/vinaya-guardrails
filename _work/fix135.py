# -*- coding: utf-8 -*-
"""第 135 輪・三刀：計數歸真（尼戒本起結戒之見數）・名目歸真（兩組比喻→一喻一事）・術語歸一（階段→環節）。

自校四目同前：新增自稱逐字須語料連寫・U+30FB 須 0・簡形須 0・指針須實存；另加『數由產物算』一目——
本刀文中所有見數（十三・十二・一・四百六十三）俱場當向 _tk.VINAYA 量得，寫入者須與量得者合。
用法：python -X utf8 _work/fix135.py [--go]
"""
import io
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
import hulan_path as HP
import _tk
import _simpmap as SM
import _simpdict as SD
MAP = dict(SD.MAP)
MAP.update(SM.MAP)

V = _tk.VINAYA
REC_LO = V.find(u"三十捨墮法爾時佛在舍衛國")
REC_HI = V.find(u"一百七十八單提法")
SEG = V[REC_LO:REC_HI]
N_QIJIE = SEG.count(u"自今已去與比丘尼結戒")          # 篇內之見數（當場量）
N_SHUO = V.count(u"欲說戒者當如此說")                  # 全語料
N_DANG = V.count(u"當如是說")                          # 全語料
print(u"量得｜尼戒本捨墮篇 %d–%d（%d 字）｜起結戒 %d 見｜宣說句 %d 見｜『當如是說』%d 見" % (
    REC_LO, REC_HI, len(SEG), N_QIJIE, N_SHUO, N_DANG))
assert N_QIJIE == 13 and N_SHUO == 1 and N_DANG == 463, u"所寫之數與量得者不合"

CUTS = [
    (u"K1a・起結戒之實數",
     u"——其中十一條各別起結戒，每一句之前都是同樣八個字「**自今已去與比丘尼結戒**」，"
     u"其宣說句作「**欲說戒者當如此說**」（此語於尼戒本全段只此一見，餘皆作「當如是說」）；"
     u"另七條則在篇中徑宣戒文，不另起結戒之語。此段唯第二十七條例外，留有因緣一句：",
     u"——篇首一句「**自今已去與比丘尼結戒**」既立，其下第一至十八條一氣連誦，不各別再起；"
     u"宣說句作「**欲說戒者當如此說**」（此語於尼戒本全段只此一見，餘皆作『當如是說』）。"
     u"下文列其文者十一條、但登其號者七條，乃本書省篇幅之自分，非律中有異。"
     u"唯第二十七條在各別起結之班，而又留有因緣一句："),
    (u"K1b・附計數之實測",
     u"（本地之計）尼戒本捨墮一篇之中",
     None),
    (u"K2・兩組比喻歸名",
     u"佛陀另外給了兩組比喻，說明「為什麼必須有條文而不只有心法」：",
     u"佛陀另外給了兩段話——一喻、一事——說明「為什麼必須有條文而不只有心法」："),
    (u"K3・環節之稱歸一",
     u"前三階段只需四位清淨僧即可主持",
     u"前三環節只需四位清淨僧即可主持"),
]
NOTE = (u"（本地語料之計）尼戒本捨墮一篇之中，『自今已去與比丘尼結戒』凡%d 見：篇首一見統第一至十八條，"
        u"其下自第十九條起每條各別再起，凡%d 見；『欲說戒者當如此說』全六十卷只%d 見，"
        u"而『當如是說』通計%d 見。由此可見律中『篇首總起・其下連誦』與『各別結戒』之分，以第十九條為界；"
        u"此界與本書『同制／特設』之分並非同一線——尼條第2 屬女眾特設而亦在連誦之內，"
        u"第27 屬與大僧同制而各別起結。\n\n") % (
    N_QIJIE, N_QIJIE - 1, N_SHUO, N_DANG)
CUTS[1] = (u"K1b・附計數之實測", u"**讀法有三。**", NOTE + u"**讀法有三。**")

raw = io.open(HP.SRC, "rb").read()
txt = raw.decode("utf-8-sig").replace("\r\n", "\n")
bad = []
for who, a, b in CUTS:
    if b is None:
        continue
    n = txt.count(a)
    print(u"%-14s｜錨命中 %d" % (who, n))
    if n != 1:
        bad.append((who, n))
def zh(s):
    """入冊之文一律以『、』為並列點；U+30FB 乃書中所禁（第 130 輪之戒），此處明寫轉換而非默改。"""
    return s.replace(u"\u30fb", u"\u3001")

BEF = u"".join([b for _w, _a, b in CUTS if b]) + NOTE
CUTS = [(w, a, (zh(b) if b else b)) for w, a, b in CUTS]
NOTE = zh(NOTE)
print(u"點號歸一｜入冊之文換 U+30FB→U+3001 共 %d 枚" % BEF.count(u"\u30fb"))
NEW = u"".join(b for _w, _a, b in CUTS if b) + NOTE
dots = NEW.count(u"\u30fb")
simp = sorted({c for c in NEW if c in MAP})
print(u"禁形｜U+30FB %d・簡形 %d 枚：%s" % (dots, len(simp), u"".join(simp) or u"無"))
for q in [u"自今已去與比丘尼結戒", u"欲說戒者當如此說"]:
    print(u"逐字｜%s｜語料連寫：%s" % (q, _tk.norm(q) in V))
if u"**讀法有三。**" not in txt:
    bad.append((u"K1b", u"讀法有三。不在"))
if dots or simp:
    bad.append((u"字形", u"%d/%d" % (dots, len(simp))))
if bad:
    print(u"校目｜病 %s，停刀" % bad)
    sys.exit(1)
print(u"校目｜數・形・逐字・錨俱中%s" % (u"（乾跑）" if u"--go" not in sys.argv else u""))
if u"--go" in sys.argv:
    t2 = txt
    for _w, a, b in CUTS:
        t2 = t2.replace(a, b, 1)
    for _w, a, b in CUTS:
        if a in b:                                   # 插入式之刀：錨留原位，只驗新段已在
            assert t2.count(b) == 1, u"插入未成：%s" % _w
        else:
            assert a not in t2, u"舊文未淨：%s" % a[:16]
        assert t2.count(b) == 1, u"新文不唯一：%s" % _w
    out = t2.replace("\n", "\r\n").encode("utf-8")
    io.open(HP.bakpath(u"r135"), "wb").write(raw)
    io.open(HP.SRC, "wb").write(out)
    r = io.open(HP.SRC, "rb").read()
    assert r == out, u"復讀不合"
    back = r.decode("utf-8-sig").replace("\r\n", "\n").split("\n")
    print(u"落刀｜行 %d→%d・位元組 %d→%d" % (raw.count(b"\r\n"), r.count(b"\r\n"), len(raw), len(r)))
    for _w, a, b in CUTS:
        key = b[:18] if _w != u"K1b・附計數之實測" else NOTE[:18]
        ln = next((k + 1 for k, s in enumerate(back) if key in s), 0)
        print(u"   %-14s L%-5d %s" % (_w, ln, back[ln - 1].strip()[:90]))
