# -*- coding: utf-8 -*-
"""五部律升級第一階：附錄三第四節「部派之鏡總表（一幹四鏡）」。"""
import io
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F2 = os.path.join(ROOT, u"如法推尋：僧伽憲政、法權審理與修復正義.txt")
BAK = os.path.join(ROOT, "_archive", u"備份", u"AI清理前")
WRITE = "--write" in sys.argv
NL = chr(13) + chr(10)
ANCHOR = u"## 附錄四　大乘經論逐字互證表"
SECTION = [
    u"### 第四節　部派之鏡總表（一幹四鏡）",
    u"",
    u"> 本節為五部律比較法理之總表。主幹仍為 No.1428《四分律》；四鏡為化地部《五分律》、說一切有部《十誦律》、大眾部《摩訶僧祇律》、根本說一切有部《毘奈耶》。五部之外，南傳巴利律為對照索引：本地有戒本、比丘尼戒本、二部分別、犍度、附隨，然《善見律毘婆沙》等注釋書未收，故不引注釋，不作逐字之宣稱。",
    u"",
    u"| 部派 | 律典（大正藏） | 本地語料 | 已立之鏡 | 法理定位 |",
    u"|---|---|---|---|---|",
    u"| **化地部** | 《五分律》No.1421 | 五分律三檔 | 十八鏡＋一卡（產尼差伴） | 隨方毘尼・制度彈性・人道照護 |",
    u"| **說一切有部** | 《十誦律》No.1435 | 十誦律六檔 | 下意三向 | 剛性法統・下意羯磨之實質事由 |",
    u"| **大眾部** | 《摩訶僧祇律》No.1425 | 僧祇律四檔 | 分房隨行 | 大眾共議・同行相攝 |",
    u"| **根本說一切有部** | 《根本說一切有部毘奈耶》 | 根有部七檔 | 恐怖新學 | 精細程序・非語暴力之實體清單 |",
    u"| **分別說部（南傳）** | 巴利律（律藏） | 巴利律六檔 | 未立鏡 | 戒本・分別・犍度・附隨可對照；注釋書本地未收，不引 |",
    u"",
    u"**未列者三**：一者五部戒條總數與條號對照——本地語料未見諸數之明文，須以各律戒本逐條核，今不列未核之數；二者五部同案異判之全面對勘——今僅就各律現有之文立鏡，未見者不強配；三者三欄／夾註版面——現管線為單欄，改版須新產器，候後。**已立之鏡，皆逐字核、卷次以卷題位移定；其不充本律逐字、不入百零二案之帳，一如凡例第九律。**",
    u"",
]

body = io.open(F2, encoding="utf-8", newline="").read().replace(NL, u"\n")
if body.count(ANCHOR) != 1:
    raise SystemExit(u"✗ 錨不唯一：%d" % body.count(ANCHOR))
L = body.split(u"\n")
i = L.index(ANCHOR)
L[i:i] = SECTION
text = u"\n".join(L)
print(u"■ 附錄三第四節插於 L%d 前・%d 行" % (i + 1, len(SECTION)))
if not WRITE:
    print(u"\n".join(SECTION))
    print(u"\n（乾跑：未落盤）")
    raise SystemExit(0)
dst = os.path.join(BAK, os.path.basename(F2) + u".a56apx")
if not os.path.exists(dst):
    io.open(dst, "wb").write(io.open(F2, "rb").read())
out = text.replace(u"\n", NL).encode("utf-8")
assert out.count(b"\n") == out.count(b"\r\n")
io.open(F2, "wb").write(out)
print(u"已落盤：%s・%d 行" % (os.path.basename(F2), len(L)))
