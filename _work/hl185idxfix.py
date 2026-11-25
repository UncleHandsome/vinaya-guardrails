# -*- coding: utf-8 -*-
"""第 185 輪・索引補記：72→73 合＋常駐器自跑跑批、不讀待刪 scratch。

法：唯點名 project-hulan-book-cases.md 之索引行；兩錨各唯一，逐字替換，回讀比位元組。
用法：python -X utf8 _work/hl185idxfix.py
"""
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
P = os.path.join(r"C:\Users\lionc\.qoder\projects\C--Users-lionc-OneDrive-----------------\memory",
                 "MEMORY.md")
OLD = u"新器 `hl185memchk.py`（十軸・72 合）"
NEW = u"新器 `hl185memchk.py`（十軸・73 合）"
ANCHOR = u"且量 CR／LF 之數非只量位元組"
ADD = (u"；**⚠常駐器不讀待刪 scratch：memchk 辛軸改自跑 hlbattery"
       u"（新增程序可讀一尺，72→73）；清場前先改器再刪檔**")

raw = io.open(P, "rb").read()
s0 = raw.decode("utf-8")
assert s0.count(chr(13)) == 0
assert u"常駐器不讀待刪 scratch" not in s0, u"本補已入，勿重跑"
assert s0.count(OLD) == 1 and s0.count(ANCHOR) == 1, u"兩錨須唯一"
expected = s0.replace(OLD, NEW, 1).replace(ANCHOR, ANCHOR + ADD, 1)
assert expected.count(NEW) == 1 and expected.count(ADD) == 1
assert expected.startswith(s0.split(OLD)[0]) and expected.endswith(s0.split(ANCHOR)[-1])

M = dict(_simpmap.MAP)
M.update(_simpdict.MAP)
hits = [(c, M[c]) for c in NEW + ADD if c in M]
print(u"新文簡形：%d %s" % (len(hits), hits))
assert not hits

bak = HP.bakpath(u"idx185b", src=P)
io.open(bak, "wb").write(raw)
io.open(P, "wb").write(expected.encode("utf-8"))
rb = io.open(P, "rb").read()
assert rb == expected.encode("utf-8") and rb.decode("utf-8").count(chr(13)) == 0
print(u"索引補記成｜%d→%d B・sha %s→%s" % (
    len(raw), len(rb), hashlib.sha256(raw).hexdigest()[:12], hashlib.sha256(rb).hexdigest()[:12]))
print(u"備份 %s" % bak)
