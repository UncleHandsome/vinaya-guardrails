# -*- coding: utf-8 -*-
"""第 151 輪・刀後之平（fix151b）：削去 L2177 之指針案語，歸位 hlannot 之段長。

hlannot 判印面單段須≤320 字；151 之刀於該段添了指針案語 29 字，遂 341。
治法非分段（此段乃一條目，分段則列表斷根），而是從『不鋪案語』之約：
第21條六群多畜好鉢之事，書中 L2176 已敘（『僧房宛如陶器店鋪』），指針屬多餘。
"""
import io
import os
import re
import sys
import hashlib

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, u"_work"))
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
import hulan_path as HP
import _tk
import corpslice as CS
import _simpdict as SD
try:
    import _simpmap as SM
except Exception:
    SM = None
MAP = dict(SD.MAP)
if SM is not None:
    MAP.update(SM.MAP)
CR = chr(13) + chr(10)

OLD = u"（彼「如陶師賣瓦肆處」之譏乃六群多畜好鉢事，別見第21條）。"
NOTE = u"（案語連尾點一併削——尾句之「。」已在款①引文之內，留之即雙點）"
raw = io.open(HP.SRC, encoding="utf-8", newline=u"").read()
L = raw.split(CR)
idx = [i for i, l in enumerate(L) if OLD in l]
print(u"【靶】錨命中 %d 行：%s%s" % (len(idx), idx, NOTE))
assert len(idx) == 1, u"錨非唯一"
i = idx[0]
L[i] = L[i].replace(OLD, u"")
print(u"【尾】…%s" % L[i][-52:])
assert u"。**」" in L[i] and u"。」" not in L[i][-8:], u"尾部形制不合"
out = CR.join(L)
bad = []
for ch in set(L[i]):
    if ch in MAP:
        bad.append(u"簡形 U+%04X %s" % (ord(ch), ch))
if L[i].count(u"**") % 2:
    bad.append(u"粗體奇數")
if u"\u30fb" in L[i]:
    bad.append(u"U+30FB")
print(u"【檢】病 %d 事｜%s" % (len(bad), u"・".join(bad) or u"無"))
print(u"【殘】如陶師賣瓦肆 %d（書中他處之用）" % out.count(u"如陶師賣瓦肆"))
assert not bad
GO = u"--go" in sys.argv[1:]
if not GO:
    print(u"（乾跑）\n%s" % L[i])
    sys.exit(0)
BK = HP.bakpath(u"r151b")
io.open(BK, "wb").write(raw.encode("utf-8"))
io.open(HP.SRC, "wb").write(out.encode("utf-8"))
assert io.open(HP.SRC, encoding="utf-8", newline=u"").read() == out
print(u"【入冊】%s・行 %d・%d B・sha %s" % (os.path.basename(BK), len(L),
                                           len(out.encode("utf-8")),
                                           hashlib.sha256(out.encode("utf-8")).hexdigest()[:12]))
