# -*- coding: utf-8 -*-
"""第 192 輪・專案記憶索引更新（唯索引一行）。

先跑 hl192memchk（38 合），再以唯一字串更新今態、三軸標記、十四單與待推數。
用法：python -X utf8 _work/hl192idx.py [--go]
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

p = subprocess.run([sys.executable, u"-X", u"utf8", os.path.join(_R, "_work", "hl192memchk.py")],
                   capture_output=True, cwd=_R)
out = p.stdout.decode("utf-8", "replace")
print(u"hl192memchk rc=%d｜%s" % (p.returncode, out.split(chr(10))[-2:]))
assert p.returncode == 0 and u"38 合・0 不合" in out

REPL = [
    (u"**第 191 輪止（2026-11-26・三盲側）：", u"**第 192 輪止（2026-11-26・源表／T號／矩陣）："),
    (u"**十三單俱綠 296 目**（verify172 43・180 25・181 21・182 24・183 23・184 32・185 31・186 19・187 15・188 15・189 22・190 14・191 12）",
     u"**十四單俱綠 312 目**（verify172 43・180 25・181 21・182 24・183 23・184 32・185 31・186 19・187 15・188 15・189 22・190 14・191 12・192 16）"),
    (u"**待推三十一筆**（190 補二 29＋191 書・尺帳兩筆）", u"**待推三十二筆**（191 止之三十一筆＋192 尺帳一筆）"),
]
ANCHOR = u"；**191 三盲側"
ADD = (u"；**192 三盲側：源表 20／207・T 號 16／8・矩陣 11 組・"
       u"verify192 16 合**")

raw = io.open(P, "rb").read()
s0 = raw.decode("utf-8")
assert s0.count(chr(13)) == 0 and ADD not in s0
s = s0
for a, b in REPL:
    assert s.count(a) == 1, u"錨須唯一：%s" % a
    s = s.replace(a, b, 1)
assert s.count(ANCHOR) == 1
s = s.replace(ANCHOR, ADD + ANCHOR, 1)
assert s.count(u"第 192 輪止（2026-11-26・源表／T號／矩陣）") == 1
assert s.count(u"**十四單俱綠 312 目**") == 1 and s.count(ADD) == 1
assert s.count(u"**待推三十二筆**") == 1 and u"待推三十一筆" not in s
M = set(_simpmap.MAP) | set(_simpdict.MAP)
bad = [(c, M[c]) for c in u"".join(b for _a, b in REPL) + ADD if c in M]
print(u"新文簡形：%d %s" % (len(bad), bad))
assert not bad
if not GO:
    print(u"[乾跑] 未寫檔。加 --go 落刀。")
    sys.exit(0)
bak = HP.bakpath(u"idx192", src=P)
io.open(bak, "wb").write(raw)
io.open(P, "wb").write(s.encode("utf-8"))
rb = io.open(P, "rb").read()
assert rb == s.encode("utf-8") and rb.decode("utf-8").count(chr(13)) == 0
print(u"索引 192 態落刀｜%d→%d B・sha %s→%s" % (
    len(raw), len(rb), hashlib.sha256(raw).hexdigest()[:12], hashlib.sha256(rb).hexdigest()[:12]))
print(u"備份 %s" % bak)
