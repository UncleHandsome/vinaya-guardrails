# -*- coding: utf-8 -*-
"""五部律升級第三階：四波羅夷條號共同核心（初編）。"""
import io
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F2 = os.path.join(ROOT, u"如法推尋：僧伽憲政、法權審理與修復正義.txt")
BAK = os.path.join(ROOT, "_archive", u"備份", u"AI清理前")
WRITE = "--write" in sys.argv
NL = chr(13) + chr(10)
ANCHOR = u"## 附錄四　大乘經論逐字互證表"
ADD = [
    u"**四波羅夷條號共同核心（初編）**：",
    u"",
    u"| 波羅夷 | 四分 | 五分 | 十誦 | 僧祇 | 根有 |",
    u"|---|---|---|---|---|---|",
    u"| 一・婬 | 1 | 1 | 1 | 1 | 1 |",
    u"| 二・盜 | 2 | 2 | 2 | 2 | 2 |",
    u"| 三・殺 | 3 | 3 | 3 | 3 | 3 |",
    u"| 四・妄語 | 4 | 4 | 4 | 4 | 4 |",
    u"",
    u"**界說**：四波羅夷五部同號、同序；十三僧殘以下，條號與次第未必盡同，須以各律戒本逐條核，今不列。此表只證「共同核心」，不作「五部條號全同」之宣稱。",
    u"",
]

body = io.open(F2, encoding="utf-8", newline="").read().replace(NL, u"\n")
if body.count(ANCHOR) != 1:
    raise SystemExit(u"✗ 錨不唯一：%d" % body.count(ANCHOR))
L = body.split(u"\n")
i = L.index(ANCHOR)
L[i:i] = ADD
text = u"\n".join(L)
print(u"■ 四波羅夷共同核心插於 L%d 前・%d 行" % (i + 1, len(ADD)))
if not WRITE:
    print(u"\n".join(ADD))
    print(u"\n（乾跑：未落盤）")
    raise SystemExit(0)
dst = os.path.join(BAK, os.path.basename(F2) + u".a58uvc")
if not os.path.exists(dst):
    io.open(dst, "wb").write(io.open(F2, "rb").read())
out = text.replace(u"\n", NL).encode("utf-8")
assert out.count(b"\n") == out.count(b"\r\n")
io.open(F2, "wb").write(out)
print(u"已落盤：%s・%d 行" % (os.path.basename(F2), len(L)))
