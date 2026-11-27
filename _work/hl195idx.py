# -*- coding: utf-8 -*-
"""第 195 輪・專案記憶索引更新（唯索引一行）。

先跑 hl195memchk（44 合），再以唯一字串更新今態、元語言硬尺、33 尺與待推數。
用法：python -X utf8 _work/hl195idx.py [--go]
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

p = subprocess.run([sys.executable, u"-X", u"utf8", os.path.join(_R, "_work", "hl195memchk.py")],
                   capture_output=True, cwd=_R)
out = p.stdout.decode("utf-8", "replace")
print(u"hl195memchk rc=%d｜%s" % (p.returncode, out.split(chr(10))[-2:]))
assert p.returncode == 0 and u"44 合・0 不合" in out

REPL = [
    (u"**第 194 輪止（2026-11-28・外路報告修正）：", u"**第 195 輪止（2026-11-28・元語言硬尺）："),
    (u"6,862 行・907,787 B・sha `4fbcf60c762f`", u"6,862 行・907,766 B・sha `a7aa6e9330a1`"),
    (u"**積輪 1**（194 輪已改書、PDF 未重建；`hlgrid` 紅即此）",
     u"**積輪 1**（195 輪已改書、PDF 未重建；`hlgrid` 紅即此）"),
    (u"・32 尺（紅唯 `srccchk`〔九項俱在雙子星 `pair*.py`，依前裁不碰〕＋`hlgrid`〔積輪 1〕）",
     u"・33 尺（紅唯 `srccchk`〔九項俱在雙子星 `pair*.py`，依前裁不碰〕＋`hlgrid`〔積輪 1〕；`metachk` 綠）"),
    (u"③**積輪 1**（194 輪已改書，俟「重建」之令）", u"③**積輪 1**（195 輪已改書，俟「重建」之令）"),
    (u"**待推三十五筆**（193 止之三十三筆＋194 書・尺帳兩筆）", u"**待推三十八筆**（194 止之三十五筆＋195 書・尺帳兩筆＋索引判式補提交一筆）"),
]
ANCHOR = u"；**194 外路報告"
ADD = (u"；**195 元語言：廣義候選 35・真殘留 1＋閱讀層 4・"
       u"`metachk` 入冊成 33 尺・當前 0 命中・負測豁免 11/11**")

raw = io.open(P, "rb").read()
s0 = raw.decode("utf-8")
assert s0.count(chr(13)) == 0 and ADD not in s0
s = s0
for a, b in REPL:
    assert s.count(a) == 1, u"錨須唯一：%s" % a
    s = s.replace(a, b, 1)
assert s.count(ANCHOR) == 1
s = s.replace(ANCHOR, ADD + ANCHOR, 1)
assert s.count(u"第 195 輪止（2026-11-28・元語言硬尺）") == 1
assert s.count(u"**待推三十八筆**") == 1 and s.count(ADD) == 1
assert u"待推三十五筆" not in s
M = set(_simpmap.MAP) | set(_simpdict.MAP)
bad = [(c, M[c]) for c in u"".join(b for _a, b in REPL) + ADD if c in M]
print(u"新文簡形：%d %s" % (len(bad), bad))
assert not bad
if not GO:
    print(u"[乾跑] 未寫檔。加 --go 落刀。")
    sys.exit(0)
bak = HP.bakpath(u"idx195", src=P)
io.open(bak, "wb").write(raw)
io.open(P, "wb").write(s.encode("utf-8"))
rb = io.open(P, "rb").read()
assert rb == s.encode("utf-8") and rb.decode("utf-8").count(chr(13)) == 0
print(u"索引 195 態落刀｜%d→%d B・sha %s→%s" % (
    len(raw), len(rb), hashlib.sha256(raw).hexdigest()[:12], hashlib.sha256(rb).hexdigest()[:12]))
print(u"備份 %s" % bak)
