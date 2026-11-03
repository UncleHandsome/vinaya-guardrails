# -*- coding: utf-8 -*-
"""第 146 輪・刀四：本律之文改歸「」式樣（『』只屬他部與非逐字——凡例之约）。

K2 內三處律文與 K1 一處問語，前刀俱置於『』；其文既連寫見於《四分律》，形亦當從「」。
『與學』『學悔』非律文（後世律家之名），仍留『』不誤。
"""
import io
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
import hulan_path as HP
import _simpmap as SM
import _simpdict as SD

MAP = dict(SD.MAP)
MAP.update(SM.MAP)
CUTS = [
    (u"K4a・問語歸形", u"之一問：『何者等正覺修梵行，佛法久住？何者不久住？』",
     u"之一問：「何者等正覺修梵行，佛法久住？何者不久住？」"),
    (u"K4b・覆藏之文", u"難提比丘於死馬所行不淨，『都無覆藏心』", u"難提比丘於死馬所行不淨，「都無覆藏心」"),
    (u"K4c・羯磨之宣", u"世尊集僧告言：『**僧今與難提比丘波羅夷戒白四羯磨**。』",
     u"世尊集僧告言：**「僧今與難提比丘波羅夷戒白四羯磨。」**"),
    (u"K4d・乞詞之文", u"（其乞詞曰：『我難提比丘犯不凈行，都無覆藏心，今從僧乞波羅夷戒』）",
     u"（其乞詞曰：「我難提比丘犯不凈行，都無覆藏心，今從僧乞波羅夷戒」）"),
]
raw = io.open(HP.SRC, "rb").read()
txt = raw.decode("utf-8-sig").replace("\r\n", "\n")
bad = []
for who, a, b in CUTS:
    n = txt.count(a)
    print(u"%-14s｜錨命中 %d" % (who, n))
    if n != 1:
        bad.append((who, n))
NEW = u"".join(b for _w, _a, b in CUTS)
simp = sorted({c for c in NEW if c in MAP})
print(u"禁形｜U+30FB %d・簡形 %d 枚：%s" % (NEW.count(u"\u30fb"), len(simp), u"".join(simp) or u"無"))
if simp or NEW.count(u"\u30fb"):
    bad.append(u"字形")
print(u"現況｜『都無覆藏心』%d・『與學』%d・『學悔』%d（後二者須仍在）" % (
    txt.count(u"『都無覆藏心』"), txt.count(u"『與學』"), txt.count(u"『學悔』")))
if bad:
    print(u"停刀｜%s" % bad)
    sys.exit(1)
print(u"校目｜俱中%s" % (u"（乾跑）" if u"--go" not in sys.argv else u""))
if u"--go" in sys.argv:
    t2 = txt
    for _w, a, b in CUTS:
        t2 = t2.replace(a, b, 1)
    out = t2.replace("\n", "\r\n").encode("utf-8")
    io.open(HP.bakpath(u"r146b"), "wb").write(raw)
    io.open(HP.SRC, "wb").write(out)
    assert io.open(HP.SRC, "rb").read() == out, u"復讀不合"
    print(u"落刀｜位元組 %d→%d" % (len(raw), len(out)))
