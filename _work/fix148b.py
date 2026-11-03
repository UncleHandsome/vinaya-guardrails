# -*- coding: utf-8 -*-
"""第 148 輪・刀後之治（尺紅三事）：地圖章次歸真・兩段逾長之分塊。

hlannot：印面單段須 ≤320 字——本輪加長之兩段於語意轉折處分塊（分段，不削文）。
mapchk：L570 一行指「第十六章案例六」，附錄倒排尼單提第78條所指乃「第十五章案例六」。
        以 `HULAN_SRC` 指 147 止之舊檔跑 mapchk 俱綠（彼時此行未入點名之數），今入點名遂現形
        ——舊債非新病，如實歸位。
用法：python -X utf8 _work/fix148b.py [--go]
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
import _simpmap as SM
import _simpdict as SD
MAP = dict(SD.MAP)
MAP.update(SM.MAP)
CR = chr(13) + chr(10)

raw = io.open(HP.SRC, "rb").read()
SHA = hashlib.sha256(raw).hexdigest()[:12]
book = raw.decode("utf-8-sig").replace(CR, u"\n").split(u"\n")
print(u"正本今量｜%d 行・%d B・sha %s" % (len(book), len(raw), SHA))

lines = list(book)
OPS = []

# 甲・指針歸位（整行等式須中）
OPS.append((570, 570, u"| 第十六章案例六 | 尼單提第78條 | 隔牆潑糞，淋濕赴宮的大臣 |",
            [u"| 第十五章案例六 | 尼單提第78條 | 隔牆潑糞，淋濕赴宮的大臣 |"], u"整行"))

# 乙・L1741 之前補空行（令其自成一塊，不再與「2.」之目同段）
c1741 = book[1740]
assert c1741.startswith(u"律文中的「應如優婆私所說治」"), c1741[:30]
OPS.append((1741, 1741, c1741, [u"", c1741], u"前空行"))

# 丙・L3256 拆兩塊：詰問之席／立法之宣告
c3256 = book[3255]
assert c3256.startswith(u"* **沓婆摩羅子案"), c3256[:30]
i = c3256.find(u" 佛陀見此情形")
assert i > 0, u"未見轉折處"
OPS.append((3256, 3256, c3256,
            [c3256[:i].rstrip(), u"", u"* **詰問不止與清白的法定宣告：**" + c3256[i:]], u"拆兩塊"))

bad = []
for a, b, old, new, kind in OPS:
    cur = lines[a - 1]
    ok = cur == old
    print(u"%-8s｜L%d-%d｜%s｜塊 %d｜字 %d→%s" % (
        kind, a, b, u"✓" if ok else u"✗", len(new), len(cur), u"/".join(str(len(x)) for x in new)))
    if not ok:
        bad.append((kind, a, cur[:28]))
if bad:
    print(u"校目｜病：%s｜停刀" % bad)
    sys.exit(1)
for a, b, _old, new, _k in sorted(OPS, reverse=True):
    lines[a - 1:b] = new

NEW = u"".join(x for _a, _b, _o, ns, _k in OPS for x in ns)
simp = sorted({c for c in NEW if c in MAP})
dots = NEW.count(chr(0x30FB))
print(u"禁形｜U+30FB %d・簡形 %s" % (dots, u"".join(simp) or u"無"))
if simp:
    bad.append((u"簡形", u"".join(simp)))
for i, l in enumerate(lines, 1):
    if l.startswith(u"* **詰問不止與清白的法定宣告") or (1739 <= i <= 1744):
        print(u"   覆讀 L%-5d（%d 字）｜%s" % (i, len(l), l.strip()[:78]))
if bad:
    print(u"校目｜病：%s｜停刀" % bad)
    sys.exit(1)
print(u"校目｜俱中｜行數 %d→%d%s" % (len(book), len(lines), u"（乾跑）" if u"--go" not in sys.argv else u""))
if u"--go" in sys.argv:
    out = CR.join(lines).encode("utf-8")
    io.open(HP.bakpath(u"r148b"), "wb").write(raw)
    io.open(HP.SRC, "wb").write(out)
    r = io.open(HP.SRC, "rb").read()
    assert r == out, u"覆讀不合"
    print(u"落刀｜行數 %d・位元組 %d→%d・sha %s→%s" % (
        r.count(CR.encode()) + 1, len(raw), len(r), SHA, hashlib.sha256(r).hexdigest()[:12]))
