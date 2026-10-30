# -*- coding: utf-8 -*-
"""十九座部派之鏡：引文前加「化地部」，以標部派（不動引文、不動結構）。"""
import io
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BOOKS = [os.path.join(ROOT, u"起心動念：四分律的心智顯微鏡與唯識解剖.txt"),
         os.path.join(ROOT, u"如法推尋：僧伽憲政、法權審理與修復正義.txt")]
BAK = os.path.join(ROOT, "_archive", u"備份", u"AI清理前")
NL = chr(13) + chr(10)
WRITE = "--write" in sys.argv
OLD = u"《五分律》卷"
NEW = u"化地部《五分律》卷"

total = 0
for fp in BOOKS:
    b = io.open(fp, "rb").read()
    text = b.decode("utf-8").replace(NL, u"\n")
    L = text.split(u"\n")
    n = 0
    for i, line in enumerate(L):
        if line.startswith(u"> **〔部派之鏡・") and OLD in line and NEW not in line:
            L[i] = line.replace(OLD, NEW, 1)
            n += 1
    total += n
    print(os.path.basename(fp), u"改", n, u"處")
    if WRITE and n:
        dst = os.path.join(BAK, os.path.basename(fp) + u".a51m%d" % (1 if u"起心" in fp else 2))
        if not os.path.exists(dst):
            io.open(dst, "wb").write(b)
        out = u"\n".join(L).replace(u"\n", NL).encode("utf-8")
        assert out.count(b"\n") == out.count(b"\r\n")
        io.open(fp, "wb").write(out)
        print(u"  已落盤・%d 行" % len(L))
print(u"合計", total)
