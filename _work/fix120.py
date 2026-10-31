# -*- coding: utf-8 -*-
"""第 120 輪・甲案第一步：凡例增「校核之底」一段（四部語料與各從其語之口徑）。

只動凡例，不入正文；所舉四部與卷數，皆前九輪所實入之語料（十誦 61・僧祇 40・根有 70・巴利六檔）。
篇名舉例亦各從彼典之本語：僧祇作「僧伽婆尸沙」，根有作「波羅市迦」（本地語料實見）。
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

NEW = (u"**（校核之底）** 本書正文所引，今唯四分、五分二典；然比較之業，不當止此。"
       u"校核之底，另備四部：說一切有部《十誦律》（大正藏 T23n1435，六十一卷）、"
       u"大眾部《摩訶僧祇律》（T22n1425，四十卷）、"
       u"根本說一切有部《毘奈耶》與《苾芻尼毘奈耶》（T23n1442、T23n1443，七十卷）、"
       u"上座部《巴利律》（SuttaCentral 巴利律藏原文，含戒本、分別、犍度、附隨）。"
       u"四部今止為校核之底，未入正文；其篇名各異——僧祇作「僧伽婆尸沙」，根有作「波羅市迦」"
       u"——故凡他部之文，皆各從其語，不以四分語套之。")
assert u"\u30fb" not in NEW, u"混入 U+30FB"

OLD = NL + NL + u"**（案例條次之序）**"
assert raw0.count(OLD) == 1, u"錨 %d" % raw0.count(OLD)
raw = raw0.replace(OLD, NL + NL + NEW + NL + NL + u"**（案例條次之序）**")

print(u"行 %d → %d｜B %d → %d" % (len(raw0.split(NL)), len(raw.split(NL)),
                                  len(raw0.encode()), len(raw.encode())))
if not GO:
    print(u"（乾跑：未寫檔）")
    sys.exit(0)
bk = HP.bakpath(u"120")
io.open(bk, "wb").write(raw0.encode("utf-8"))
io.open(BOOK, "wb").write(raw.encode("utf-8"))
assert io.open(BOOK, "rb").read().decode("utf-8") == raw
print(u"已入冊｜備份 %s｜回讀全等" % os.path.relpath(bk, HP.ROOT))
