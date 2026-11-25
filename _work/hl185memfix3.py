# -*- coding: utf-8 -*-
"""第 185 輪・帳文補記：自跑跑批（新增程序可讀一尺，72→73）＋自犯第十九則。

背景：hl185memchk 辛軸初版讀 hl185bat.out，該檔屬待刪之 scratch；
      常駐器若隨清場失其輸入，同齡自證反成孤檔依賴。今改子進程自跑 hlbattery。
用法：python -X utf8 _work/hl185memfix3.py
"""
import ast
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
                 "project-hulan-book-cases.md")
NL = chr(10)
OLD1 = u"帳文之事實覆核・十軸・72 合・0 不合"
NEW1 = u"帳文之事實覆核・十軸・73 合・0 不合"
OLD2 = u"`hl185memchk` **72 合・0 不合**"
NEW2 = u"`hl185memchk` **73 合・0 不合**"
OLD3 = u"### 五・自犯與程序（十八則）"
NEW3 = u"### 五・自犯與程序（十九則）"
ANCHOR = u"    又「斷言失敗」不一定是產物之病，可能是尺之口徑自相矛盾，須先分辨二者。**"
LESSON = u"""
19. **常駐覆核器依賴待刪之 scratch 輸出（器隨清場而啞）**——`hl185memchk` 辛軸初版讀
    `_work/hl185bat.out`，該檔本是當輪除錯用之中間產物，依清場之約須刪；若器先入冊而後刪檔，
    後人再跑必 FileNotFoundError，**同齡自證反成孤檔依賴**。今改由子進程自跑 `hlbattery.py`，
    只取其 stdout，並加「程序可讀」一硬尺（rc 在 0／1 且末行有總結），不讀任何 `.out`。
    自跑後總數 72→73（新增一尺，非帳數漂移），索引與帳文俱同步。
    **教：常駐之器只可依賴版本控制內之法源與正式產物；scratch 輸出可刪，故不得成為器之輸入。
    清場前須問「此檔刪後，今冊尚有何器讀它？」——有此器者，先改器，再刪檔。**
"""

raw = io.open(P, "rb").read()
s0 = raw.decode("utf-8")
assert s0.count(chr(13)) == 0, u"帳須全 LF"
assert u"第十九則" not in s0 and u"器隨清場而啞" not in s0, u"本補已入，勿重跑"
for old, new in ((OLD1, NEW1), (OLD2, NEW2), (OLD3, NEW3), (ANCHOR, ANCHOR + LESSON)):
    assert s0.count(old) == 1, u"錨須唯一：%s" % old[:40]
s = s0.replace(OLD1, NEW1, 1).replace(OLD2, NEW2, 1).replace(OLD3, NEW3, 1)
s = s.replace(ANCHOR, ANCHOR + LESSON, 1)
assert s.count(NEW1) == 1 and s.count(NEW2) == 1 and s.count(NEW3) == 1
assert u"19. **常駐覆核器" in s and u"（十八則）" not in s
expected = (s0.replace(OLD1, NEW1, 1).replace(OLD2, NEW2, 1).replace(OLD3, NEW3, 1)
            .replace(ANCHOR, ANCHOR + LESSON, 1))
assert s == expected, u"除定點替換外內容有變"
assert s.count(chr(13)) == 0

M = dict(_simpmap.MAP)
M.update(_simpdict.MAP)
hits = [(ch, M[ch]) for ch in LESSON + NEW1 + NEW2 + NEW3 if ch in M]
print(u"新文簡形：%d %s" % (len(hits), hits))
assert not hits, u"新文有簡形"

bak = HP.bakpath(u"mem185c", src=P)
io.open(bak, "wb").write(raw)
io.open(P, "wb").write(s.encode("utf-8"))
rb = io.open(P, "rb").read()
assert rb == s.encode("utf-8") and rb.decode("utf-8").count(chr(13)) == 0
print(u"補記成｜%d→%d B・sha %s→%s" % (
    len(raw), len(rb), hashlib.sha256(raw).hexdigest()[:12], hashlib.sha256(rb).hexdigest()[:12]))
print(u"備份 %s" % bak)

# 同步索引器之常數：本器不直接改 MEMORY.md，索引由 hl185idxfix.py 定點補。
p = os.path.join(_R, "_work", "hl185idx.py")
t = io.open(p, encoding="utf-8", newline="").read()
assert t.count(u"72 合") == 2
u = t.replace(u"72 合", u"73 合").replace(u'group(1) == u"72"', u'group(1) == u"73"')
assert u.count(u"73 合") == 2 and u.count(u'group(1) == u"73"') == 1
io.open(p, "w", encoding="utf-8", newline="").write(u)
r = io.open(p, encoding="utf-8", newline="").read()
assert r == u
ast.parse(r)
print(u"索引器已同步 73 合｜ast OK")
