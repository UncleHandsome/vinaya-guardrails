# -*- coding: utf-8 -*-
"""第四十一波：解牛雙案之解剖層改作「慈悲／盜心」分岔圖（一圖代兩卡）。

用法：python -X utf8 _work/pairox.py [--write]
"""
import hashlib
import io
import os
import shutil
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BOOK = os.path.join(ROOT, u"起心動念：四分律的心智顯微鏡與唯識解剖.txt")
BAK = os.path.join(ROOT, "_archive", u"備份", u"AI清理前")
WRITE = "--write" in sys.argv
F = chr(96) * 3
CR = chr(13) + chr(10)


def dw(s):
    return sum(2 if ord(c) > 0x2E80 else 1 for c in s)


COL_L, COL_R = 2, 38
LEFT = [
    u"【第一位比丘：慈心放生】",
    u"· 所緣境：見牛跪泣哀鳴",
    u"· 作意：緣彼將被屠之苦",
    u"· 勝思：純粹不害之慈心",
    u"· 事後：放牛入山，安詳",
    u"佛問：「汝以何心？」",
    u"自白：「以慈心，無盜意！」",
    u"裁決：「無犯，不應作！」",
    u"（正理四・第三值）",
]
RIGHT = [
    u"【第二位比丘：盜心牽走】",
    u"· 所緣境：四下無人，牛肥可圖",
    u"· 作意：此牛於我有大利益",
    u"· 勝思：排他佔有之盜心",
    u"· 事後：牽行數百步，生悔放還",
    u"佛問：「汝以何心？」",
    u"自白：「以盜心！」",
    u"裁決：「滿五錢，離處，波羅夷」",
    u"（第二波羅夷・盜戒既遂）",
]
wl = max(dw(x) for x in LEFT)
wr = max(dw(x) for x in RIGHT)
Lc = COL_L + wl // 2
Rc = COL_R + wr // 2
Ax = (Lc + Rc) // 2


def two(a, b):
    """左欄置 a、右欄置 b；a 可為空。"""
    if not a:
        return u" " * COL_R + b
    return a + u" " * (COL_R - COL_L - dw(a)) + b


L = []
L.append(u"【解剖層：一念分岔——慈悲與盜心】")
L.append(u"")
L.append(u" " * (Ax - 8) + u"所緣境：牛雙膝下跪、流淚哀鳴")
L.append(u" " * Ax + u"│")
L.append(u" " * Lc + u"┌" + u"─" * (Ax - Lc - 1) + u"┴" + u"─" * (Rc - Ax - 1) + u"┐")
L.append(u" " * Lc + u"▼" + u" " * (Rc - Lc - 1) + u"▼")
for a, b in zip(LEFT, RIGHT):
    L.append(u" " * COL_L + two(a, b))
L.append(u" " * Lc + u"│" + u" " * (Rc - Lc - 1) + u"│")
L.append(u" " * Lc + u"▼" + u" " * (Rc - Lc - 1) + u"▼")
L.append(u" " * COL_L + u"一念之差，罪相天壤：心淨則無犯，心染則成業。")

for x in L:
    if dw(x) > 72:
        raise SystemExit(u"✗ 行逾 72：%d｜%s" % (dw(x), x))
    if x.count(u"│") > 2:
        raise SystemExit(u"✗ 框線異常：%s" % x)

new_fence = F + u"text" + CR + CR.join(L) + CR + F

b = open(BOOK, "rb").read()
s = b.decode("utf-8")
i1 = s.index(u"解牛雙案的心智發動鏈對照")
a1 = s.rfind(F, 0, i1)
i2 = s.index(u"解牛雙案的心智發動鏈對照", i1 + 5)
a2 = s.rfind(F, 0, i2)
b2 = s.find(F, i2) + len(F)
seg = s[a1:b2]
print(u"舊段 %d 字・fence %d 個" % (len(seg), seg.count(F) // 2))
s2 = s[:a1] + new_fence + s[b2:]
nb = s2.encode("utf-8")
if (nb.count(b"\n") - nb.count(b"\r\n")) != (b.count(b"\n") - b.count(b"\r\n")):
    raise SystemExit(u"✗ 裸 LF")
print(u"新圖 %d 行・最大寬 %d" % (len(L), max(dw(x) for x in L)))
print(u"%s｜%s → %s｜%d → %d B"
      % (os.path.basename(BOOK), hashlib.sha256(b).hexdigest()[:12],
         hashlib.sha256(nb).hexdigest()[:12], len(b), len(nb)))
if WRITE:
    if not os.path.isdir(BAK):
        os.makedirs(BAK)
    shutil.copyfile(BOOK, os.path.join(BAK, os.path.basename(BOOK) + ".pre_a41"))
    with open(BOOK, "wb") as f:
        f.write(nb)
    print(u"已落盤（備份 .pre_a41）")
else:
    for x in L:
        print(x)
    print(u"乾跑：未寫檔")
