# -*- coding: utf-8 -*-
"""第 186 輪・補帳：L3922 敘事歸真後，七行→八行、19→20、218→219、指紋同步。

topic 檔與 mem186.py 生成器同改，避免日後重讀舊稿誤差。
用法：python -X utf8 _work/mem186fix.py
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
LP = os.path.join(r"C:\Users\lionc\.qoder\projects\C--Users-lionc-OneDrive-----------------\memory",
                  "project-hulan-book-cases.md")
GEN = os.path.join(_R, "_work", "mem186.py")
ROW3919 = (u"| L3919 | 厭患樁與貪利樁混拼；兩段跨卷卻隱於一條省略號；內層『未閉合 | "
           u"拆為「若有欲供養我者…」（雜犍度）與「瞻病者厭患，即與非藥令命過…」（受戒犍度）兩引，"
           u"各冠其題；內層引號閉合 | 38-49／50-60 兩檔 |")
ROW3922 = (u"| L3922 | 敘事仍把厭患樁寫成「不宜食用的有害飲食」，混入貪利樁之非所應食 | "
           u"改回原檔實語「暗中即與非藥令命過」 | 50-60 檔，厭患樁 |")
REPL = [
    (u"704 枚・七行歸真", u"704 枚・八行歸真"),
    (u"### 二・七行歸真（四支刀・備份 r186a／r186b／r186c／r186d）",
     u"### 二・八行歸真（五支刀・備份 r186a／r186b／r186c／r186d／r186e）"),
    (u"907,335 B・sha `2790cfb3adae`", u"907,293 B・sha `e274ddb27df4`"),
    (u"實際 diff **恰七行**", u"實際 diff **恰八行**"),
    (u"`verify186.py`：19 合・0 不合**。七行逐事點名", u"`verify186.py`：20 合・0 不合**。八行逐事點名"),
    (u"八張累積驗收單 218 目俱綠", u"八張累積驗收單 219 目俱綠"),
    (u"185 31・186 19", u"185 31・186 20"),
    (u"正文檔未動：2790cfb3adae（907335 bytes）", u"正文檔未動：e274ddb27df4（907293 bytes）"),
    (u"907,335 B・sha256 `2790cfb3adae`", u"907,293 B・sha256 `e274ddb27df4`"),
    (u"八單 218 目俱綠", u"八單 219 目俱綠"),
]


def fix(s):
    for a, b in REPL:
        assert s.count(a) == 1, u"錨須唯一：%s" % a[:50]
        s = s.replace(a, b, 1)
    assert s.count(ROW3919) == 1 and ROW3922 not in s
    s = s.replace(ROW3919, ROW3919 + chr(10) + ROW3922, 1)
    assert s.count(u"八行歸真") == 2 and s.count(ROW3922) == 1
    return s


raw = io.open(LP, "rb").read()
s0 = raw.decode("utf-8")
assert s0.count(chr(13)) == 0 and u"L3922" not in s0[s0.find(u"## 第 186 輪"):]
s = fix(s0)
M = set(_simpmap.MAP) | set(_simpdict.MAP)
newtext = ROW3922 + u"".join(b for _a, b in REPL)
bad = [(c, M[c]) for c in newtext if c in M]
print(u"新文簡形：%d %s" % (len(bad), bad))
assert not bad
bak = HP.bakpath(u"mem186fix", src=LP)
io.open(bak, "wb").write(raw)
io.open(LP, "wb").write(s.encode("utf-8"))
rb = io.open(LP, "rb").read()
assert rb == s.encode("utf-8") and rb.decode("utf-8").count(chr(13)) == 0
print(u"topic %d→%d B・sha %s→%s" % (
    len(raw), len(rb), hashlib.sha256(raw).hexdigest()[:12], hashlib.sha256(rb).hexdigest()[:12]))

g = io.open(GEN, encoding="utf-8", newline="").read()
g2 = fix(g)
io.open(GEN, "w", encoding="utf-8", newline="").write(g2)
r = io.open(GEN, encoding="utf-8", newline="").read()
assert r == g2
ast.parse(r)
print(u"生成器同步｜ast OK｜備份 %s" % bak)
