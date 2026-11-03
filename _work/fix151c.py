# -*- coding: utf-8 -*-
"""第 151 輪・刀後之平二（fix151c）：L2396 引文之句點隨氣口去留。

款①之則＝連原檔實形（含其標點），然引用之「氣口」由文稿自供（第 148 輪之約）。
此處引文居分號之前，律之本點留於「」內則成「。」；」之疊；
故取「止於句中之形」（不帶尾點），句意不損，印面 Cleaner。
"""
import io
import os
import sys
import hashlib

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, u"_work"))
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
import hulan_path as HP
import corpslice as CS

OLD = u"以神足力踊身在空中。**」；"
NEW = u"以神足力踊身在空中**」；"
raw = io.open(HP.SRC, encoding="utf-8", newline=u"").read()
L = raw.split(chr(13) + chr(10))
idx = [i for i, l in enumerate(L) if OLD in l]
assert len(idx) == 1, u"錨非唯一：%s" % idx
i = idx[0]
seg = CS.Q(u"以神足力踊身在空中")
assert seg == u"以神足力踊身在空中", u"實形不合：%s" % seg
L[i] = L[i].replace(OLD, NEW)
out = (chr(13) + chr(10)).join(L)
print(u"【尾】…%s" % L[i][120:200])
assert L[i].count(u"**") % 2 == 0
GO = u"--go" in sys.argv[1:]
if not GO:
    print(u"（乾跑）")
    sys.exit(0)
BK = HP.bakpath(u"r151c")
io.open(BK, "wb").write(raw.encode("utf-8"))
io.open(HP.SRC, "wb").write(out.encode("utf-8"))
assert io.open(HP.SRC, encoding="utf-8", newline=u"").read() == out
print(u"【入冊】%s・行 %d・%d B・sha %s" % (os.path.basename(BK), len(L),
      len(out.encode("utf-8")), hashlib.sha256(out.encode("utf-8")).hexdigest()[:12]))
