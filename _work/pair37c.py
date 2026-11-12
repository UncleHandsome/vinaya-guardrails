# -*- coding: utf-8 -*-
"""第三十七波・D2：重排卷一『解牛雙案』兩張圖——框寬收到內容寬（顯示寬 ≤ 44 格），
以消 6.91pt 之極端縮字。內容一字不動，只重畫框與補白。

用法：python -X utf8 _work/pair37c.py [--write]
"""
import hashlib
import io
import os
import shutil
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
J1 = os.path.join(ROOT, u"起心動念：四分律的心智顯微鏡與唯識解剖.txt")
BAK = os.path.join(ROOT, "_archive", u"備份", u"AI清理前")
WRITE = "--write" in sys.argv
F = chr(96) * 3
CR = chr(13) + chr(10)


def dw(s):
    n = 0
    for ch in s:
        o = ord(ch)
        n += 2 if (0x1100 <= o <= 0x115F or 0x2E80 <= o <= 0xA4CF or
                   0xAC00 <= o <= 0xD7A3 or 0xF900 <= o <= 0xFAFF or
                   0xFE30 <= o <= 0xFE4F or 0xFF00 <= o <= 0xFF60 or
                   0xFFE0 <= o <= 0xFFE6 or 0x20000 <= o <= 0x3FFFD) else 1
    return n


def rebuild(block):
    """block：fence 內之行（不含 fence）。回新行。"""
    body = []
    for ln in block:
        t = ln.rstrip()
        if t.startswith(u"│"):
            inner = t[1:]
            if inner.endswith(u"│"):
                inner = inner[:-1]
            body.append(inner.strip())
    w = min(44, max(dw(x) for x in body) + 2)
    out = []
    for ln in block:
        t = ln.rstrip()
        if t.startswith(u"│"):
            inner = t[1:]
            if inner.endswith(u"│"):
                inner = inner[:-1]
            inner = inner.strip()
            pad = w - 1 - dw(inner)
            out.append(u"│ " + inner + u" " * max(0, pad) + u"│")
        elif t.startswith(u"┌"):
            out.append(u"┌" + u"─" * w + u"┐")
        elif t.startswith(u"├"):
            out.append(u"├" + u"─" * w + u"┤")
        elif t.startswith(u"└"):
            out.append(u"└" + u"─" * w + u"┘")
        else:
            out.append(ln)
    return out, w


b = open(J1, "rb").read()
s = b.decode("utf-8")
pos, done = 0, 0
while True:
    i = s.find(u"解牛雙案的心智發動鏈對照", pos)
    if i < 0:
        break
    a = s.rfind(F, 0, i)
    b2 = s.find(F, i)
    seg = s[a:b2].split(CR)
    opener = seg[0]
    closer = seg[-1]
    new_body, w = rebuild(seg[1:-1])
    s = s[:a] + opener + CR + CR.join(new_body) + CR + closer + s[b2:]
    print(u"圖 %d：框寬 %d 格・行 %d" % (done + 1, w, len(new_body)))
    done += 1
    pos = a + len(opener) + sum(len(x) + 2 for x in new_body) + len(closer)

if done != 2:
    raise SystemExit(u"✗ 應重排 2 圖，實得 %d" % done)

nb = s.encode("utf-8")
print(u"%s｜%s → %s｜%d → %d B"
      % (os.path.basename(J1), hashlib.sha256(b).hexdigest()[:12],
         hashlib.sha256(nb).hexdigest()[:12], len(b), len(nb)))
if nb.count(b"\r\n") != b.count(b"\r\n"):
    raise SystemExit(u"✗ 換行數變動")
if WRITE:
    if not os.path.isdir(BAK):
        os.makedirs(BAK)
    shutil.copyfile(J1, os.path.join(BAK, os.path.basename(J1) + ".pre_a37c"))
    with open(J1, "wb") as f:
        f.write(nb)
    print(u"已落盤（備份 .pre_a37c）")
else:
    print(u"乾跑：未寫檔")
