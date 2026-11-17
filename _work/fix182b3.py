# -*- coding: utf-8 -*-
"""第 182 輪・修刀乙三：刀乙覆讀所逮四病之復原（此四病已隨刀入檔）。

一・疊文：84 條之緣「坐時「**…即捨而去**」即捨而去。」——引文已含尾語，我又重打一遍。
二・形制：胡麻滓括注以半形「)」收（印面須全形「）」），且所引多一「而」字（「而」在上句）。
三・粗體套粗體：尼捨墮2 一段外層「**…**」包住內層「**…**」——式樣相疊，印面必亂。
四・空行未生：乙二只把「兩空格＋換行」換成一個換行，段落仍相連（L3541 今 341 字）。

教：覆讀所逮之病，若其補丁中途擲出而未寫檔，病即已隨前刀入產物。
    凡「先改檔再修補」之兩步，第二步須視為本輪之刀，不可只當校字。
"""
import os as _hp_os
import sys as _hp_sys

_ROOT = _hp_os.path.dirname(_hp_os.path.dirname(_hp_os.path.abspath(__file__)))
_hp_sys.path.insert(0, _ROOT)
_hp_sys.path.insert(1, _hp_os.path.join(_ROOT, "_work"))
import hulan_path as HP
import io
import os
import re
import sys
import hashlib

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
GO = u"--go" in sys.argv
NL = u"\r\n"
BLK = NL + NL
raw = io.open(HP.SRC, "rb").read()
txt = raw.decode("utf-8-sig")

CUTS = [
    (u"乙三・疊文除（84 之緣）",
     u"坐時「**有月水不淨，污他床褥即捨而去**」即捨而去。",
     u"坐時即「**有月水不淨，污他床褥即捨而去**」。"),
    (u"乙三・半形括號與多引『而』字",
     u"故律之定性不作『失味』而作「**而以下賤惡罵詈之**」。)",
     u"故律之定性不作『失味』之說，而作「**以下賤惡罵詈之**」。）"),
    (u"乙三・粗體之疊與尾之未闔（尼捨墮2 一段）",
     u"。**至於本條，律在尼端但宣其文：「**若比丘尼，衣已竟、迦絺那衣已捨，五衣中若離一一衣異處宿經一夜"
     u"**」——三十捨墮法通篇不別起因緣，已見本章前列之聲明；**故此處之敘事非本條自有之現場，"
     u"乃撮彼二處之文（五衣之名次、僧祇支之譏嫌）而說，讀者宜作如是觀。  ",
     u"。至於本條，律在尼端但宣其文：「**若比丘尼，衣已竟、迦絺那衣已捨，五衣中若離一一衣異處宿經一夜"
     u"**」——三十捨墮法通篇不別起因緣，已見本章前列之聲明。**故此段之敘事非本條自有之現場，"
     u"乃撮彼二處之文（五衣之名次、僧祇支之譏嫌）而說，讀者宜作如是觀。**  "),
    (u"乙三・段界（『質多羅居士』前生真空行）",
     NL + u"  質多羅居士是律中自陳其施之主",
     BLK + u"  質多羅居士是律中自陳其施之主"),
]

bad = 0
for tag, a, _b in CUTS:
    n = txt.count(a)
    if n != 1:
        bad += 1
    print(u"【%s】命中 %d" % (tag, n))
print(u"判｜刀 %d 事・不中 %d" % (len(CUTS), bad))
assert bad == 0, u"有刀不中，未寫檔"

import _simpmap
import _simpdict
try:
    import pairsimp
    WATCH = set(pairsimp.WATCH)
except Exception:
    WATCH = set(u"后台干里面服沉")
SIMP = (set(_simpmap.MAP.keys()) | set(_simpdict.MAP.keys())) - WATCH
n_simp = 0
for tag, _a, b in CUTS:
    for ch in sorted({c for c in (tag + b) if c in SIMP} | {c for c in b if c in u"・"}):
        n_simp += 1
        print(u"✗【%s】禁形『%s』U+%04X" % (tag, ch, ord(ch)))
print(u"自查｜簡形與中黑 命中 %d" % n_simp)
assert n_simp == 0, u"新文有禁形，未寫檔"
for tag, _a, b in CUTS:
    if u"「「" in b or u"」」" in b:
        assert False, u"新文自帶重引號：%s" % tag
    assert b.count(u"**") % 2 == 0, u"新文粗體不雙：%s（%d 枚）" % (tag, b.count(u"**"))

if not GO:
    print(u"（試跑，未寫檔）")
    sys.exit(0)

bk = HP.bakpath(u"r182b3")
io.open(bk, "wb").write(raw)
for tag, a, b in CUTS:
    txt = txt.replace(a, b, 1)
L2 = txt.split(NL)
assert txt.count(u"\r") == len(L2) - 1 == txt.count(u"\n"), u"CRLF 自證失敗"
body = txt.encode("utf-8")
if raw.startswith(b"\xef\xbb\xbf"):
    body = b"\xef\xbb\xbf" + body
io.open(HP.SRC, "wb").write(body)
assert io.open(HP.SRC, "rb").read() == body, u"回讀不合"
print(u"【書】%d 行｜%d B｜sha %s｜備檔 %s" % (
    len(L2), len(body), hashlib.sha256(body).hexdigest()[:12], os.path.basename(bk)))
import hlpara
apx0 = hlpara.apx_of(L2)
cen = hlpara.census(L2, apx0)
ov = [(c, n) for c, n in cen if c > 320 and u"十一條如次" not in L2[n - 1]]
print(u"覆量｜印面段落 %d・逾 320 字（除連綴豁免）%d 段" % (len(cen), len(ov)))
for c, n in ov:
    print(u"  長 L%-5d %d字｜%s" % (n, c, L2[n - 1][:44]))
assert not ov, u"段長仍未合，須再分段"
_odd = [i + 1 for i, s in enumerate(L2) if s.count(u"**") % 2]
print(u"覆量｜粗體標記不雙之行 %d（宜 0）%s" % (len(_odd), _odd[:8]))
assert not _odd, u"粗體不雙，印面必亂——一行之内『**』必成對，單數即未闔或相疊"
