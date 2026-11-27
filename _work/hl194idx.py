# -*- coding: utf-8 -*-
"""第 194 輪・專案記憶索引更新（唯索引一行）。

先跑 hl194memchk（50 合），再以唯一字串更新今態、報告標記、十五單與待推數。
用法：python -X utf8 _work/hl194idx.py [--go]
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

p = subprocess.run([sys.executable, u"-X", u"utf8", os.path.join(_R, "_work", "hl194memchk.py")],
                   capture_output=True, cwd=_R)
out = p.stdout.decode("utf-8", "replace")
print(u"hl194memchk rc=%d｜%s" % (p.returncode, out.split(chr(10))[-2:]))
assert p.returncode == 0 and u"50 合・0 不合" in out

REPL = [
    (u"**第 193 輪止（2026-11-26・印面重建）：", u"**第 194 輪止（2026-11-28・外路報告修正）："),
    (u"6,850 行・904,568 B・sha `9b75695e7914`", u"6,862 行・907,787 B・sha `4fbcf60c762f`"),
    (u"附錄起 L6234（617 行）", u"附錄起 L6236（627 行）"),
    (u"印面段落 2,644／逾 320 字 0", u"印面段落 2,645／逾 320 字 0"),
    (u"兩式各 257 頁（11-26 12:37／12:38・408 書籤・七檢俱中）",
     u"兩式仍各 257 頁（11-26 12:37／12:38・408 書籤・七檢俱中；本輪未重建）"),
    (u"**積輪 0**（193 輪補重建；`hlgrid` 綠）",
     u"**積輪 1**（194 輪已改書、PDF 未重建；`hlgrid` 紅即此）"),
    (u"・32 尺（紅唯 `srccchk`〔九項俱在雙子星 `pair*.py`，依前裁不碰〕；`hlgrid` 綠）",
     u"・32 尺（紅唯 `srccchk`〔九項俱在雙子星 `pair*.py`，依前裁不碰〕＋`hlgrid`〔積輪 1〕）"),
    (u"**十四單俱綠 312 目**（verify172 43・180 25・181 21・182 24・183 23・184 32・185 31・186 19・187 15・188 15・189 22・190 14・191 12・192 16）",
     u"**十五單俱綠 322 目**（verify172 43・180 25・181 21・182 24・183 23・184 32・185 31・186 19・187 15・188 15・189 21・190 14・191 12・192 16・193 11）"),
    (u"③**積輪 0**（193 輪補已重建，俟下一令）", u"③**積輪 1**（194 輪已改書，俟「重建」之令）"),
    (u"**待推三十三筆**（192 止之三十二筆＋193 重建尺帳一筆）", u"**待推三十五筆**（193 止之三十三筆＋194 書・尺帳兩筆）"),
]
ANCHOR = u"；**193 補・印面重建"
ADD = (u"；**194 外路報告：真病修正（尼172／一歲／別住／靶點／索引／初制重制／meta-note）・"
       u"急施衣與異體字偽病灶・五重與板塊結構不辦・產生器 43→53・十五單 322 目**")

raw = io.open(P, "rb").read()
s0 = raw.decode("utf-8")
assert s0.count(chr(13)) == 0 and ADD not in s0
s = s0
for a, b in REPL:
    assert s.count(a) == 1, u"錨須唯一：%s" % a
    s = s.replace(a, b, 1)
assert s.count(ANCHOR) == 1
s = s.replace(ANCHOR, ADD + ANCHOR, 1)
assert s.count(u"第 194 輪止（2026-11-28・外路報告修正）") == 1
assert s.count(u"**十五單俱綠 322 目**") == 1 and s.count(ADD) == 1
assert s.count(u"**待推三十五筆**") == 1 and u"待推三十三筆" not in s
M = set(_simpmap.MAP) | set(_simpdict.MAP)
bad = [(c, M[c]) for c in u"".join(b for _a, b in REPL) + ADD if c in M]
print(u"新文簡形：%d %s" % (len(bad), bad))
assert not bad
if not GO:
    print(u"[乾跑] 未寫檔。加 --go 落刀。")
    sys.exit(0)
bak = HP.bakpath(u"idx194", src=P)
io.open(bak, "wb").write(raw)
io.open(P, "wb").write(s.encode("utf-8"))
rb = io.open(P, "rb").read()
assert rb == s.encode("utf-8") and rb.decode("utf-8").count(chr(13)) == 0
print(u"索引 194 態落刀｜%d→%d B・sha %s→%s" % (
    len(raw), len(rb), hashlib.sha256(raw).hexdigest()[:12], hashlib.sha256(rb).hexdigest()[:12]))
print(u"備份 %s" % bak)
