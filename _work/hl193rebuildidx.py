# -*- coding: utf-8 -*-
"""第 193 輪補・印面重建後更新 MEMORY.md 索引。

先跑 hl193rebuildchk（41 合），再以唯一字串更新今態、新 PDF、積輪與待推數。
用法：python -X utf8 _work/hl193rebuildidx.py [--go]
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

p = subprocess.run([sys.executable, u"-X", u"utf8", os.path.join(_R, "_work", "hl193rebuildchk.py")],
                   capture_output=True, cwd=_R)
out = p.stdout.decode("utf-8", "replace")
print(u"hl193rebuildchk rc=%d｜%s" % (p.returncode, out.split(chr(10))[-2:]))
assert p.returncode == 0 and u"41 合・0 不合" in out

REPL = [
    (u"**第 192 輪止（2026-11-26・源表／T號／矩陣）：", u"**第 193 輪止（2026-11-26・印面重建）："),
    (u"兩式仍各 257 頁（11-26 08:09／08:12・408 書籤・七檢俱中；本輪未重建）",
     u"兩式各 257 頁（11-26 12:37／12:38・408 書籤・七檢俱中）"),
    (u"**積輪 1**（191 輪書身已改、PDF 未重建；`hlgrid` 紅即此）",
     u"**積輪 0**（193 輪補重建；`hlgrid` 綠）"),
    (u"・32 尺（紅唯 `srccchk`〔九項俱在雙子星 `pair*.py`，依前裁不碰〕＋`hlgrid`〔積輪 1〕）",
     u"・32 尺（紅唯 `srccchk`〔九項俱在雙子星 `pair*.py`，依前裁不碰〕；`hlgrid` 綠）"),
    (u"③**積輪 1**（191 輪已改書，俟「重建」之令）", u"③**積輪 0**（193 輪補已重建，俟下一令）"),
    (u"**待推三十二筆**（191 止之三十一筆＋192 尺帳一筆）", u"**待推三十三筆**（192 止之三十二筆＋193 重建尺帳一筆）"),
]
ANCHOR = u"；**192 三盲側"
ADD = (u"；**193 補・印面重建：影印 7,213,579 B／`56f91b7d92a5`・"
       u"螢幕 7,214,428 B／`d81ddf3d779c`・各 257 頁／408 書籤・七檢俱中・"
       u"PDF 三軸 6 合・十四單 312 目・32 尺只餘 `srccchk`**")

raw = io.open(P, "rb").read()
s0 = raw.decode("utf-8")
assert s0.count(chr(13)) == 0 and ADD not in s0
s = s0
for a, b in REPL:
    assert s.count(a) == 1, u"錨須唯一：%s" % a
    s = s.replace(a, b, 1)
assert s.count(ANCHOR) == 1
s = s.replace(ANCHOR, ADD + ANCHOR, 1)
assert s.count(u"第 193 輪止（2026-11-26・印面重建）") == 1
assert s.count(u"**積輪 0**（193 輪補重建；`hlgrid` 綠）") == 1
assert s.count(ADD) == 1 and s.count(u"**待推三十三筆**") == 1
assert u"待推三十二筆" not in s
M = set(_simpmap.MAP) | set(_simpdict.MAP)
bad = [(c, M[c]) for c in u"".join(b for _a, b in REPL) + ADD if c in M]
print(u"新文簡形：%d %s" % (len(bad), bad))
assert not bad
if not GO:
    print(u"[乾跑] 未寫檔。加 --go 落刀。")
    sys.exit(0)
bak = HP.bakpath(u"idx193rebuild", src=P)
io.open(bak, "wb").write(raw)
io.open(P, "wb").write(s.encode("utf-8"))
rb = io.open(P, "rb").read()
assert rb == s.encode("utf-8") and rb.decode("utf-8").count(chr(13)) == 0
print(u"索引 193 重建態落刀｜%d→%d B・sha %s→%s" % (
    len(raw), len(rb), hashlib.sha256(raw).hexdigest()[:12], hashlib.sha256(rb).hexdigest()[:12]))
print(u"備份 %s" % bak)
