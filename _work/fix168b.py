# -*- coding: utf-8 -*-
"""第 168 輪補：sigchk 丙軸之「未覆核而掛號」原只查題詞署名行，正文按語不在管轄——
L4229 之自違遂漏。今拓為全書同句共見之檢，並植負測。
用法：python -X utf8 _work/fix168b.py [--go]
"""
import io
import os
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GO = u"--go" in sys.argv
P = os.path.join(ROOT, u"_work", u"sigchk.py")
s = io.open(P, encoding="utf-8").read()

A = u"# ── 丁軸（第 56 輪附六）：正文之『括某書之旨』須可驗 ────────────────────"
assert s.count(A) == 1
ADD = u'''# 丙之二（第 168 輪拓）：凡例「未覆核者不得掛號」是**全書**之約，不限題詞。
# 舊丙只扫 `> ——` 署名行，故正文按語中「其文未及逐覆…（大正藏 T22n1431）」之自違漏網。
# 今以同句共見為判：一行之內既稱未覆核、又掛 T 號者，即紅。管轄兩側之數俱印（M=0 之綠不是綠）。
UNVER = re.compile(u"未及逐覆|未及覆核|未逐字覆核|未能逐字覆核|未覆核|本地未收|今未入冊|無從覆核|未及逐字")
_n_can = sum(len(CANON.findall(x)) for x in V)
_n_unv = sum(1 for x in V if UNVER.search(x))
for n, n_line in enumerate(V):
    if CANON.search(n_line) and UNVER.search(n_line):
        bing.append((n + 1, u"未覆核而掛冊號（凡例全書之約）", n_line.strip()[:60]))
print(u"丙二｜全書 T 號 %d 枚・未覆核之稱 %d 行｜同句共見須 0" % (_n_can, _n_unv))
assert _n_can > 0 and _n_unv > 0, u"丙二管轄一側為 0，尺啞非綠"
if u"--negtest" in sys.argv:
    _fake = u"其說在《四分比丘尼戒本》（大正藏 T22n1431），其文未及逐覆。"
    _hit = bool(CANON.search(_fake) and UNVER.search(_fake))
    print(u"負測・丙二｜植『未及逐覆＋T22n1431』於一行，逮 %s（宜逮）" % (u"是" if _hit else u"否"))
    assert _hit, u"丙二負測未逮"

'''
s2 = s.replace(A, ADD + A)
print(u"【尺】sigchk 增丙二：未覆核而掛冊號，全書同句共見（舊只查題詞署名行）")
if GO:
    io.open(P, "w", encoding="utf-8", newline=u"").write(s2)
    print(u"已寫入")