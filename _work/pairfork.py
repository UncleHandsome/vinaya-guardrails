# -*- coding: utf-8 -*-
"""分岔圖之橫枝重接：凡圍欄內同時有 ┴ 與 ▼ 者，依 ▼ 之實位與軸 │ 之實位，
重畫其上之橫枝（┌ … ┬ … ┴ … ┐），使命題之枝與所分之欄對齊。

用法：python -X utf8 _work/pairfork.py [--write]
"""
import hashlib
import io
import os
import shutil
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BOOKS = [os.path.join(ROOT, u"起心動念：四分律的心智顯微鏡與唯識解剖.txt"),
         os.path.join(ROOT, u"如法推尋：僧伽憲政、法權審理與修復正義.txt")]
BAK = os.path.join(ROOT, "_archive", u"備份", u"AI清理前")
WRITE = "--write" in sys.argv
F = chr(96) * 3


def dw(s):
    return sum(2 if ord(c) > 0x2E80 else 1 for c in s)


def pos(s):
    out, x = [], 0
    for c in s:
        out.append(x)
        x += 2 if ord(c) > 0x2E80 else 1
    return out


def rebuild_line(line, marks):
    """marks：{col: char}；以空白鋪底後置字（全部為寬一字符）。"""
    n = max(marks) + 1
    a = [u" "] * n
    for c, ch in marks.items():
        a[c] = ch
    # 保留行首原有的前導空白（已含於 col）
    return u"".join(a).rstrip()


tot = 0
for path in BOOKS:
    b = open(path, "rb").read()
    s = b.decode("utf-8")
    lines = s.split(chr(13) + chr(10))
    hit = 0
    i = 0
    while i < len(lines):
        if lines[i].strip().startswith(F):
            j = i + 1
            while j < len(lines) and not lines[j].strip().startswith(F):
                j += 1
            blk = lines[i + 1:j]
            for n in range(len(blk)):
                if u"▼" not in blk[n]:
                    continue
                vpos = [p for k, c in enumerate(blk[n]) if c == u"▼" for p in [pos(blk[n])[k]]]
                if len(vpos) < 2:
                    continue
                # 往上找最近的橫枝（含 ┴）
                m = n - 1
                while m > 0 and u"┴" not in blk[m]:
                    m -= 1
                if m <= 0 or u"┴" not in blk[m] or blk[m].lstrip().startswith(u"├"):
                    continue
                # 軸：橫枝上方最近的單 │
                ax = None
                k = m - 1
                while k >= 0:
                    ps = pos(blk[k])
                    cand = [p for q, c in enumerate(blk[k]) if c == u"│" for p in [ps[q]]]
                    if len(cand) == 1:
                        ax = cand[0]
                        break
                    if cand:
                        ax = cand[0]
                        break
                    k -= 1
                if ax is None:
                    continue
                # 只在橫枝端點與箭頭不合時才重畫
                ps_m = pos(blk[m])
                bp = [p for q, c in enumerate(blk[m]) if c in u"┌┐" for p in [ps_m[q]]]
                if len(bp) >= 2 and abs(bp[0] - min(vpos)) <= 2 and abs(bp[-1] - max(vpos)) <= 2:
                    continue
                if max(max(vpos), ax) > 100:
                    continue
                cols = sorted(set(vpos) | {ax})
                marks = {cols[0]: u"┌", cols[-1]: u"┐", ax: u"┴"}
                for c in cols[1:-1]:
                    marks.setdefault(c, u"┬")
                new = rebuild_line(blk[m], marks)
                if new != blk[m].rstrip():
                    print(u"%s L%d：橫枝 %d→%d 格"
                          % (os.path.basename(path)[:8], i + 1 + m + 1, dw(blk[m]), dw(new)))
                    blk[m] = new
                    hit += 1
            lines[i + 1:j] = blk
            i = j + 1
            continue
        i += 1
    tot += hit
    if hit:
        s2 = (chr(13) + chr(10)).join(lines)
        nb = s2.encode("utf-8")
        print(u"  %s｜%s → %s｜%d 處"
              % (os.path.basename(path), hashlib.sha256(b).hexdigest()[:12],
                 hashlib.sha256(nb).hexdigest()[:12], hit))
        if WRITE:
            if not os.path.isdir(BAK):
                os.makedirs(BAK)
            shutil.copyfile(path, os.path.join(BAK, os.path.basename(path) + ".pre_a42"))
            with open(path, "wb") as f:
                f.write(nb)

print(u"\n合計 %d 處%s" % (tot, u"（已落盤）" if WRITE else u"（乾跑）"))
