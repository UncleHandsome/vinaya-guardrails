# -*- coding: utf-8 -*-
"""第六十八波之測：五部語料之漢譯異名矩陣（只量，不落刀）。

   每詞於五典各計命中數，並取該典實見之形——表列只收實測，未見者如實作「未見」。
   用法：python -X utf8 _work/pair68term.py
"""
import io
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CORPS = [(u"四分", u"原文"), (u"五分", u"五分律"), (u"十誦", u"十誦律"),
         (u"僧祇", u"摩訶僧祇律"), (u"根有", u"根本說一切有部律")]
FLAT = {}
for key, d in CORPS:
    buf = []
    for fn in sorted(os.listdir(os.path.join(ROOT, d))):
        if not fn.endswith(u".txt"):
            continue
        t = io.open(os.path.join(ROOT, d, fn), encoding="utf-8",
                    errors="replace").read().replace(u"\r", u"")
        buf.append(re.sub(u"[「」『』\n]", u"", t))
    FLAT[key] = u"".join(buf)
    print(u"語料 %-4s｜字 %7d" % (key, len(FLAT[key])))

TERMS = [
    (u"波羅夷", [u"波羅夷", u"波羅市迦", u"波羅夜"]),
    (u"僧殘", [u"僧伽婆尸沙", u"僧伽伐尸沙", u"僧殘", u"波尸沙"]),
    (u"偷蘭遮", [u"偷蘭遮", u"渝蘭遮", u"窬蘭遮", u"蘭遮", u"粗罪"]),
    (u"波逸提", [u"波逸提", u"波逸底迦", u"波夜提", u"巴逸底迦"]),
    (u"突吉羅", [u"突吉羅", u"惡作", u"突吉離", u"杜吉羅"]),
    (u"布薩", [u"布薩", u"宿波陀", u"波陀", u"長養"]),
    (u"自恣", [u"自恣", u"隨意", u"自恣日"]),
    (u"安居", [u"安居", u"夏坐", u"坐夏", u"雨安居"]),
    (u"羯磨", [u"羯磨", u"作業", u"羯摩"]),
    (u"求那", [u"求那", u"眾学法", u"眾學法", u"突吉羅法"]),
]
print(u"\n%-8s %s" % (u"名相", u"｜".join(u"%-14s" % k for k, _ in CORPS)))
for lemma, forms in TERMS:
    cells = []
    for k, _ in CORPS:
        per = [(f, FLAT[k].count(f)) for f in forms]
        got = u"・".join(u"%s%d" % (f, c) for f, c in per if c)
        cells.append(got if got else u"未見")
    print(u"%-8s %s" % (lemma, u"｜".join(u"%-14s" % c[:13] for c in cells)))
