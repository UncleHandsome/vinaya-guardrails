# -*- coding: utf-8 -*-
"""第 133 輪收尾之器：於 memsimp.py 頭注補一句口徑盲點（指針指向 memsimp2），不動其行為。"""
import ast
import io
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
F = u"_work/memsimp.py"
NOTE = (u"# 本器口徑有盲：字表只取 _simpmap 一張（58 字，孤立簡形），且引號內免較——\n"
        u"# 故新撰句內之簡形 U+987B（須之簡）歷輪逃報。全表（與 _simpdict 合一）自掃與逐枚改法見 memsimp2。\n")
t = io.open(F, encoding="utf-8").read()
ANCHOR = u"import _simpmap as _SM"
assert t.count(ANCHOR) == 1, u"錨不唯一：%d" % t.count(ANCHOR)
assert u"memsimp2" not in t, u"已補過"
t2 = t.replace(ANCHOR, NOTE + ANCHOR)
ast.parse(t2)
if u"--go" in sys.argv:
    io.open(F, "w", encoding="utf-8", newline="\n").write(t2)
    r = io.open(F, encoding="utf-8").read()
    ast.parse(r)
    print(u"落刀｜%s" % (u"復讀 ast 合" if u"memsimp2" in r else u"未見注"))
    for ln in r.split("\n")[6:12]:
        print(u"  %s" % ln)
    print(u"目驗碼位｜%s" % u" ".join(u"%s=U+%04X" % (c, ord(c)) for c in u"須簡形引號兩字典盲"))
else:
    print(u"乾跑｜注 %d 字・新增 %d 行" % (len(NOTE), t2.count("\n") - t.count("\n")))
