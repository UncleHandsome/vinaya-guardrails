# -*- coding: utf-8 -*-
"""第 153 輪・回退 153c（並立兩債）。

緣由：L6221 之句乃 `_work/gen_appendix.py` 所生（apxchk 以『書身 vs 產生器草稿』對合）。
      改書不改器即紅；改器重生草稿，則另露一筆舊岔——尼三十捨墮第4〜17號等 16 行，
      書身作「第十四章第二節」，今器作「－」。此岔先於本輪（以 152・153 之備份復跑，器俱作「－」），
      誰是須另輪查（書身似為右——第二節 L4547 逐條列其文，凡例許『第N章第X節』之落點）。
故本轮只回退 153c 三處（書・器・帳），並保留 153 主刀（L3163）。回退一律由備份檔復原，不手打。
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

CR = chr(13) + chr(10)
PRE = HP.bakpath(u"r153c")                      # 153c 之前之書身（含 153 主刀）
want_sha = u"b407fed40199"
raw = io.open(PRE, "rb").read()
if hashlib.sha256(raw).hexdigest()[:12] != want_sha:
    print(u"停｜備份 sha 不合：%s" % hashlib.sha256(raw).hexdigest()[:12])
    sys.exit(1)
cur = io.open(HP.SRC, "rb").read()
print(u"【書】今 %s（%d B）→ 復 %s（%d B）" % (
    hashlib.sha256(cur).hexdigest()[:12], len(cur), want_sha, len(raw)))
assert raw.count(b"\r") == raw.count(b"\n")
io.open(HP.SRC, "wb").write(raw)
assert io.open(HP.SRC, "rb").read() == raw

PAIRS = [(u"_work/gen_appendix.py",
          u"此三者律於尼端之文多但云如前", u"此三者律於尼犍度多但云如前"),
         (u"_work/negchk.py",
          u"律於尼端之文多但云如前", u"律於尼犍度多但云如前")]
for rel, a, b in PAIRS:
    p = os.path.join(ROOT, rel)
    t = io.open(p, encoding="utf-8").read()
    c = t.count(a)
    assert c == 1, u"%s：回退錨見 %d 處" % (rel, c)
    io.open(p, "wb").write(t.replace(a, b).encode("utf-8"))
    print(u"【回退】%s｜1 處" % rel)

chk = io.open(HP.SRC, encoding="utf-8", newline=u"").read()
print(u"【覆讀】書 sha %s・L6221 含『尼犍度』：%s・含『尼端之文』：%s" % (
    hashlib.sha256(chk.encode("utf-8")).hexdigest()[:12],
    u"律於尼犍度多但云如前" in chk, u"律於尼端之文" in chk))
assert u"律於尼犍度多但云如前" in chk
