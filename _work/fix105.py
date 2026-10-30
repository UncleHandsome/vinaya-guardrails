# -*- coding: utf-8 -*-
"""第 105 輪：鏡像短引三處歸實。

一・反教調象：「聽反話」乃本書之義撮，兩典俱無其文——去引號。
二・單提補遺：《四分律》捨墮第三十之戒文作「若比丘斷僧物而自入己者」；原引「迴僧物入己」非其文
    （「迴與餘人」乃化地部單提之語），改引戒文。
三・准入之例外：「既生之後」乃本書之標目，非兩典之文——去引號。
"""
import io
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, "_work"))
import hulan_path as HP
import _tk

GO = u"--go" in sys.argv
NL = chr(13) + chr(10)
BOOK = HP.SRC
raw0 = io.open(BOOK, encoding="utf-8", newline=u"").read()
raw = raw0
LOG = []


def rep(tag, old, new):
    global raw
    c = raw.count(old)
    assert c == 1, u"%s：錨 %d" % (tag, c)
    raw = raw.replace(old, new)
    LOG.append(tag)


rep(u"一・聽反話去引", u"七日之內教象「聽反話」——", u"七日之內教象聽反話——")
rep(u"二・捨墮三十引戒文", u"捨墮第三十「迴僧物入己」守其重者",
    u"捨墮第三十「" + u"斷僧物而自入己" + u"」守其重者")
rep(u"三・既生之後去引", u"化地部補「既生之後」於後", u"化地部補既生之後於後")

assert u"斷僧物而自入己" in _tk.VINAYA, u"四分律無此形"
print(u"共 %d 刀" % len(LOG))
for t in LOG:
    print(u"  " + t)
L0, L1 = raw0.split(NL), raw.split(NL)
print(u"行 %d → %d｜B %d → %d" % (len(L0), len(L1), len(raw0.encode()), len(raw.encode())))
if not GO:
    print(u"（乾跑：未寫檔）")
    sys.exit(0)
bk = HP.bakpath(u"105")
io.open(bk, "wb").write(raw0.encode("utf-8"))
io.open(BOOK, "wb").write(raw.encode("utf-8"))
assert io.open(BOOK, "rb").read().decode("utf-8") == raw
print(u"已入冊｜備份 %s｜回讀全等" % os.path.relpath(bk, HP.ROOT))
