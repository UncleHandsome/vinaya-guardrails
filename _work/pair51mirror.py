# -*- coding: utf-8 -*-
"""化地部鏡像第十批：受戒諸型（卷第一・卷第十一）➔ 卷二第四章末。"""
import io
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F2 = os.path.join(ROOT, u"如法推尋：僧伽憲政、法權審理與修復正義.txt")
BAK = os.path.join(ROOT, "_archive", u"備份", u"AI清理前")
WUF = os.path.join(ROOT, u"五分律")
WRITE = "--write" in sys.argv
NL = chr(13) + chr(10)
DISC = u"*（部派之鏡，不充本律逐字，不入百零二案之帳；引文已就本地語料覆核。）*"
ANCHOR = u"### 【本章章末指針：門檻是慈悲的濾網】"
LINES = [
    u"> **〔部派之鏡・受戒諸型〕** 《五分律》卷第一云：「**比丘者：乞比丘、持壞色割截衣比丘、破惡比丘、實比丘、堅固比丘、見過比丘、一語受戒比丘、二語受戒比丘、三語受戒比丘、善來受戒比丘、如法白四羯磨受戒比丘，是名比丘。**」卷第十一云：「**不應一語、二語、三語授戒！……不應作善來比丘授戒！**」又云：「**今聽汝等與比丘授戒，應作白四羯磨授。**」又云：「**若未制前得名受具足戒，制後不名受具足戒。**」",
    u">",
    u"> 此部列比丘之**十一型**：前六以德相名，後五以受戒之式名。佛制之後，一語、二語、三語、善來皆不許弟子復用，唯聽白四羯磨；然「未制前」所受者，仍名具足戒——**法不溯及既往，制後則歸一**。本節所論主體資格與責任能力，於此得部派之參照：**比丘之名，非自稱而有，乃由僧羯磨而成；白四者，定型之式也**。" + DISC,
    u"",
]
QUOTES = [
    u"比丘者：乞比丘、持壞色割截衣比丘、破惡比丘、實比丘、堅固比丘、見過比丘、一語受戒比丘、二語受戒比丘、三語受戒比丘、善來受戒比丘、如法白四羯磨受戒比丘，是名比丘。",
    u"不應一語、二語、三語授戒！",
    u"不應作善來比丘授戒！",
    u"今聽汝等與比丘授戒，應作白四羯磨授。",
    u"若未制前得名受具足戒，制後不名受具足戒。",
]
APX_ANCHOR = u"| **邊地五人** | 卷二十一 | 「**聽阿濕波阿雲頭國及一切邊地少比丘處，持律五人授具足戒**」——邊地少僧之受戒開緣；並開重底革屣、皮敷臥具、日日洗浴等。 |"
APX_ROW = u"| **受戒諸型** | 卷一・卷十一 | 「**比丘者：乞比丘……如法白四羯磨受戒比丘，是名比丘**」——十一型；制後唯聽白四，未制前所受仍名具足。 |"

corpus = u""
for fn in sorted(os.listdir(WUF)):
    if fn.endswith(".txt"):
        t = io.open(os.path.join(WUF, fn), encoding="utf-8", errors="replace").read()
        corpus += t.replace(u"\r", u"").replace(u"\n", u"").replace(u"||", u"")
for q in QUOTES:
    if q not in corpus:
        raise SystemExit(u"✗ 語料未見：%s" % q[:40])
body = io.open(F2, encoding="utf-8", newline="").read().replace(NL, u"\n")
if body.count(ANCHOR) != 1 or body.count(APX_ANCHOR) != 1:
    raise SystemExit(u"✗ 錨不唯一")
L = body.split(u"\n")
i = L.index(ANCHOR)
L[i:i] = LINES
j = L.index(APX_ANCHOR)
L[j + 1:j + 1] = [APX_ROW]
out_text = u"\n".join(L)
print(u"■ 插受戒諸型於 L%d 前・附錄增一列" % (i + 1))
if not WRITE:
    print(u"\n".join(LINES))
    print(u"\n（乾跑：未落盤）")
    raise SystemExit(0)
dst = os.path.join(BAK, os.path.basename(F2) + u".a50m2")
if not os.path.exists(dst):
    io.open(dst, "wb").write(io.open(F2, "rb").read())
out = out_text.replace(u"\n", NL).encode("utf-8")
assert out.count(b"\n") == out.count(b"\r\n")
io.open(F2, "wb").write(out)
print(u"已落盤：%s・%d 行（備份 %s）" % (os.path.basename(F2), len(L), os.path.basename(dst)))
