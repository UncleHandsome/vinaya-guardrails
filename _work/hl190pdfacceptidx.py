# -*- coding: utf-8 -*-
"""第 190 輪補二・PDF 獨立驗收後更新 MEMORY.md 索引。

先跑 hl190pdfacceptchk（35 合），再以唯一字串更新今態、驗收標記與待推數。
用法：python -X utf8 _work/hl190pdfacceptidx.py [--go]
"""
import hashlib
import io
import os
import subprocess
import sys

_R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
for _p in (_R, os.path.join(_R, "_work")):
    if _p not in sys.path:
        sys.path.insert(0, _p)
import hulan_path as HP
import _simpmap
import _simpdict

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
GO = u"--go" in sys.argv
P = os.path.join(r"C:\Users\lionc\.qoder\projects\C--Users-lionc-OneDrive-----------------\memory", "MEMORY.md")

p = subprocess.run([sys.executable, u"-X", u"utf8", os.path.join(_R, "_work", "hl190pdfacceptchk.py")],
                   capture_output=True, cwd=_R)
out = p.stdout.decode("utf-8", "replace")
print(u"hl190pdfacceptchk rc=%d｜%s" % (p.returncode, out.split(chr(10))[-2:]))
assert p.returncode == 0 and u"35 合・0 不合" in out

OLD_TITLE = u"第 190 輪止（2026-11-26・補印面重建）"
NEW_TITLE = u"第 190 輪止（2026-11-26・補印面重建＋PDF驗收）"
OLD_PUSH = u"**待推二十八筆**（190 止之二十六筆＋重建書・帳兩筆）"
NEW_PUSH = u"**待推二十九筆**（190 補二 PDF 驗收器一提交）"
ANCHOR = u"；**190 查現代學術著作登記"
ADD = (u"；**190 補二・PDF 獨立驗收：兩式 408／408 書籤逐頁命中・"
       u"311／311 目錄三序列一致・結構／字型／幾何零病・`pdfaccept190` 六合・"
       u"事實覆核 35 合**")

raw = io.open(P, "rb").read()
s0 = raw.decode("utf-8")
assert s0.count(chr(13)) == 0 and ADD not in s0
s = s0
for a, b in ((OLD_TITLE, NEW_TITLE), (OLD_PUSH, NEW_PUSH)):
    assert s.count(a) == 1, u"錨須唯一：%s" % a
    s = s.replace(a, b, 1)
assert s.count(ANCHOR) == 1
s = s.replace(ANCHOR, ADD + ANCHOR, 1)
assert s.count(NEW_TITLE) == 1 and s.count(NEW_PUSH) == 1 and s.count(ADD) == 1
assert OLD_TITLE not in s and OLD_PUSH not in s
M = set(_simpmap.MAP) | set(_simpdict.MAP)
bad = [(c, M[c]) for c in NEW_TITLE + NEW_PUSH + ADD if c in M]
print(u"新文簡形：%d %s" % (len(bad), bad))
assert not bad
if not GO:
    print(u"[乾跑] 未寫檔。加 --go 落刀。")
    sys.exit(0)
bak = HP.bakpath(u"idx190pdfaccept", src=P)
io.open(bak, "wb").write(raw)
io.open(P, "wb").write(s.encode("utf-8"))
rb = io.open(P, "rb").read()
assert rb == s.encode("utf-8") and rb.decode("utf-8").count(chr(13)) == 0
print(u"索引驗收態落刀｜%d→%d B・sha %s→%s" % (
    len(raw), len(rb), hashlib.sha256(raw).hexdigest()[:12], hashlib.sha256(rb).hexdigest()[:12]))
print(u"備份 %s" % bak)
