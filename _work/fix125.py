# -*- coding: utf-8 -*-
"""第 125 輪・丙案第二面：第五章案例三末入【五部多棱鏡·人之始】（四面鏡）。

取證（落筆前逐條斷言）：
  四分「人者從初識至後識而斷其命」。
  五分「入母胎已後至四十九日名為似人，過此已後盡名為人」。
  根有「言人者謂於母腹已具六根，所謂眼耳鼻舌身意」；「人胎者謂初入母腹但有三根，謂身命意」。
  巴利「Manussaviggaho nāma yaṁ mātukucchismiṁ paṭhamaṁ cittaṁ uppannaṁ paṭhamaṁ viññāṇaṁ
        pātubhūtaṁ yāva maraṇakālā」。
十誦、僧祇此題未檢得明文——照規矩不書「無」，只書「俟考」。
"""
import io
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, "_work"))
import hulan_path as HP
import _tk, wufen, sengqi, genyou, pali

GO = u"--go" in sys.argv
NL = chr(13) + chr(10)
BOOK = HP.SRC
raw0 = io.open(BOOK, encoding="utf-8", newline=u"").read()

assert _tk.norm(u"人者從初識至後識而斷其命") in _tk.VINAYA
assert wufen.has(u"入母胎已後至四十九日名為似人，過此已後盡名為人")
assert genyou.has(u"言人者謂於母腹已具六根，所謂眼耳鼻舌身意")
assert genyou.has(u"人胎者謂初入母腹但有三根，謂身命意")
assert pali.has(u"Manussaviggaho nāma yaṁ mātukucchismiṁ paṭhamaṁ cittaṁ uppannaṁ paṭhamaṁ viññāṇaṁ pātubhūtaṁ yāva maraṇakālā")

BLOCK = (u"> **【五部多棱鏡·人之始】** 殺戒的對象是「人」，而人從何時算起，四部各有明文。"
         u"四分：『人者從初識至後識而斷其命』。"
         u"五分：『入母胎已後至四十九日名為似人，過此已後盡名為人』。"
         u"根有：『言人者謂於母腹已具六根，所謂眼耳鼻舌身意』——其『人胎』則『初入母腹但有三根，謂身命意』。"
         u"巴利：『Manussaviggaho nāma yaṁ mātukucchismiṁ paṭhamaṁ cittaṁ uppannaṁ paṭhamaṁ viññāṇaṁ pātubhūtaṁ yāva maraṇakālā』——初識現前，至死為限。"
         u"同一條命，四把尺：初識至後識、四十九日、六根具足、初心起。十誦、僧祇此題俟考。")
assert u"\u30fb" not in BLOCK, u"混入 U+30FB"

HEAD = u"#### 案例四：第四波羅夷·大妄語戒"
OLD = NL + NL + u"---" + NL + NL + HEAD
assert raw0.count(OLD) == 1, u"錨 %d" % raw0.count(OLD)
raw = raw0.replace(OLD, NL + NL + BLOCK + NL + NL + u"---" + NL + NL + HEAD)

print(u"行 %d → %d｜B %d → %d" % (len(raw0.split(NL)), len(raw.split(NL)),
                                  len(raw0.encode()), len(raw.encode())))
if not GO:
    print(u"（乾跑：未寫檔）")
    sys.exit(0)
bk = HP.bakpath(u"125")
io.open(bk, "wb").write(raw0.encode("utf-8"))
io.open(BOOK, "wb").write(raw.encode("utf-8"))
assert io.open(BOOK, "rb").read().decode("utf-8") == raw
print(u"已入冊｜備份 %s｜回讀全等" % os.path.relpath(bk, HP.ROOT))
