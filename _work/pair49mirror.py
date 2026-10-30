# -*- coding: utf-8 -*-
"""化地部鏡像第九批：邊地五人（卷二十一）➔ 卷二第二章第一節五人僧之後。"""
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
ANCHOR = u"#### 三、十人僧（Dasavagga·常態法統傳承壇）"
LINES = [
    u"> **〔部派之鏡・邊地五人〕** 《五分律》卷第二十一云：「**從今聽阿濕波阿雲頭國及一切邊地少比丘處，持律五人授具足戒；亦聽有沙石棘刺之處，著重底革屣；亦聽有皮革處，作皮敷臥具；亦聽有須浴處，日日洗浴；若比丘寄衣與餘處比丘，比丘雖先聞知，衣未入手不犯長衣。**」",
    u">",
    u"> 此為**邊地之開緣**：常態十人登壇，邊地少比丘處則五人持律得授；同時開重底革屣、皮敷臥具、日日洗浴、寄衣未入手不犯長衣——**一方之難，一法之量**。本節所論五人僧「自恣與邊地法統」，於此得化地部之逐字；亦與第一章隨方毘尼互證：**佛所制者，遇方而開；開之之權，仍在佛制**。" + DISC,
    u"",
]
QUOTE = u"從今聽阿濕波阿雲頭國及一切邊地少比丘處，持律五人授具足戒；亦聽有沙石棘刺之處，著重底革屣；亦聽有皮革處，作皮敷臥具；亦聽有須浴處，日日洗浴；若比丘寄衣與餘處比丘，比丘雖先聞知，衣未入手不犯長衣。"
APX_ANCHOR = u"| **十二年歸公** | 卷二十一 | 「**若比丘舉衣經十二年，不還取者，應集僧平價，作四方僧用**」——寄衣之時效、估價與補償。 |"
APX_ROW = u"| **邊地五人** | 卷二十一 | 「**聽阿濕波阿雲頭國及一切邊地少比丘處，持律五人授具足戒**」——邊地少僧之受戒開緣；並開重底革屣、皮敷臥具、日日洗浴等。 |"

corpus = u""
for fn in sorted(os.listdir(WUF)):
    if fn.endswith(".txt"):
        t = io.open(os.path.join(WUF, fn), encoding="utf-8", errors="replace").read()
        corpus += t.replace(u"\r", u"").replace(u"\n", u"").replace(u"||", u"")
if QUOTE not in corpus:
    raise SystemExit(u"✗ 語料未見引文")
body = io.open(F2, encoding="utf-8", newline="").read().replace(NL, u"\n")
if body.count(ANCHOR) != 1 or body.count(APX_ANCHOR) != 1:
    raise SystemExit(u"✗ 錨不唯一")
L = body.split(u"\n")
i = L.index(ANCHOR)
L[i:i] = LINES
j = L.index(APX_ANCHOR)
L[j + 1:j + 1] = [APX_ROW]
out_text = u"\n".join(L)
print(u"■ 插邊地五人於 L%d 前・附錄增一列" % (i + 1))
if not WRITE:
    print(u"\n".join(LINES))
    print(u"\n（乾跑：未落盤）")
    raise SystemExit(0)
dst = os.path.join(BAK, os.path.basename(F2) + u".a49m2")
if not os.path.exists(dst):
    io.open(dst, "wb").write(io.open(F2, "rb").read())
out = out_text.replace(u"\n", NL).encode("utf-8")
assert out.count(b"\n") == out.count(b"\r\n")
io.open(F2, "wb").write(out)
print(u"已落盤：%s・%d 行（備份 %s）" % (os.path.basename(F2), len(L), os.path.basename(dst)))
