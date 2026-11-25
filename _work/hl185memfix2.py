# -*- coding: utf-8 -*-
"""第 185 輪・帳文之修二：換行歸一＋自犯第十八則＋修 hl185memfix 之讀法。

病灶（hl185memfix 落刀後量得）：
  該器以 `io.open(P, encoding="utf-8")`（通用換行）讀，而以 `newline=""` 寫，
  遂把全帳原有之 **215 個 CRLF** 全轉為 LF（內容無損，惟行尾全面改易），
  且其新插之第 17 則自帶一個 CRLF，故今 CR=1，一檔二制。
  又其「回讀不合」之斷言乃自相矛盾：讀用通用換行而新文帶 CRLF，二者必不等。
今治：
  ① 帳文行尾**刻意歸一為 LF**（原檔 LF 3643／CRLF 215，LF 乃其主形），
     並證「內容除行尾外一字不易」。
  ② 增自犯第 18 則（讀寫之換行口徑須一致）。
  ③ 修 hl185memfix.py：讀改 newline=""，並加「已修勿重跑」之閘。
用法：python -X utf8 _work/hl185memfix2.py
"""
import io
import os
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
CR, LF = chr(13), chr(10)
MEM = os.path.join(os.path.expanduser(u"~"), u".qoder", u"projects",
                   u"C--Users-lionc-OneDrive-----------------", u"memory")
P = os.path.join(MEM, u"project-hulan-book-cases.md")
W = os.path.dirname(os.path.abspath(__file__))

b0 = io.open(P, "rb").read()
s0 = b0.decode("utf-8")
print(u"原帳 %d B｜CR %d・LF %d・CRLF %d"
      % (len(b0), s0.count(CR), s0.count(LF), s0.count(CR + LF)))
assert u"## 第 185 輪" in s0
assert u"18. **讀寫之換行口徑不一致**" not in s0, u"已修，勿重跑"

# ── ① 行尾歸一（先證內容等價）──────────────────────────────
s1 = s0.replace(CR + LF, LF).replace(CR, LF)
assert s1.replace(LF, u"") == s0.replace(CR, u"").replace(LF, u""), u"內容有變"
print(u"歸一後 CR %d・LF %d｜除行尾外一字不易 ✓" % (s1.count(CR), s1.count(LF)))

# ── ② 第十八則 ──────────────────────────────────────────
A17 = u"又「初量恰合」不足證其法之對——須於帳文變動後重跑，乃見其病。**"
assert s1.count(A17) == 1
NEW18 = A17 + LF + u"""18. **讀寫之換行口徑不一致（全域誤傷之新形）**——`hl185memfix` 以通用換行讀
    （`io.open(P, encoding="utf-8")`，CRLF 盡折為 LF）而以 `newline=""` 寫，
    遂把全帳原有之 **215 個 CRLF** 全轉為 LF；其新插之第 17 則自帶一個 CRLF，
    故一檔二制（CR=1）。**內容無損，然行尾全面改易而我初未察**——
    由「回讀不合」之斷言失敗反查乃得（該斷言本身亦自相矛盾：讀折而新文帶 CRLF，二者必不等）。
    今刻意歸一為 LF（原檔 LF 3643／CRLF 215，LF 乃其主形），並證除行尾外一字不易。
    **教：讀與寫之換行口徑須一致（俱 `newline=""` 或俱通用）；
    凡落刀後須量 CR／LF 之數，非只量位元組——位元組之差不會告訴你行尾改了幾個。
    又「斷言失敗」不一定是產物之病，可能是尺之口徑自相矛盾，須先分辨二者。**"""
s2 = s1.replace(A17, NEW18, 1)
assert s2.count(u"### 五・自犯與程序（十七則）") == 1
s2 = s2.replace(u"### 五・自犯與程序（十七則）", u"### 五・自犯與程序（十八則）", 1)

io.open(P, "w", encoding="utf-8", newline="").write(s2)
b2 = io.open(P, "rb").read()
r2 = b2.decode("utf-8")
assert r2 == s2, u"回讀不合"
assert r2.count(CR) == 0, u"仍有 CR"
print(u"\n修帳成｜%d→%d B｜CR %d・LF %d" % (len(b0), len(b2), r2.count(CR), r2.count(LF)))

# ── ③ 修 hl185memfix 之讀法與重跑閘 ────────────────────────
Q = os.path.join(W, u"hl185memfix.py")
q0 = io.open(Q, encoding="utf-8", newline="").read()
OLD = u's = io.open(P, encoding="utf-8").read()'
NEW = (u's = io.open(P, encoding="utf-8", newline="").read()\n'
       u'if u"72 合・0 不合" in s:\n'
       u'    print(u"帳已修（72 合），勿重跑；行尾之治見 hl185memfix2.py")\n'
       u'    sys.exit(0)')
assert q0.count(OLD) == 1, u"hl185memfix 之錨不唯一"
q1 = q0.replace(OLD, NEW, 1)
OLD2 = u'r = io.open(P, encoding="utf-8").read()'
NEW2 = u'r = io.open(P, encoding="utf-8", newline="").read()'
assert q0.count(OLD2) == 1
q1 = q1.replace(OLD2, NEW2, 1)
io.open(Q, "w", encoding="utf-8", newline="").write(q1)
import ast
rq = io.open(Q, encoding="utf-8", newline="").read()
ast.parse(rq)
assert rq == q1
print(u"hl185memfix.py 已修｜ast OK｜def %d｜newline=\"\" 之讀 %d 處"
      % (len([n for n in ast.parse(rq).body if isinstance(n, ast.FunctionDef)]),
         rq.count(u'newline=""')))

import _simpmap
import _simpdict
sys.path.insert(0, W)
M = set(_simpmap.MAP) | set(_simpdict.MAP)
E = r2[r2.find(u"## 第 185 輪"):]
h = sorted({c for c in E if c in M})
print(u"帳文簡形（俱引證之形）：%s" % u"".join(h))
h2 = sorted({c for c in NEW18 if c in M})
print(u"新撰第 18 則之簡形：%s" % (u"".join(h2) or u"0"))
assert not h2, u"新文有簡形"