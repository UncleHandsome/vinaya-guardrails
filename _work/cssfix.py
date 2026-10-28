# -*- coding: utf-8 -*-
"""產器 CSS 之加條：以 chr() 構造引號與反斜線，免轉義之厄（本輪兩度自犯之治法）。"""
import ast
import io
import re

P = "_print/build_hulan.py"
Q = chr(34)          # 雙引號
B = chr(92)          # 反斜線
s = io.open(P, encoding="utf-8").read()
lines = s.split(chr(10))
k = [i for i, l in enumerate(lines) if ".apxcover { break-after: page;" in l]
assert len(k) == 1, len(k)
ind = re.match(r"\s*", lines[k[0]]).group(0)
new = [
    ind + Q + B + "nthead { break-after: avoid; }" + B + "n" + Q,
    ind + Q + B + "ntbody tr:last-child { break-after: avoid; }" + B + "n" + Q,
]
lines[k[0] + 1:k[0] + 1] = new
out = chr(10).join(lines)
ast.parse(out)                       # 先驗，後寫
io.open(P, "w", encoding="utf-8", newline=chr(10)).write(out)
print("ok：插入二條 CSS 於 L%d 之後" % (k[0] + 1))
