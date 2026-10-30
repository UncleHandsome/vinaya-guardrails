# -*- coding: utf-8 -*-
"""第 24 尺：化地部鏡像之引文核（《五分律》語料）。

管轄：【化地部鏡像…】塊內之「」引文（折標點後 ≥10 字者）。
判：每一段須為《五分律》三十卷之連寫子串（以「……」分段）；否則紅並點名。
說明：此欄之引文不加粗體——粗體＋引號之形仍專屬《四分律》，由 hlchk 之戊・壬兩軸守之；
      本尺只守「五分律之文不得出五分律之外」，與四分律語料兩不相混。
用法：python -X utf8 _work/wufenchk.py [-v]
"""
import io
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hulan_path as HP
import wufen

BOOK = HP.SRC
L = io.open(BOOK, encoding="utf-8", newline="").read().split(u"\r\n")
blocks = []
cur = None
for i, l in enumerate(L):
    if l.startswith(u"> **【化地部鏡像"):
        cur = [i + 1, []]
        blocks.append(cur)
    elif cur is not None and not l.startswith(u">"):
        cur = None
    if cur is not None and l.startswith(u">"):
        cur[1].append(l)

n_q = n_bad = 0
bad = []
for ln, lines in blocks:
    for m in re.finditer(u"「([^」]+)」", u"\n".join(lines)):
        q = m.group(1)
        if len(wufen.norm(q)) < 10:
            continue
        n_q += 1
        if not wufen.has(q):
            n_bad += 1
            bad.append((ln, q[:44]))
print(u"子 化地部鏡像：%d 塊・引文 %d 段入閘（五分律無據 %d）" % (len(blocks), n_q, n_bad))
if u"-v" in sys.argv:
    for ln, q in bad:
        print(u"    × L%d｜%s" % (ln, q))
sys.exit(1 if n_bad else 0)
