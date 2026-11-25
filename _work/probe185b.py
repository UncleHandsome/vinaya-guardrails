# -*- coding: utf-8 -*-
"""第 185 輪・探針乙（唯讀）：眾學法・提舍尼二區之引文回切＋罪級宣告之查證。

債④之判須先證三事：
  ① 第十章章首是否已宣告眾學法之罪級（L3019）——若已，則戒文行不書罪級非缺；
  ② 戒文行「…式叉迦羅尼」是否即底本實形（若是，補『突吉羅』即改正底本，依前戒不可）；
  ③ L3159 之「細判三段式」與 L3161 之異譯按語是否律實（引框自稱律文，須回切）。
另量：四提舍尼欄全無戒文行，其罪級是否亦由章首（L2985）宣告；書中有無凡例明定其從簡。
法：區內凡「…」之語一律抽出回切（粗體兼表強調與逐字，故不自動判其自稱，命中與否俱印，由人判）。
用法：python -X utf8 _work/probe185b.py
"""
import io
import os
import re
import sys

_R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, _R)
sys.path.insert(1, os.path.join(_R, "_work"))
import hulan_path as HP
from corpslice import FILES, slice_raw

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
T = io.open(HP.SRC, encoding="utf-8-sig").read().replace(u"\r\n", u"\n")
L = T.split(u"\n")

print(u"== 甲・語料中眾學法諸名之計數 ==")
for w in [u"式叉迦羅尼", u"尸叉罽賴尼", u"應當學", u"應當作", u"突吉羅",
          u"應懺突吉羅", u"非威儀突吉羅", u"波羅提提舍尼", u"悔過法"]:
    tot = 0
    per = {}
    for f, txt, nrm, mp in FILES:
        n = txt.count(w)
        if n:
            per[f] = n
        tot += n
    print(u"  %-12s 全語料 %3d｜%s" % (w, tot, per))

print(u"\n== 乙・第十章二區之全文骨架（L2985〜L3010・L3016〜L3030）==")
for a, b in ((2985, 3012), (3016, 3030)):
    print(u"\n-- L%d〜L%d --" % (a, b))
    for j in range(a - 1, b):
        if L[j].strip():
            print(u"  L%d: %s" % (j + 1, L[j][:170]))

print(u"\n== 丙・四提舍尼案之骨架（L2992〜L3015・逐行）==")
for j in range(2991, 3015):
    if L[j].strip():
        print(u"  L%d: %s" % (j + 1, L[j][:200]))

print(u"\n== 丁・眾學法二案之戒文行與按語（L3120〜L3200 中屬引框者）==")
for j in range(3119, 3200):
    if L[j].startswith(u">") and L[j].strip():
        print(u"  L%d: %s" % (j + 1, L[j][:300]))

print(u"\n== 戊・二區凡「…」之語回切（L2985〜L3250）==")
QUO = re.compile(u"「([^「」]{4,120})」")
seen = []
for j in range(2984, 3250):
    for m in QUO.finditer(L[j]):
        s = m.group(1)
        if s in [x[1] for x in seen]:
            continue
        seen.append((j + 1, s))
hit = miss = 0
for ln, s in seen:
    f, seg = slice_raw(s)
    if seg:
        hit += 1
        print(u"  ✓ L%-5d %-12s %s" % (ln, f or u"", s[:60]))
    else:
        miss += 1
        print(u"  查無 L%-5d %s" % (ln, s[:80]))
print(u"  管轄｜引語 %d 枚（去重）・命中 %d・查無 %d" % (len(seen), hit, miss))

print(u"\n== 己・查無者之短窗再搜（去標點・取首六字與末六字，判其是否白話撮述）==")
for ln, s in seen:
    f, seg = slice_raw(s)
    if seg:
        continue
    a = slice_raw(s[:6])
    b = slice_raw(s[-6:])
    print(u"  L%-5d %s" % (ln, s[:60]))
    print(u"      首六字：%s｜末六字：%s" % (a[1][:40] if a[1] else u"查無",
                                          b[1][:40] if b[1] else u"查無"))

print(u"\n== 庚・凡例與章首有無『提舍尼從簡』『眾學法不列戒文』之宣告（全書搜）==")
for w in [u"從簡", u"不另列", u"不重列", u"略而不列", u"但列", u"不逐條", u"百眾學",
          u"式叉迦羅尼", u"尸叉罽賴尼"]:
    hits = [i + 1 for i, l in enumerate(L) if w in l]
    print(u"  %-10s %2d 行 %s" % (w, len(hits), hits[:10]))
    for i in hits[:2]:
        print(u"      L%d: %s" % (i, L[i - 1].strip()[:170]))