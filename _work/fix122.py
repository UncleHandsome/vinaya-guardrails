# -*- coding: utf-8 -*-
"""第 122 輪・乙案改寫：第十一線表後補「他部之一瞥」一段（五部共喻、異位）。

取證（六典語料）：
  一、四波羅夷之目與「不共住」之罰，五部俱有（四分 35・五分 30・十誦 285・僧祇 8・根有 6）。
  二、多羅樹頭斷則不復生之喻，五部俱見，而所繫不同：
      四分「譬如斷多羅樹心終不復更生長，比丘犯波羅夷亦如是」（波羅夷釋）；
      五分「如斷多羅樹心不可復生」（波羅夷釋）；
      十誦「如多羅樹頭斷更不生不青不長不廣」（為受具足比丘說四墮法）；
      根有「如截多羅樹頭更不復生……故名波羅市迦」（釋名）；
      僧祇「喻如多羅樹頭斷則不生……是五無間罪亦復如是」（喻五無間）。
  三、同詞異指二例：十誦「行道中得施羊毛」；十誦「五賊」指賊家等五不應行處。
"""
import io
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, "_work"))
import hulan_path as HP
import _tk, wufen, shisong, sengqi, genyou

GO = u"--go" in sys.argv
NL = chr(13) + chr(10)
BOOK = HP.SRC
raw0 = io.open(BOOK, encoding="utf-8", newline=u"").read()

# 落筆前先驗所引諸形
assert u"譬如斷多羅樹心終不復更生長" in _tk.VINAYA
assert u"如斷多羅樹心不可復生" in wufen.flat()
assert u"如多羅樹頭斷更不生" in shisong.flat()
assert u"如截多羅樹頭" in genyou.flat()
assert u"喻如多羅樹頭斷則不生" in sengqi.flat()
assert u"行道中得施羊毛" in shisong.flat()
assert u"五不應行處" in shisong.flat()

NOTE = (u"**他部之一瞥。** 此十題皆取五分與本律可對者而列。他部四典，同詞而異指者多——"
        u"十誦「得施」見於「行道中得施羊毛」之文，「五賊」則指賊家等五不應行處——故不強配。"
        u"可先記一事：四波羅夷之目與「不共住」之罰，五部俱有；而多羅樹頭斷則不復生之喻，"
        u"五部亦俱見：四分、五分繫於波羅夷之釋，十誦繫於四墮法之說，"
        u"根有直以之釋「波羅市迦」之名，僧祇則以喻五無間罪。"
        u"同一喻而五處安放不同——**共者在意，不共者在位。**")
assert u"\u30fb" not in NOTE, u"混入 U+30FB"

OLD = NL + NL + u"**現代維度**：比較兩套制度，先分清「硬核」與「筆法」。"
assert raw0.count(OLD) == 1, u"錨 %d" % raw0.count(OLD)
raw = raw0.replace(OLD, NL + NL + NOTE + OLD)

print(u"行 %d → %d｜B %d → %d" % (len(raw0.split(NL)), len(raw.split(NL)),
                                  len(raw0.encode()), len(raw.encode())))
if not GO:
    print(u"（乾跑：未寫檔）")
    sys.exit(0)
bk = HP.bakpath(u"122")
io.open(bk, "wb").write(raw0.encode("utf-8"))
io.open(BOOK, "wb").write(raw.encode("utf-8"))
assert io.open(BOOK, "rb").read().decode("utf-8") == raw
print(u"已入冊｜備份 %s｜回讀全等" % os.path.relpath(bk, HP.ROOT))
