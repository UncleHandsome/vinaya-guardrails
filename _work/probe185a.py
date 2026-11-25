# -*- coding: utf-8 -*-
"""第 185 輪・探針甲（唯讀）：44「無法源」靶點欄之分類——器之盲側乎？書之缺乎？

承 184 債④：「有戒文行而其文無罪級詞者 2 欄（L3146/L3176，俱第十章眾學法）…
是否補其罪級於戒文行，屬字句之修，宜另輪量而後刀。」
然 44 欄非盡同病，先分其三：
  甲・器不識其戒文之形（欄名非【…條文】／【…戒文】）——**器之病**，須擴判式或明記其盲側；
  乙・犍度諸案本無戒文（律制即其法源）——**律之實**，非書之病；
  丙・戒文行實存而其文無罪級詞——**候刀之真候選**。
又量：罪級詞若見於案內他處（散文・律制・剖析），則「無法源」只是判式之窄，非書之缺。
法源不兩抄：ROWS 取 probe184b（runpy），判式不在本檔重寫。
用法：python -X utf8 _work/probe185a.py
"""
import collections
import contextlib
import io
import os
import re
import runpy
import sys

_R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, _R)
sys.path.insert(1, os.path.join(_R, "_work"))
import hulan_path as HP


class _Quiet(io.StringIO):
    def reconfigure(self, **kw):
        pass


_buf = _Quiet()
with contextlib.redirect_stdout(_buf):
    _G = runpy.run_path(os.path.join(_R, "_work", "probe184b.py"))
ROWS = _G["ROWS"]
GRADE = _G["GRADE"]
ORDER = _G["ORDER"]
grades_of = _G["grades_of"]

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
T = io.open(HP.SRC, encoding="utf-8-sig").read().replace(u"\r\n", u"\n")
L = T.split(u"\n")

LAB = re.compile(u"【([^【】：]{1,30})】：")
NO = [r for r in ROWS if r["src"] == u"（無法源）"]
print(u"== 甲・44 無法源欄之案內欄名普查 ==")
print(u"無法源欄 %d（須 44）" % len(NO))
assert len(NO) == 44

CLS = collections.Counter()
DETAIL = []
for r in NO:
    i = r["line"] - 1
    ci = i
    while ci > 0 and not L[ci].startswith(u"#### "):
        ci -= 1
    blk = L[ci:i]
    labs = [m.group(1) for l in blk for m in LAB.finditer(l)]
    has_wen = any((u"條文" in x or u"戒文" in x) for x in labs)
    has_lu = any(u"律制" in x for x in labs)
    # 罪級詞見於案內何處（不限戒文行）
    where = collections.Counter()
    for l in blk:
        gs = grades_of(l)
        if not gs:
            continue
        m = LAB.search(l)
        key = m.group(1) if m else (u"（散文・無欄名）" if not l.startswith(u">") else u"（引框・無欄名）")
        for g in gs:
            where[key] += 1
    if has_wen:
        cls = u"丙・有戒文行而無罪級詞"
    elif has_lu:
        cls = u"乙・有律制欄（罪級詞亦無）"
    else:
        cls = u"甲・無戒文亦無律制欄"
    CLS[cls] += 1
    DETAIL.append((cls, r, labs, where, ci + 1, blk))

for k, v in sorted(CLS.items()):
    print(u"  %-28s %d 欄" % (k, v))

print(u"\n== 乙・逐類點名（欄名去重・罪級詞所在）==")
for cls in sorted(CLS):
    print(u"\n-- %s --" % cls)
    for c, r, labs, where, h, blk in DETAIL:
        if c != cls:
            continue
        print(u"  L%-5d %s" % (r["line"], r["case"][:56]))
        print(u"      欄名：%s" % u"・".join(sorted(set(labs))[:10]))
        print(u"      罪級詞所在：%s" % (dict(where) if where else u"（案內全無罪級詞）"))

print(u"\n== 丙・第十章四提舍尼欄之骨架全文（L2994 為例・至靶點）==")
for c, r, labs, where, h, blk in DETAIL:
    if r["line"] == 2994:
        for j, l in enumerate(blk):
            print(u"  L%d: %s" % (h + j, l[:150]))
        print(u"  L%d: %s" % (r["line"], r["raw"][:150]))

print(u"\n== 丁・眾學法二欄之戒文行與律制行全文 ==")
for c, r, labs, where, h, blk in DETAIL:
    if r["line"] in (3146, 3176):
        print(u"\n-- L%d %s --" % (r["line"], r["case"][:70]))
        for j, l in enumerate(blk):
            if LAB.search(l) and (u"條文" in l or u"戒文" in l or u"律制" in l):
                print(u"  L%d: %s" % (h + j, l[:400]))
        print(u"  靶點：%s" % r["raw"].strip()[:200])

print(u"\n== 戊・全書罪級詞與眾學法之計數 ==")
for w in [u"眾學法", u"突吉羅", u"應當學", u"應當作", u"波羅提提舍尼", u"提舍尼",
          u"越毘尼", u"偷蘭遮", u"偷羅遮"]:
    hits = [i + 1 for i, l in enumerate(L) if w in l]
    print(u"  %-10s %3d 行 %s" % (w, len(hits), hits[:12]))

print(u"\n== 己・書中既言『眾學法…突吉羅』之行（同線或近鄰）==")
zx = [i for i, l in enumerate(L) if u"眾學" in l]
tj = [i for i, l in enumerate(L) if u"突吉羅" in l]
near = [(a + 1, b + 1) for a in zx for b in tj if abs(a - b) <= 3]
print(u"  眾學行 %d・突吉羅行 %d・相距≤3 行者 %d：%s" % (len(zx), len(tj), len(near), near[:14]))
for a, b in near[:8]:
    print(u"    L%d: %s" % (a, L[a - 1].strip()[:160]))
    if b != a:
        print(u"    L%d: %s" % (b, L[b - 1].strip()[:160]))

print(u"\n== 庚・第十章章首之罪級宣告（L2940〜L3000 中含罪級詞者）==")
for j in range(2930, 3010):
    if j < len(L) and grades_of(L[j]):
        print(u"  L%d: %s" % (j + 1, L[j].strip()[:180]))