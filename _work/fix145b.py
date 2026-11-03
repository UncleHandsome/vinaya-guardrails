# -*- coding: utf-8 -*-
"""第 145 輪・書刀六〜十二：把「人類最早」類之無邊優先宣稱，一律收窄為文獻之所見。

判據：凡以「人類／全人類／人類歷史上」為範圍而稱「最早／第一次」者，實不可核（比較之業未作）；
     律與文獻之內卻可指。故統一改「文獻所見／律中／佛教制度內」——一個詞之改，不毀其勢。
     「創始人」「第一次排練」「率先崩塌」等不在此類（不涉人類史之優先宣稱），掃而不予。
"""
import io
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, "_work"))
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
import hulan_path as HP
import _simpmap as SM
import _simpdict as SD

MAP = dict(SD.MAP)
MAP.update(SM.MAP)

CUTS = [
    (u"K6・尼為最早（總結兩處）", u"人類最早的女性法治自治體", u"文獻所見最早的女性法治自治體"),
    (u"K7・道歉特使", u"佛陀更創設了全人類最早的「官方道歉特使機制」",
     u"佛陀更創設了律中所見最早的「官方道歉特使機制」"),
    (u"K8・准入盡職調查", u"佛陀正式創設了人類歷史上最早的**專業准入盡職調查（Due Diligence）**",
     u"佛陀正式創設了古代法文獻中罕其匹的**專業准入盡職調查（Due Diligence）**"),
    (u"K9・衛生 SOP", u"佛陀為此制定了全人類最早的「公共衛生與客宿標準作業程序（SOP）」",
     u"佛陀為此制定了律中所見最早的「公共衛生與客宿標準作業程序（SOP）」"),
    (u"K10・女性第一次", u"** 這是人類歷史上第一次，女性可以合法地脫離父權與夫權的控制",
     u"** 這在佛教的制度內是第一次：女性可以合法地脫離父權與夫權的控制"),
    (u"K11・年度閉環", u"我們讀到的是人類最早、最嚴密的一套「組織年度營運閉環管理（Annual Operational Cycle）」",
     u"我們讀到的是律中少見其匹、縝密成套的「組織年度營運閉環管理（Annual Operational Cycle）」"),
]

raw = io.open(HP.SRC, "rb").read()
txt = raw.decode("utf-8-sig").replace("\r\n", "\n")
WANT = {u"K6・尼為最早（總結兩處）": 2}      # 目錄項與小節題同名，須俱改（一名兩處，非兩抄）
bad = []
for who, a, b in CUTS:
    want = WANT.get(who, 1)
    n = txt.count(a)
    print(u"%-24s｜錨命中 %d（須 %d）｜段長 %d→%d" % (who, n, want, len(a), len(b)))
    if n != want:
        bad.append((who, n))
NEW = u"".join(b for _w, _a, b in CUTS)
dots = NEW.count(u"\u30fb")
simp = sorted({c for c in NEW if c in MAP})
print(u"禁形｜U+30FB %d・簡形 %d 枚：%s" % (dots, len(simp), u"".join(simp) or u"無"))
if dots or simp:
    bad.append((u"字形", u"%d/%d" % (dots, len(simp))))
print(u"殘｜『人類最早』%d・『全人類最早』%d・『人類歷史上最早』%d・『人類歷史上第一次』%d" % (
    txt.count(u"人類最早"), txt.count(u"全人類最早"), txt.count(u"人類歷史上最早"), txt.count(u"人類歷史上第一次")))
if bad:
    print(u"校目｜病：%s，停刀" % bad)
    sys.exit(1)
print(u"校目｜俱中%s" % (u"（乾跑）" if u"--go" not in sys.argv else u""))
if u"--go" in sys.argv:
    t2 = txt
    for _w, a, b in CUTS:
        t2 = t2.replace(a, b)               # 同名兩處者俱改（改已計數之錨，非無差別全盤替換）
    left = [k for k in (u"人類最早", u"全人類最早", u"人類歷史上最早", u"人類歷史上第一次") if k in t2]
    assert not left, u"未收：%s" % left
    out = t2.replace("\n", "\r\n").encode("utf-8")
    io.open(HP.bakpath(u"r145b"), "wb").write(raw)
    io.open(HP.SRC, "wb").write(out)
    assert io.open(HP.SRC, "rb").read() == out, u"復讀不合"
    print(u"落刀｜行 %d→%d・位元組 %d→%d" % (raw.count(b"\r\n") + 1, out.count(b"\r\n") + 1, len(raw), len(out)))
