# -*- coding: utf-8 -*-
"""第 184 輪・探針丁（唯讀）：書中判準之法源——『重』字之辨・結戒十句義・靶點詞彙全景。

探針丙已得 L1070「另辨一名：本書用『重』字有數義」之宣告。本探針取其全文與上下文，
並查第四章「結戒十句義」是否即和合／少欲／譏嫌諸法益之既有法源，及其在靶點欄之能見度。
另列 366 個【…】靶點語之全頻譜（判準須立在既有詞彙上，不可另造新名）。
只量不改。用法：python -X utf8 _work/probe184d.py
"""
import os as _os
import sys as _sys

_ROOT = _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))
_sys.path.insert(0, _ROOT)
_sys.path.insert(1, _os.path.join(_ROOT, "_work"))
import hulan_path as HP
import collections
import io
import re
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
T = io.open(HP.SRC, encoding="utf-8-sig").read().replace(u"\r\n", u"\n")
L = T.split(u"\n")
HEAD = re.compile(u"^\\s*(?:\\*\\s*)?\\*\\*【防禦靶點】")
heads = [i for i, l in enumerate(L) if HEAD.match(l)]
SPANS = []
for i in heads:
    for s in re.findall(u"【([^【】]{1,120})】", L[i]):
        if s != u"防禦靶點":
            SPANS.append((i + 1, s))

print(u"== 甲・L1070『重』字之辨：全文與其上下文 ==")
for j in range(1063, 1076):
    print(u"L%d: %s" % (j + 1, L[j].rstrip()))

print(u"\n== 乙・第三章城郭之喻：模型宣告諸行 ==")
for j in range(981, 1155):
    l = L[j]
    if any(k in l for k in (u"核心", u"宮牆", u"雙翼", u"護城河", u"第一重", u"第二重", u"第五重")):
        print(u"L%d: %s" % (j + 1, l.strip()[:200]))

print(u"\n== 丙・第四章結戒十句義：章內諸行 ==")
for j in range(1154, 1291):
    l = L[j].strip()
    if l:
        print(u"L%d: %s" % (j + 1, l[:190]))

print(u"\n== 丁・十句義之詞於全書與靶點欄之能見度 ==")
TEN = [u"攝取於僧", u"令僧歡喜", u"令僧安樂", u"未信者信", u"已信者", u"難調者",
       u"慚愧者", u"斷現在有漏", u"斷未來有漏", u"正法久住", u"十句義", u"句義"]
for k in TEN:
    a = [i + 1 for i, l in enumerate(L) if k in l]
    b = [n for n, s in SPANS if k in s]
    print(u"  %-10s 全書 %3d 行 %-28s 靶點 %d %s" % (k, len(a), str(a[:8]), len(b), b[:6]))

print(u"\n== 戊・靶點語之全頻譜（去『第N重』之掛名後，按首六字歸類）==")
print(u"靶點語總數 %d｜去重 %d" % (len(SPANS), len({s for _n, s in SPANS})))
cnt = collections.Counter(s for _n, s in SPANS)
for s, v in cnt.most_common(40):
    print(u"  %2d  %s" % (v, s[:88]))

print(u"\n== 己・他法益關鍵詞於靶點欄之逐欄點名 ==")
for k in [u"和合", u"僧團", u"少欲", u"知足", u"譏嫌", u"慈心", u"信施", u"威儀", u"正法"]:
    hit = [(n, s) for n, s in SPANS if k in s]
    print(u"  %-4s %2d 語 %s" % (k, len(hit), [n for n, _s in hit][:14]))

print(u"\n== 庚・第十章提舍尼四項之骨架（L2985〜3015）==")
for j in range(2984, 3015):
    print(u"L%d: %s" % (j + 1, L[j].rstrip()[:170]))