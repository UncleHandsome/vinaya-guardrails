# -*- coding: utf-8 -*-
"""第 166 輪補：『－』之帳須辨部、須併號，其導言須涵蓋新三類（舊語只稱「篇首共戒」，今不實）。
用法：python -X utf8 _work/fix166b.py [--go]
"""
import io
import os
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GO = u"--go" in sys.argv
GA = os.path.join(ROOT, u"_work", u"gen_appendix.py")
g = io.open(GA, encoding="utf-8").read()

# ── ① 『－』之帳：辨部（甲乙同篇名者今兩見）＋同篇連號併為一段 ──────────
A = u'''_dr, _dn, _dl, _pian = 0, 0, [], u""
for _s in md:
    if _s.startswith(u"## "):
        _pian = _s[3:]
        continue
    if _s.endswith(u"｜書中：－"):
        mm = re.match(u"^(\\\\d+)(?:～(\\\\d+))?\\\\. ", _s)
        a, b = int(mm.group(1)), int(mm.group(2) or mm.group(1))
        _dr += 1
        _dn += b - a + 1
        nm = _pian.split(u"：")[-1].split(u"（")[0]
        _dl.append(u"%s第%d%s號" % (nm, a, (u"～%d" % b) if b > a else u""))'''
B = u'''_dr, _dn, _seg, _pian = 0, 0, [], u""
for _s in md:
    if _s.startswith(u"## "):
        _pian = _s[3:]
        continue
    if _s.endswith(u"｜書中：－"):
        mm = re.match(u"^(\\\\d+)(?:～(\\\\d+))?\\\\. ", _s)
        a, b = int(mm.group(1)), int(mm.group(2) or mm.group(1))
        _dr += 1
        _dn += b - a + 1
        # 第 166 輪：乙部補三篇後，甲乙兩部同有「百眾學法」「七滅諍法」——不辨部則兩帳相混。
        _bu = _pian[0]
        nm = _pian.split(u"：")[-1].split(u"（")[0]
        if _seg and _seg[-1][0] == _bu and _seg[-1][1] == nm and _seg[-1][3] + 1 == a:
            _seg[-1][3] = b
        else:
            _seg.append([_bu, nm, a, b])
_dl = [u"%s・%s第%d%s號" % (bu, nm, a, (u"～%d" % b) if b > a else u"")
       for bu, nm, a, b in _seg]'''
assert g.count(A) == 1, g.count(A)
g2 = g.replace(A, B)

# ── ② 導言：『－』之故今有三類，舊語只稱篇首共戒，已不實 ────────────────
C = u'''      u"另須辨明：篇首數號乃與前部共通之條，律文但云「義如上」而不別宣，本表遂不指落點——"
      u"今作『－』者凡@@DASHR@@行，其號計@@DASHN@@（@@DASHL@@），俱此類也，非缺漏、非刪削；"
      u"其義見前部同篇之號，不可於此部另指。除上數處外，諸號悉有落點。", u"",'''
D = u'''      u"另須辨明：『－』者謂本表不指落點，其故有三——一者與前部共通之條，律但云「義如上」而不別宣，"
      u"其義見前部同篇，不可於此部另指；二者律於尼端合宣數條，或明云與大僧戒無異而不出其文，"
      u"本表但列其號以存戒本之全，不強造戒文；三者其條本書尚未別立解剖（尼端八提舍尼是也）。"
      u"今作『－』者凡@@DASHR@@行，其號計@@DASHN@@（@@DASHL@@），非缺漏、非刪削。"
      u"除上數處外，諸號悉有落點。", u"",'''
assert g2.count(C) == 1, g2.count(C)
g2 = g2.replace(C, D)
print(u"【產生器】『－』之帳辨部併號；導言改三類之辨（共戒・律不出文・書未解剖）")

if GO:
    io.open(GA, "w", encoding="utf-8", newline=u"").write(g2)
    print(u"已寫入")