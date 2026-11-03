# -*- coding: utf-8 -*-
"""第 149 輪・收丙類：凡例立『（祖師之說）』一款・第十九章補一指針。

約：三師（道宣・元照・弘一）之義理事跡語錄，所出俱在『校核之底』六部以外，
    本書但存其說、不掛逐字之式樣；涉戒相者必另出《四分律》原文為據。
尺之職：可執者在式樣——sigchk 甲目（同句有署名而掛「」＋粗體者須連寫於語料）已守，今值 0；
        義理之歸屬非器能判，故不立新尺（第 135 輪之教：尺未立之由須寫明）。
用法：python -X utf8 _work/fix149.py [--go]
"""
import io
import os
import sys
import hashlib

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, u"_work"))
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
import hulan_path as HP
import _simpmap as SM
import _simpdict as SD
MAP = dict(SD.MAP)
MAP.update(SM.MAP)
CR = chr(13) + chr(10)

raw = io.open(HP.SRC, "rb").read()
SHA = hashlib.sha256(raw).hexdigest()[:12]
book = raw.decode("utf-8-sig").replace(CR, u"\n").split(u"\n")
print(u"正本今量｜%d 行・%d B・sha %s" % (len(book), len(raw), SHA))

KUAN = (u"**（祖師之說）** 本書凡及南山道宣、靈芝元照、近代弘一三師之義理、事跡與語錄，"
        u"所出皆在《四分律》以外——南山三大部、元照資持記、弘一全集與後世律家之記載，"
        u"此三者俱不在上文『校核之底』六部之內。故本書於此但存其說，不掛逐字之式樣："
        u"三師之言在書中或作撮述、或作意引，俱屬本書撮意而非逐字；其年代與行誼從通行記載，未及逐覆；"
        u"三師之義（分通大乘、以遮衛性、明其制意）是漢地律學之詮釋，不是《四分律》之文。"
        u"可核者只一件：凡引三師之說而涉戒相者，本書必另出《四分律》之原文為據。"
        u"第十八章章首之題記即守此約之例。")

OLD19 = (u"則在道宣、元照、弘一等一代代律宗巨擘的提煉下，"
         u"為這套系統注入了「四分通大乘」的深邃哲學靈魂，揭示了「以遮衛性」的普遍心理法則")
NEW19 = (u"則在道宣、元照、弘一等一代代律宗巨擘的提煉下，"
         u"為這套系統注入了「四分通大乘」的深邃哲學靈魂，揭示了「以遮衛性」的普遍心理法則"
         u"——然此三者屬漢地律學之詮釋，非律文之說（說詳第十八章與凡例『祖師之說』條）")

bad = []
lines = list(book)

# 一・十九章之指針（先行，免插入後之行號漂移）
hit = [i for i, l in enumerate(lines, 1) if OLD19 in l]
print(u"十九章｜錨命中 %d 行%s" % (len(hit), u"｜L" + u"、L".join(str(x) for x in hit) if hit else u""))
if len(hit) != 1:
    bad.append((u"十九章錨", len(hit)))
else:
    lines[hit[0] - 1] = lines[hit[0] - 1].replace(OLD19, NEW19, 1)

# 二・凡例新款（插於『科學之語』款之後之空行處）
pos = next((i for i, l in enumerate(lines, 1) if l.strip().startswith(u"**（科學之語）**")), 0)
print(u"凡例｜『科學之語』款在 L%d｜其後一行宜空｜今形 %r" % (pos, lines[pos][:10]))
if not pos or lines[pos].strip() != u"":
    bad.append((u"凡例位", pos, lines[pos][:16]))

NEW = KUAN + NEW19
simp = sorted({c for c in NEW if c in MAP})
print(u"禁形｜U+30FB %d・簡形 %s" % (NEW.count(chr(0x30FB)), u"".join(simp) or u"無"))
if simp:
    bad.append((u"簡形", u"".join(simp)))
if NEW.count(chr(0x30FB)):
    bad.append((u"U+30FB", NEW.count(chr(0x30FB))))
if bad:
    print(u"校目｜病：%s｜停刀" % bad)
    sys.exit(1)
if pos:
    lines[pos:pos] = [u"", KUAN]
print(u"插｜新款 %d 字・行數 %d→%d%s" % (len(KUAN), len(book), len(lines),
                                      u"（乾跑）" if u"--go" not in sys.argv else u""))
print(u"新款全文｜%s" % KUAN)
if u"--go" in sys.argv:
    out = CR.join(lines).encode("utf-8")
    io.open(HP.bakpath(u"r149"), "wb").write(raw)
    io.open(HP.SRC, "wb").write(out)
    r = io.open(HP.SRC, "rb").read()
    assert r == out, u"覆讀不合"
    rr = r.decode("utf-8-sig").replace(CR, u"\n").split(u"\n")
    print(u"落刀｜行數 %d・位元組 %d→%d・sha %s→%s" % (
        len(rr), len(raw), len(r), SHA, hashlib.sha256(r).hexdigest()[:12]))
    for n in range(88, 93):
        print(u"   L%-5d|%s|" % (n, rr[n - 1].strip()[:80]))
    m = [i for i, x in enumerate(rr, 1) if u"漢傳大乘佛教" in x]
    for i in m:
        print(u"   L%-5d|%s|" % (i, rr[i - 1][:170]))