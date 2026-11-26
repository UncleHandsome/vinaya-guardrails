# -*- coding: utf-8 -*-
"""第 190 輪補・印面重建後更新 MEMORY.md 索引（唯索引一行）。

自證：先跑 hl190rebuildchk（38 合），再以唯一字串替換今態；topic 檔已由 mem190rebuild.py 入帳。
用法：python -X utf8 _work/hl190rebuildidx.py [--go]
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

p = subprocess.run([sys.executable, u"-X", u"utf8", os.path.join(_R, "_work", "hl190rebuildchk.py")],
                   capture_output=True, cwd=_R)
out = p.stdout.decode("utf-8", "replace")
print(u"hl190rebuildchk rc=%d｜%s" % (p.returncode, out.split(chr(10))[-2:]))
assert p.returncode == 0 and u"38 合・0 不合" in out

REPL = [
    (u"**第 190 輪止（2026-11-26）：", u"**第 190 輪止（2026-11-26・補印面重建）："),
    (u"兩式各 257 頁（11-17 20:53／20:55，該次重建已含 183）",
     u"兩式各 257 頁（11-26 08:09／08:12・408 書籤・七檢俱中）"),
    (u"**積輪 7**（184・185・186・187・188・189・190 未出冊；`hlgrid` 紅即此，非病）",
     u"**積輪 0**（190 輪補重建；`hlgrid` 綠）"),
    (u"＋`hlgrid`）", u"；`hlgrid` 綠）"),
    (u"**積輪 7**（184・185・186・187・188・189・190 未出冊，俟「重建」之令）",
     u"**積輪 0**（190 輪補已重建，俟下一令）"),
    (u"**待推二十六筆**（189 止之二十四筆＋本輪書・帳兩筆）",
     u"**待推二十八筆**（190 止之二十六筆＋重建書・帳兩筆）"),
]
ANCHOR = u"；**190 查現代學術著作登記"
ADD = (u"；**190 補・印面重建：影印 7,213,514 B／`7a423c91b271`・"
       u"螢幕 7,214,363 B／`290d044c9ef8`・各 257 頁／408 書籤・七檢俱中・"
       u"字型全嵌・全白頁 0・十二單 282 目・32 尺只餘 `srccchk`**")

raw = io.open(P, "rb").read()
s0 = raw.decode("utf-8")
assert s0.count(chr(13)) == 0 and ADD not in s0
s = s0
for a, b in REPL:
    assert s.count(a) == 1, u"錨須唯一：%s" % a
    s = s.replace(a, b, 1)
assert s.count(ANCHOR) == 1
s = s.replace(ANCHOR, ADD + ANCHOR, 1)
assert s.count(u"**積輪 0**") == 2 and s.count(ADD) == 1
assert u"11-17 20:53" not in s and u"積輪 7" not in s
M = set(_simpmap.MAP) | set(_simpdict.MAP)
bad = [(c, M[c]) for c in ADD + u"".join(b for _a, b in REPL) if c in M]
print(u"新文簡形：%d %s" % (len(bad), bad))
assert not bad
if not GO:
    print(u"[乾跑] 未寫檔。加 --go 落刀。")
    sys.exit(0)
bak = HP.bakpath(u"idx190rebuild", src=P)
io.open(bak, "wb").write(raw)
io.open(P, "wb").write(s.encode("utf-8"))
rb = io.open(P, "rb").read()
assert rb == s.encode("utf-8") and rb.decode("utf-8").count(chr(13)) == 0
print(u"索引重建態落刀｜%d→%d B・sha %s→%s" % (
    len(raw), len(rb), hashlib.sha256(raw).hexdigest()[:12], hashlib.sha256(rb).hexdigest()[:12]))
print(u"備份 %s" % bak)
