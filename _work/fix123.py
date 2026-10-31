# -*- coding: utf-8 -*-
"""第 123 輪・丙案第一面：第五章案例二末入【五部多棱鏡·五錢】。

取證（落筆前逐條斷言）：
  四分「王法不與取幾許物應死」「若取五錢若直五錢物應死」——迦樓比丘答佛問王法。
  五分「人盜齊幾便得死罪」「五錢已上便與死罪」——佛問比丘。
  十誦「盜至五錢若五錢直便與大罪」——阿難於舍衛城問眾人。
  僧祇「減五錢偷蘭遮滿五錢波羅夷」——判例直言。
  巴利「pañcamāsakaṁ vā atirekapañcamāsakaṁ vā agghanakaṁ adinnaṁ」——戒文以價值言之。
"""
import io
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, "_work"))
import hulan_path as HP
import _tk, wufen, shisong, sengqi, genyou, pali

GO = u"--go" in sys.argv
NL = chr(13) + chr(10)
BOOK = HP.SRC
raw0 = io.open(BOOK, encoding="utf-8", newline=u"").read()

# 落筆前逐條取證
for q in (u"王法不與取幾許物應死", u"若取五錢若直五錢物應死"):
    assert _tk.norm(q) in _tk.VINAYA, q
for q in (u"人盜齊幾便得死罪", u"五錢已上便與死罪"):
    assert wufen.has(q), q
assert shisong.has(u"盜至五錢若五錢直便與大罪")
assert sengqi.has(u"減五錢偷蘭遮，滿五錢波羅夷")
assert pali.has(u"pañcamāsakaṁ vā atirekapañcamāsakaṁ vā agghanakaṁ adinnaṁ")

BLOCK = (u"> **【五部多棱鏡·五錢】** 盜戒的死線，五部同為「五錢」，而此數之來歷各異。"
         u"四分：佛問迦樓比丘『王法不與取幾許物應死』，答『若取五錢若直五錢物應死』。"
         u"五分：佛問比丘『人盜齊幾便得死罪』，答『五錢已上便與死罪』。"
         u"十誦：阿難於舍衛城問眾人，答『盜至五錢若五錢直便與大罪』。"
         u"僧祇不以問答起，逕於判例言『減五錢偷蘭遮，滿五錢波羅夷』。"
         u"巴利以價值入戒文：『pañcamāsakaṁ vā atirekapañcamāsakaṁ vā agghanakaṁ adinnaṁ』。"
         u"同一五錢，三典問之王法，一典判之案例，一典寫入戒文——**數同而所據不同。**")
assert u"\u30fb" not in BLOCK, u"混入 U+30FB"

HEAD = u"#### 案例三：第三波羅夷·殺戒"
OLD = NL + NL + u"---" + NL + NL + HEAD
assert raw0.count(OLD) == 1, u"錨 %d" % raw0.count(OLD)
raw = raw0.replace(OLD, NL + NL + BLOCK + NL + NL + u"---" + NL + NL + HEAD)

print(u"行 %d → %d｜B %d → %d" % (len(raw0.split(NL)), len(raw.split(NL)),
                                  len(raw0.encode()), len(raw.encode())))
if not GO:
    print(u"（乾跑：未寫檔）")
    sys.exit(0)
bk = HP.bakpath(u"123")
io.open(bk, "wb").write(raw0.encode("utf-8"))
io.open(BOOK, "wb").write(raw.encode("utf-8"))
assert io.open(BOOK, "rb").read().decode("utf-8") == raw
print(u"已入冊｜備份 %s｜回讀全等" % os.path.relpath(bk, HP.ROOT))
