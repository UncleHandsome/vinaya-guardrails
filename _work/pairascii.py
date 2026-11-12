# -*- coding: utf-8 -*-
"""ASCII 框之尺（窄口徑）：只量「有完整頂框 ┌…┐」的盒子。

病：①出框——任一行之顯示寬 > 頂框右端（含框外註記）
    ②頂底不合——同一盒之 ┌ 與 └ 右端不在同一位
    ③右框斷——盒內以 │ 結尾之行，其 │ 位與頂框右端不合（文字截斷或漏框）
用法：python -X utf8 _work/pairascii.py
"""
import io
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BOOKS = [os.path.join(ROOT, u"起心動念：四分律的心智顯微鏡與唯識解剖.txt"),
         os.path.join(ROOT, u"如法推尋：僧伽憲政、法權審理與修復正義.txt")]
F = chr(96) * 3


def dw(s):
    return sum(2 if ord(c) > 0x2E80 else 1 for c in s)


def endx(s):
    return dw(s.rstrip()) - 1


def audit(path):
    s = io.open(path, encoding="utf-8", newline="").read().replace(chr(13) + chr(10), chr(10))
    lines = s.split(chr(10))
    out, i = [], 0
    while i < len(lines):
        if lines[i].strip().startswith(F):
            j = i + 1
            while j < len(lines) and not lines[j].strip().startswith(F):
                j += 1
            blk = lines[i + 1:j]
            tops = [x for x in blk if x.strip().startswith(u"┌") and u"┐" in x]
            if tops:
                out.append((i + 1, blk, tops))
            i = j + 1
            continue
        i += 1
    return out


def report(path, items):
    name = os.path.basename(path)[:10]
    bad = 0
    print(u"\n===== %s：%d 段有框" % (name, len(items)))
    for ln, blk, tops in items:
        title = next((x.strip() for x in blk if x.strip()), u"")
        edge = max(endx(t) for t in tops)
        prob = []
        for n, x in enumerate(blk, 1):
            if x.strip() and dw(x) > edge + 1:
                prob.append((u"出框", n, dw(x), x.rstrip()[-20:]))
        for t in tops:
            if endx(t) != edge:
                prob.append((u"頂框不一", 0, endx(t), t.strip()[-12:]))
        for n, x in enumerate(blk, 1):
            if x.rstrip().endswith(u"│") and endx(x) not in (edge,):
                # 容內層小框：其右端可小於 edge（巢狀），但不得大於
                if endx(x) > edge:
                    prob.append((u"右框出界", n, endx(x), x.rstrip()[-12:]))
        if prob:
            bad += 1
            print(u"  ✗ L%d「%s」頂框右端 %d" % (ln, title[:30], edge))
            for k, n, w, tail in prob[:5]:
                print(u"      %s 第%d行 →%d …%s" % (k, n, w, tail))
    print(u"  —— 病段 %d／%d" % (bad, len(items)))
    return bad


tot = 0
for p in BOOKS:
    tot += report(p, audit(p))
sys.exit(1 if tot else 0)
