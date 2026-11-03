# -*- coding: utf-8 -*-
"""第 147 輪記帳之補刀：行數與位元組須帶千分位（第 141 輪之教，今又犯，故成例）。"""
import io
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
D = os.path.expanduser(u"~/.qoder/projects/C--Users-lionc-OneDrive-----------------/memory")
FILES = [os.path.join(D, u"MEMORY.md"), os.path.join(D, u"project-hulan-book-cases.md")]

GO = u"--go" in sys.argv
# 歷輪之帳自有其數形（「6966→7027 行」之類），不通改——只補本輪一節（清掃須分供狀，第 145 輪之教）。
CUT = u"## 第 147 輪（2026-11-03"


def fix(t, tag):
    n0 = len(re.findall(r"(?<![\d,])\d{4,6}(?= 行)", t))
    n1 = len(re.findall(r"(?<![\d,])\d{6}(?= B)", t))
    t2 = re.sub(r"(?<![\d,])(\d{4,6})(?= 行)", lambda m: format(int(m.group(1)), ","), t)
    t2 = re.sub(r"(?<![\d,])(\d{6})(?= B)", lambda m: format(int(m.group(1)), ","), t2)
    print(u"%s｜裸數 行 %d・裸數 B %d｜改後差 %d 字" % (tag, n0, n1, len(t2) - len(t)))
    return t2


for p in FILES:
    t = io.open(p, encoding="utf-8").read()
    if CUT in t:
        i = t.index(CUT)
        t2 = t[:i] + fix(t[i:], os.path.basename(p) + u"・本輪一節")
    else:
        t2 = fix(t, os.path.basename(p))
    for m in re.finditer(u"第 147 輪[止]?：[^・]{0,40}・[^・]{0,20}B", t2):
        print(u"   覆讀｜%s" % m.group(0)[:70])
    print(u"   歷年之帳裸數（不动）｜%d" % len(re.findall(r"(?<![\d,])\d{4,6}(?= 行)", t2[:t2.find(CUT)] if CUT in t2 else u"")))
    if GO and t2 != t:
        io.open(p, "w", encoding="utf-8", newline="\n").write(t2)
        r = io.open(p, encoding="utf-8").read()
        print(u"   覆讀寫後｜裸數 行 %d・裸數 B %d" % (
            len(re.findall(r"(?<![\d,])\d{4,6}(?= 行)", r)),
            len(re.findall(r"(?<![\d,])\d{6}(?= B)", r))))
print(u"%s" % (u"已寫" if GO else u"乾跑"))
