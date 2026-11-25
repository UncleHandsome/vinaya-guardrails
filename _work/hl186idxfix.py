# -*- coding: utf-8 -*-
"""第 186 輪・索引補記：L3922 後七行→八行、19→20、218→219、66→69、指紋同步。"""
import hashlib
import io
import os
import sys

_R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
for _p in (_R, os.path.join(_R, "_work")):
    if _p not in sys.path:
        sys.path.insert(0, _p)
import hulan_path as HP
import _simpmap
import _simpdict

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
P = os.path.join(r"C:\Users\lionc\.qoder\projects\C--Users-lionc-OneDrive-----------------\memory", "MEMORY.md")
REPL = [
    (u"907,335 B・sha `2790cfb3adae`", u"907,293 B・sha `e274ddb27df4`"),
    (u"八單俱綠 218 目", u"八單俱綠 219 目"),
    (u"186 19", u"186 20"),
    (u"七行歸真", u"八行歸真"),
    (u"fix186a/b/c/d.py", u"fix186a-e.py"),
    (u"diff 恰七行", u"diff 恰八行"),
    (u"・L4042 原檔倒序", u"・L3922 敘事之有害飲食→「暗中即與非藥令命過」・L4042 原檔倒序"),
    (u"verify186.py`（19 合）", u"verify186.py`（20 合）"),
    (u"hl186memchk.py`（66 合）", u"hl186memchk.py`（69 合）"),
]
raw = io.open(P, "rb").read()
s0 = raw.decode("utf-8")
assert s0.count(chr(13)) == 0 and u"L3922 敘事之有害飲食" not in s0
s = s0
for a, b in REPL:
    assert s.count(a) == 1, u"錨須唯一：%s" % a
    s = s.replace(a, b, 1)
assert s.count(u"八行歸真") == 1 and s.count(u"L3922 敘事之有害飲食") == 1
M = set(_simpmap.MAP) | set(_simpdict.MAP)
bad = [(c, M[c]) for c in u"".join(b for _a, b in REPL) if c in M]
print(u"新文簡形：%d %s" % (len(bad), bad))
assert not bad
bak = HP.bakpath(u"idx186fix", src=P)
io.open(bak, "wb").write(raw)
io.open(P, "wb").write(s.encode("utf-8"))
rb = io.open(P, "rb").read()
assert rb == s.encode("utf-8") and rb.decode("utf-8").count(chr(13)) == 0
print(u"索引 %d→%d B・sha %s→%s" % (
    len(raw), len(rb), hashlib.sha256(raw).hexdigest()[:12], hashlib.sha256(rb).hexdigest()[:12]))
print(u"備份 %s" % bak)
