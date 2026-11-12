# -*- coding: utf-8 -*-
"""量卷一『解牛雙案』之兩張圖：行數與最大行寬。"""
import io
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
J1 = os.path.join(ROOT, u"起心動念：四分律的心智顯微鏡與唯識解剖.txt")
F = chr(96) * 3
s = io.open(J1, encoding="utf-8", newline="").read().replace(chr(13) + chr(10), chr(10))
pos = 0
while True:
    i = s.find(u"解牛雙案的心智發動鏈對照", pos)
    if i < 0:
        break
    a = s.rfind(F, 0, i)
    b = s.find(F, i)
    blk = s[a:b].split(chr(10))
    print(u"%d：fence 行 %d・寬 %d・首行 %s" % (s[:i].count(chr(10)) + 1, len(blk),
                                            max(len(x) for x in blk), blk[0][:20]))
    for x in blk[1:5]:
        print(u"    |" + x[:80])
    pos = b + 3
