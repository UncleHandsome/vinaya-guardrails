# -*- coding: utf-8 -*-
"""第 150 輪・重建前之治一：去『這與佛教司法…』行首之四空格（分塊後墮為縮排代碼塊，致 ** 漏印）。"""
import io
import os
import sys
import hashlib

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, u"_work"))
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
import hulan_path as HP
CR = chr(13) + chr(10)

raw = io.open(HP.SRC, "rb").read()
SHA = hashlib.sha256(raw).hexdigest()[:12]
book = raw.decode("utf-8-sig").replace(CR, u"\n").split(u"\n")
KEY = u"這與佛教司法的核心基石"
rows = [(i, l) for i, l in enumerate(book, 1) if KEY in l]
print(u"命中｜%d 行｜%s" % (len(rows), u"、".join(u"L%d(前空白 %d)" % (i, len(l) - len(l.lstrip())) for i, l in rows)))
assert len(rows) == 1
lines = list(book)
i, l = rows[0]
lines[i - 1] = l.strip()
print(u"改前｜%r" % l[:24])
print(u"改後｜%r" % lines[i - 1][:24])
if u"--go" in sys.argv:
    out = CR.join(lines).encode("utf-8")
    io.open(HP.bakpath(u"r150"), "wb").write(raw)
    io.open(HP.SRC, "wb").write(out)
    r = io.open(HP.SRC, "rb").read()
    rr = r.decode("utf-8-sig").replace(CR, u"\n").split(u"\n")
    assert rr[i - 1] == lines[i - 1], u"覆讀不合"
    print(u"落刀｜%d 行・%d B・sha %s→%s" % (len(rr), len(r), SHA, hashlib.sha256(r).hexdigest()[:12]))
else:
    print(u"乾跑")
