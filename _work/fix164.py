# -*- coding: utf-8 -*-
"""第 164 輪・收官甲類：四維重構（157〜163）之後，散文殘留之舊框架與舊數（尺所不照者）。
六刀在書、一刀在產生器、一式在 claimchk。

緣起：三十尺俱綠而病仍在冊——『這四十五道護欄』『後半部這四十五條』皆非宣稱句式，
    無尺認得；板塊重組後第八章實 37 條、第九章實 53 條（由矩陣自算），舊數遂成虛報。
    故治標（改數）之外並治本（claimchk 增第五式，使此後改板塊即有尺知）。
用法：python -X utf8 _work/fix164.py [--go]
"""
import os as _hp_os, sys as _hp_sys; _hp_sys.path.insert(0, _hp_os.path.dirname(_hp_os.path.dirname(_hp_os.path.abspath(__file__)))); import hulan_path as HP  # hulan-path
import io
import os
import re
import sys
import hashlib

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = _hp_os.path.dirname(_hp_os.path.dirname(_hp_os.path.abspath(__file__)))
GO = u"--go" in sys.argv
NL = u"\r\n"
S = u"零一二三四五六七八九"


def cn(n):
    if n < 10:
        return S[n]
    if n < 20:
        return u"十" + (S[n % 10] if n % 10 else u"")
    return S[n // 10] + u"十" + (S[n % 10] if n % 10 else u"")


raw = io.open(HP.SRC, "rb").read()
L = raw.decode("utf-8-sig").split(NL)

# ── 條數由矩陣自算，不憑記憶 ────────────────────────────────────
CH = re.compile(u"^# 第([八九])章")
FENCE = re.compile(u"^【九十單提法·板塊")
NUM = re.compile(u"^│?\\s+([0-9 ]+)$")
tot, cur, infence = {}, None, False
for s in L:
    m = CH.match(s)
    if m:
        cur = m.group(1)
        tot.setdefault(cur, 0)
    if FENCE.match(s):
        infence = True
        continue
    if infence and s.startswith(u"```"):
        infence = False
        continue
    if infence and cur:
        m2 = re.match(u"^[│├└]?\\s*([0-9][0-9 ]*)$", s)
        if m2:
            tot[cur] += len(m2.group(1).split())
assert tot.get(u"八") and tot.get(u"九"), tot
n8, n9 = tot[u"八"], tot[u"九"]
assert n8 + n9 == 90, (n8, n9)
print(u"【法源】矩陣自算：第八章 %d 條・第九章 %d 條（合 %d）" % (n8, n9, n8 + n9))

CUTS = [
    (u"甲一・辨名注除已不存在之『第N重鎮』",
     u"又第九章之『第N重鎮』乃該章板塊之序，第二十一章之『第N重』乃意志力防線之序，"
     u"第十四章之『第三重』乃尼捨墮板塊之序——三者各就地立名，皆非城郭之重。",
     u"又第二十一章之『第N重』乃意志力防線之序，第十四章之『第三重』乃尼捨墮板塊之序"
     u"——二者各就地立名，皆非城郭之重。"),
    (u"甲二・第八章導言削複語",
     u"板塊之歸屬與條號俱見下之矩陣，其條號之歸俱見下之矩陣（1〜90 各歸一次，不重不漏）。",
     u"板塊之歸屬與條號俱見下之矩陣（1〜90 各歸一次，不重不漏）。"),
    (u"甲三・第八章小結之條數",
     u"他用這四十五道護欄", u"他用這%s道護欄" % cn(n8)),
    (u"甲四・過渡語之章名歸今制",
     u"**第九章（九十單提·下）**", u"**第九章（九十單提·板塊四至五）**"),
    (u"甲五・第九章小結之條數與框架",
     u"九十單提法後半部這四十五條森嚴壁壘",
     u"九十單提法板塊四至五這%s條森嚴壁壘" % cn(n9)),
    (u"甲六・第九章結語之框架",
     u"佛陀在九十單提法的後半部，", u"佛陀在九十單提法的板塊四至五，"),
]
for tag, a, b in CUTS:
    hit = [i for i, s in enumerate(L) if a in s]
    assert len(hit) == 1, (tag, hit)
    i = hit[0]
    assert L[i].count(a) == 1
    L[i] = L[i].replace(a, b)
    print(u"【%s】L%d" % (tag, i + 1))
    print(u"    今：%s" % L[i][:150])

out = NL.join(L)
assert out.count(u"\r") == len(L) - 1 == out.count(u"\n"), u"CRLF 自證失敗"
body = out.encode("utf-8")
if raw.startswith(b"\xef\xbb\xbf"):
    body = b"\xef\xbb\xbf" + body
print(u"【書】%d 行｜%d B｜sha %s" % (len(L), len(body), hashlib.sha256(body).hexdigest()[:12]))

# ── 產生器一刀：附錄之『本線』已非線 ────────────────────────────
GEN = os.path.join(ROOT, u"_work", u"gen_appendix.py")
g = io.open(GEN, encoding="utf-8").read()
GA, GB = u"其索引列於本線之末。", u"其索引列於本專題之末。"
assert g.count(GA) == 1, g.count(GA)
g2 = g.replace(GA, GB)
print(u"【產生器】gen_appendix：%s → %s" % (GA, GB))

# ── claimchk 增第五式：章內板塊條數宣稱 ─────────────────────────
CC = os.path.join(ROOT, u"_work", u"claimchk.py")
c = io.open(CC, encoding="utf-8").read()
ANCH = u'print(u"== 跨章宣稱 %d 條｜全書案例 %d 則｜地圖小節 %d｜累計不符 %d" % (n3, TOTAL, n_map, n_bad))'
assert c.count(ANCH) == 1
ADD = u'''
# 第五式（第 164 輪立）：章內「這N道護欄／這N條森嚴壁壘」之條數，對該章板塊矩陣之自算總數。
# 緣起：五板塊重組後第八・九章已非各四十五條，而此二句不成既有宣稱句式，三十尺俱綠而病在冊。
# 管轄：唯九十單提兩章（矩陣在冊者），句中之數須與矩陣合；管轄區數與命中數同印（M=0 之綠不是綠）。
BLK_TOT, _cur, _in = {}, None, False
for _s in L:
    _m = re.match(u"^# 第([八九])章", _s)
    if _m:
        _cur = _m.group(1)
        BLK_TOT.setdefault(_cur, [0, len(L)])
    if re.match(u"^【九十單提法·板塊", _s):
        _in = True
        continue
    if _in and _s.startswith(u"```"):
        _in = False
        continue
    if _in and _cur:
        _m2 = re.match(u"^[│├└]?\\\\s*([0-9][0-9 ]*)$", _s)
        if _m2:
            BLK_TOT[_cur][0] += len(_m2.group(1).split())
for _k in BLK_TOT:
    _a = next(i for i, x in enumerate(L) if x.startswith(u"# 第" + _k + u"章"))
    _z = next((i for i in range(_a + 1, len(L)) if L[i].startswith(u"# ")), len(L))
    BLK_TOT[_k][1] = (_a, _z)
CLAIM5 = re.compile(u"這([〇零一二三四五六七八九十百]{1,6})(道護欄|條森嚴壁壘)")
n5 = 0
for _k, (_t, (_a, _z)) in sorted(BLK_TOT.items()):
    for i in range(_a, _z):
        for m in CLAIM5.finditer(L[i]):
            v = cn2int(m.group(1))
            n5 += 1
            print(u"%s 第%s章條數｜宣稱 %s%s｜矩陣實算 %d｜L%d"
                  % (u"✓" if v == _t else u"✗", _k, m.group(1), m.group(2), _t, i + 1))
            if v != _t:
                n_bad += 1
print(u"== 第五式管轄：矩陣 %d 章（%s）｜宣稱 %d 句｜累計不符 %d"
      % (len(BLK_TOT), u"・".join(u"%s:%d條" % (k, v[0]) for k, v in sorted(BLK_TOT.items())), n5, n_bad))
assert len(BLK_TOT) == 2 and n5 >= 2, u"第五式管轄或命中為 0——尺啞非綠"
if u"--negtest" in sys.argv:
    _k = sorted(BLK_TOT)[0]
    _t, (_a, _z) = BLK_TOT[_k]
    _fake = u"他用這%s道護欄" % u"九十九"
    _hit = any(CLAIM5.search(_fake) and cn2int(CLAIM5.search(_fake).group(1)) != _t for _ in (0,))
    print(u"負測｜植『九十九道護欄』於第%s章（實 %d）：%s" % (_k, _t, u"逮" if _hit else u"放"))
    assert _hit, u"負測未逮"
'''
c2 = c.replace(ANCH, ANCH + ADD)
print(u"【尺】claimchk 增第五式（章內板塊條數）＋負測")

if GO:
    bk = HP.bakpath(u"r164")
    io.open(bk, "wb").write(raw)
    io.open(HP.SRC, "wb").write(body)
    assert io.open(HP.SRC, "rb").read() == body, u"回讀不合"
    io.open(GEN, "w", encoding="utf-8", newline=u"").write(g2)
    io.open(CC, "w", encoding="utf-8", newline=u"").write(c2)
    print(u"已寫入；備檔 %s" % os.path.basename(bk))