# -*- coding: utf-8 -*-
"""第 153 輪・刀後之平（fix153b）：款①之尾點隨文稿之氣口去留。

153 之刀帶原檔句點回切（tail=True），然二处皆居句中之讀（下接「謂…」「，至若…」），
留點則成「。**」謂・「。**」，至若 之疊。第 148 輪之約：逐字須連原檔實形，氣口由文稿自供。
此處取「止於語中之形」（不帶尾點），字仍一字不易。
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
import corpslice as CS
import _tk
import _simpdict as SD
try:
    import _simpmap as SM
except Exception:
    SM = None
MAP = dict(SD.MAP)
if SM is not None:
    MAP.update(SM.MAP)
CR = chr(13) + chr(10)

PAIRS = [(u"不稱說罪名、罪種懺悔者是。**」謂", u"不稱說罪名、罪種懺悔者是**」謂",
          u"云何草覆地？不稱說罪名、罪種懺悔者是"),
         (u"應滅此諍猶如草覆。**」，至若", u"應滅此諍猶如草覆**」，至若",
          u"應滅此諍猶如草覆")]
raw = io.open(HP.SRC, encoding="utf-8", newline=u"").read()
L = raw.split(CR)
n = 0
for old, new, seg in PAIRS:
    idx = [i for i, l in enumerate(L) if old in l]
    assert len(idx) == 1, u"錨非唯一：%s → %s" % (old[:16], idx)
    f, got = CS.slice_raw(seg)
    assert got is not None, u"連寫失：%s" % seg
    L[idx[0]] = L[idx[0]].replace(old, new)
    n += 1
    print(u"刀 %d｜L%d｜律形「%s」…%s" % (n, idx[0] + 1, seg[:18], got[-2:]))
out = CR.join(L)
i = [k for k, l in enumerate(L) if u"云何草覆地" in l][0]
bad = []
l = L[i]
if l.count(u"**") % 2:
    bad.append(u"粗體奇數")
for ch in sorted(set(c for c in l if c in MAP)):
    bad.append(u"簡形 U+%04X %s" % (ord(ch), ch))
nn = len(_tk.norm(re.sub(r"\s*", u"", l)))
print(u"【L%d】%d 字・病 %d 事｜%s" % (i + 1, nn, len(bad), u"・".join(bad) or u"無"))
assert not bad
if u"--go" not in sys.argv[1:]:
    print(u"（乾跑）\n%s" % l)
    sys.exit(0)
BK = HP.bakpath(u"r153b")
io.open(BK, "wb").write(raw.encode("utf-8"))
io.open(HP.SRC, "wb").write(out.encode("utf-8"))
assert io.open(HP.SRC, encoding="utf-8", newline=u"").read() == out
print(u"【入冊】%s・%s 行・%d B・sha %s" % (os.path.basename(BK), len(L), len(out.encode("utf-8")),
      hashlib.sha256(out.encode("utf-8")).hexdigest()[:12]))
