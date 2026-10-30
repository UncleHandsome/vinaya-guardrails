# -*- coding: utf-8 -*-
"""第 118 輪：巴利表之注腳收窄——比丘一欄已核，尼欄未核。

取證：SuttaCentral 巴利律 Vibhaṅga 之逐條檔（pli-tv-bu-vb-*）——pj 4・ss 13・ay 2・
      np 30・pc 92・pd 4・sk 75 連號俱無缺，as1-7 一檔七條，合 227，與書中表之分項全合。
      尼之 Vibhaṅga 在 SuttaCentral 為合檔（pj 5 檔而含 8 條），不能以此法數，故仍云未校。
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
OLD = u"列為一目（南傳之數出彼方通行本，本書未校原本）："
NEW = (u"列為一目（南傳之數出彼方通行本；比丘一欄已就巴利律藏原典逐篇核其條次，合二百二十七；"
       u"比丘尼一欄仍未校原本）：")
assert raw0.count(OLD) == 1, u"錨 %d" % raw0.count(OLD)
raw = raw0.replace(OLD, NEW)
print(u"行 %d → %d｜B %d → %d" % (len(raw0.split(NL)), len(raw.split(NL)),
                                  len(raw0.encode()), len(raw.encode())))
if not GO:
    print(u"（乾跑：未寫檔）")
    sys.exit(0)
bk = HP.bakpath(u"118")
io.open(bk, "wb").write(raw0.encode("utf-8"))
io.open(BOOK, "wb").write(raw.encode("utf-8"))
assert io.open(BOOK, "rb").read().decode("utf-8") == raw
print(u"已入冊｜備份 %s｜回讀全等" % os.path.relpath(bk, HP.ROOT))
