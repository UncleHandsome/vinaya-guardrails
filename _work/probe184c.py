# -*- coding: utf-8 -*-
"""第 184 輪・探針丙（唯讀）：書中自制之查——「第N重」於靶點欄是何義？

外路指「機械貼標籤」。依歷戒（報告常把書中既有自制當新創），先查書之自制：
  ① 章目全景與「城郭宮殿之喻」所在章；
  ② 該章對四重／外圍之譬喻全文（此即靶點掛名之法源）；
  ③ 全書「靶點」一詞出現於 134 欄之外者（凡例・導言・方法論之宣告）；
  ④ 「根本」「四重」「所護」「通向」「滑坡」「防線」等判準語之分布（兼盯其簡形 U+7EBF）；
  ⑤ 無戒文欄之 56 欄：其案內有何欄名（罪級法源之缺口須點名，不得默認為犍度）。
只量不改。用法：python -X utf8 _work/probe184c.py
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

print(u"== 甲・章目全景 ==")
CH = [(i + 1, l) for i, l in enumerate(L) if re.match(u"^# ", l)]
for n, l in CH:
    print(u"  L%-5d %s" % (n, l[:78]))

print(u"\n== 乙・『城郭宮殿』與四重譬喻之所在 ==")
KEY = [u"城郭", u"宮殿", u"護城河", u"內城牆", u"國王心臟", u"四重", u"平行雙翼"]
for k in KEY:
    hits = [i + 1 for i, l in enumerate(L) if k in l]
    print(u"  %-8s %3d 行 %s" % (k, len(hits), hits[:14]))

print(u"\n== 丙・『靶點』一詞於 134 欄之外者 ==")
HEAD = re.compile(u"^\\s*(?:\\*\\s*)?\\*\\*【防禦靶點】")
out = [(i + 1, L[i]) for i in range(len(L)) if u"靶點" in L[i] and not HEAD.match(L[i])]
print(u"其數：%d 行" % len(out))
for n, l in out:
    print(u"  L%-5d %s" % (n, l.strip()[:220]))

print(u"\n== 丁・判準語之分布（全書）==")
JIAN = chr(0x9632) + chr(0x7EBF)   # 簡形盯探：防 U+9632＋「線」之簡形 U+7EBF，非正字故以碼位構造
for k in [u"根本戒", u"根本重戒", u"所護", u"通向", u"滑坡", u"防線", JIAN, u"同構",
          u"互為表裡", u"心理結構", u"非謂本罪", u"本罪"]:
    hits = [i + 1 for i, l in enumerate(L) if k in l]
    print(u"  %-10s %3d 行 %s" % (k, len(hits), hits[:12]))

print(u"\n== 戊・無戒文欄之 56 欄：案內欄名普查 ==")
WEN = re.compile(u"【(?:第[0-9一二三四五六七八九十]+條\\s*)?(?:條文|初制戒文|重制戒文)】：")
heads = [i for i, l in enumerate(L) if HEAD.match(l)]


def prev(i, pat):
    for j in range(i - 1, -1, -1):
        if re.search(pat, L[j]):
            return j
    return -1


LAB = re.compile(u"【([^【】：]{2,24})】：")
noW = []
for i in heads:
    ci = prev(i, u"^#### ")
    if any(WEN.search(L[j]) for j in range(max(ci + 1, 0), i)):
        continue
    labs = collections.Counter()
    for j in range(max(ci + 1, 0), i):
        for m in LAB.finditer(L[j]):
            labs[m.group(1)] += 1
    noW.append((i + 1, (L[ci][5:].strip() if ci >= 0 else u"（無案題）"), dict(labs)))
print(u"其數：%d 欄" % len(noW))
agg = collections.Counter()
for n, c, d in noW:
    for k, v in d.items():
        agg[k] += v
print(u"  欄名合計：%s" % dict(agg.most_common(14)))
print(u"  逐欄（案內欄名）：")
for n, c, d in noW:
    print(u"    L%-5d %-52s %s" % (n, c[:52], u"・".join(u"%s×%d" % (k, v) for k, v in d.items())[:96]))