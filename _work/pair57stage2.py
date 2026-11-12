# -*- coding: utf-8 -*-
"""五部律升級第二階：十七眾同緣異案＋五部名相對譯初編。"""
import io
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F2 = os.path.join(ROOT, u"如法推尋：僧伽憲政、法權審理與修復正義.txt")
BAK = os.path.join(ROOT, "_archive", u"備份", u"AI清理前")
GEN = os.path.join(ROOT, u"根本說一切有部律", u"41-50原文.txt")
WRITE = "--write" in sys.argv
NL = chr(13) + chr(10)
DISC = u"*（部派之鏡，不充本律逐字，不入百零二案之帳；引文已就本地語料覆核。）*"

CASE = [
    u"> **〔同緣異案・十七眾〕** 《四分律》卷第三十三至三十四記十七群童子出家，中夜啼哭，佛制年滿二十方受大戒；根本說一切有部《根本說一切有部毘奈耶》卷第四十一記同一十七眾為六眾以藥叉相嚇，佛制「**若自恐怖、若教人恐怖他苾芻，下至戲笑者，波逸底迦**」。**同一事件羣，兩部各立一法**：四分所治者，未成年入僧之**責任能力**；根有所治者，先住者對新學之**恐怖惱害**。非同一案之異判，乃同一緣之兩案；合觀之，則「入僧之門檻」與「入僧後之保護」兩端俱備。" + DISC,
    u"",
]
SECTION = [
    u"### 第五節　五部律名相對譯表（初編）",
    u"",
    u"> 本表就本地五部語料所見之漢譯異名，取四組核心名相並列；未見者如實作「未見」，不以他部之文補之。梵巴原語依學界通行之形，僅供對照，不作逐字之宣稱。",
    u"",
    u"| 名相（巴／梵） | 四分 | 五分 | 十誦 | 僧祇 | 根有 |",
    u"|---|---|---|---|---|---|",
    u"| **別住**（Parivāsa） | 別住・波利婆沙 | 別住 | 波利婆沙・別住 | 波利婆沙 | 遍住（波利婆沙） |",
    u"| **摩那埵**（Mānatta） | 摩那埵 | 摩那埵 | 摩那埵 | 摩那埵 | 意喜 |",
    u"| **出罪**（Abbhāna） | 出罪・阿浮呵那 | 出罪・阿浮呵那 | 出罪・阿浮呵那 | 出罪・阿浮呵那 | 出罪 |",
    u"| **下意**（Paṭisāraṇīya） | 下意・遮不至白衣家 | 下意 | 下意 | 下意 | 未見 |",
    u"",
    u"**說明**：一、四分「遮不至白衣家」為下意羯磨之別名，見卷四十三等；二、根有以「遍住」譯別住、以「意喜」譯摩那埵，其字形從「摩那」而異寫，不具錄；三、「下意」在根有本地語料未檢得，俟再核，不強補；四、出罪之「阿浮呵那」在五部中之有無不一，表列所見，不作「五部俱同」之宣稱。",
    u"",
]
CASE_ANCHOR = u"### 【制度案卷 108】善現龍王化人受具：非人報障與修道資格的物種底線"
APX_ANCHOR = u"## 附錄四　大乘經論逐字互證表"
QUOTE = u"若自恐怖、若教人恐怖他苾芻，下至戲笑者，波逸底迦。"

raw = io.open(GEN, encoding="utf-8", errors="replace").read().replace(u"\r", u"").replace(u"\n", u"").replace(u"「", u"").replace(u"」", u"")
if QUOTE.replace(u"「", u"").replace(u"」", u"") not in raw:
    raise SystemExit(u"✗ 根有語料未見引文")

body = io.open(F2, encoding="utf-8", newline="").read().replace(NL, u"\n")
if body.count(CASE_ANCHOR) != 1 or body.count(APX_ANCHOR) != 1:
    raise SystemExit(u"✗ 錨不唯一：%d/%d" % (body.count(CASE_ANCHOR), body.count(APX_ANCHOR)))
L = body.split(u"\n")
i = L.index(APX_ANCHOR)
L[i:i] = SECTION
j = L.index(CASE_ANCHOR)
L[j:j] = CASE
text = u"\n".join(L)
print(u"■ 同緣異案 L%d・名相表 L%d" % (j + 1, i + 1))
if not WRITE:
    print(u"\n".join(CASE))
    print()
    print(u"\n".join(SECTION))
    print(u"\n（乾跑：未落盤）")
    raise SystemExit(0)
dst = os.path.join(BAK, os.path.basename(F2) + u".a57stage2")
if not os.path.exists(dst):
    io.open(dst, "wb").write(io.open(F2, "rb").read())
out = text.replace(u"\n", NL).encode("utf-8")
assert out.count(b"\n") == out.count(b"\r\n")
io.open(F2, "wb").write(out)
print(u"已落盤：%s・%d 行" % (os.path.basename(F2), len(L)))
