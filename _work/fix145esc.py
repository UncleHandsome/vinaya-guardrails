# -*- coding: utf-8 -*-
"""第 145 輪・器刀：正則字串之裸 \\s 補成 \\\\s（語義全同，唯消 PY3.12 之 SyntaxWarning）。

只動雨檔（`gen_appendix.py` L282・`refchk.py` L73）——他檔掃過無警。
不以 r 前綴代之：本冊 u"…" 之式樣一律，雙寫反斜線改動最小且可比對。
"""
import io
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
TARGET = [
    (u"_work/gen_appendix.py", r'"^# 第(.+?)章\s*(.*)$"', r'"^# 第(.+?)章\\s*(.*)$"'),
    (u"_work/refchk.py", r'"^### ([〇零一二三四五六七八九十]+)、\s*(.*)$"',
     r'"^### ([〇零一二三四五六七八九十]+)、\\s*(.*)$"'),
]
srcs, bad = {}, []
for p, a, b in TARGET:
    t = io.open(p, encoding="utf-8").read()
    srcs[p] = t
    print(u"%-24s｜錨命中 %d" % (p, t.count(a)))
    if t.count(a) != 1:
        bad.append((p, t.count(a)))
if bad:
    print(u"停｜%s" % bad)
    sys.exit(1)
print(u"校目｜俱中%s" % (u"（乾跑）" if u"--go" not in sys.argv else u""))
if u"--go" in sys.argv:
    import ast
    for p, a, b in TARGET:
        t2 = srcs[p].replace(a, b, 1)
        io.open(p, "w", encoding="utf-8", newline="\n").write(t2)
        ast.parse(io.open(p, encoding="utf-8").read())
        assert b in io.open(p, encoding="utf-8").read()
    print(u"落刀｜兩檔已改（ast 合）")
