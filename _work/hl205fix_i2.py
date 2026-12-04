# -*- coding: utf-8 -*-
"""第 205 輪 I 案補刀：殘留兩處「怎麼可能」保證句。"""
import io
import os
import sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
import hulan_path as HP  # noqa: E402

GO = u"--go" in sys.argv
L = io.open(HP.SRC, encoding="utf-8", newline="").read().split(u"\r\n")
E = [
    (2268, u"他還怎麼可能去觸犯「偷盜滿五錢」的根本波羅夷死罪？",
     u"他便極難觸犯「偷盜滿五錢」的根本波羅夷死罪。"),
    (4949, u"他在名利與生死關頭，又怎麼可能輕舉妄動？",
     u"他在名利與生死關頭，也較不容易輕舉妄動。"),
]
for ln, old, new in E:
    assert L[ln - 1].count(old) == 1, (ln, old)
print(u"I 補刀 %d 處｜乾跑" % len(E))
for ln, old, new in E:
    print(u"L%-5d %s → %s" % (ln, old[:40], new[:40]))
if not GO:
    sys.exit(0)
bak = HP.bakpath("205i2")
io.open(bak, "wb").write(io.open(HP.SRC, "rb").read())
for ln, old, new in E:
    L[ln - 1] = L[ln - 1].replace(old, new, 1)
out = u"\r\n".join(L)
assert out.count(u"\r") == len(L) - 1 == out.count(u"\n")
io.open(HP.SRC, "wb").write(out.encode("utf-8"))
print(u"✓ 已寫入｜備份 %s" % bak)
