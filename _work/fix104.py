# -*- coding: utf-8 -*-
"""第 104 輪：九種得施一句補實（本律「得施」之名散見而未列其目）。

取證：《四分律》語料「得施」三見——「二部僧得施衣共分」「或有已得施衣處」「眾僧得施物時云何與沙彌分」，
      皆隨文及之，無九門之列；故「只給原則」之後補「『得施』之名散見而未列其目」，使宣稱與實文相符。
"""
import io
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, "_work"))
import hulan_path as HP

GO = u"--go" in sys.argv
NL = chr(13) + chr(10)
BOOK = HP.SRC
raw0 = io.open(BOOK, encoding="utf-8", newline=u"").read()
OLD = u"《四分律》於四方僧物只給原則；《五分律》卷第二十則把「得施」析為九門"
NEW = u"《四分律》於四方僧物只給原則，『得施』之名散見而未列其目；《五分律》卷第二十則把「得施」析為九門"
assert raw0.count(OLD) == 1, u"錨 %d" % raw0.count(OLD)
raw = raw0.replace(OLD, NEW)
print(u"行 %d → %d｜B %d → %d" % (len(raw0.split(NL)), len(raw.split(NL)),
                                  len(raw0.encode()), len(raw.encode())))
if not GO:
    print(u"（乾跑：未寫檔）")
    sys.exit(0)
bk = HP.bakpath(u"104")
io.open(bk, "wb").write(raw0.encode("utf-8"))
io.open(BOOK, "wb").write(raw.encode("utf-8"))
assert io.open(BOOK, "rb").read().decode("utf-8") == raw
print(u"已入冊｜備份 %s｜回讀全等" % os.path.relpath(bk, HP.ROOT))
