# -*- coding: utf-8 -*-
"""第 184 輪・探針戊（唯讀・語料）：外路所舉五事之律據——因緣・呵責・結罪・法益。

外路指「藏衣缽・乞美食・七日藥一律掛第二重盜戒；生草便溺・不瞻病掛第三重殺戒，
忽略僧團和合・少欲知足・息世譏嫌諸法益」。依 182／183 之戒（查無≠無），
每事以名・物・事三軸各搜（含單字廣搜），印已搜之形與命中數，再取窗讀其呵責與結罪。
窗內另標四法益之有無：譏嫌（息世譏嫌）・少欲知足・和合僧團・慈心護生。
只量不改。用法：python -X utf8 _work/probe184e.py
"""
import os as _os
import sys as _sys

_ROOT = _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))
_sys.path.insert(0, _ROOT)
_sys.path.insert(1, _os.path.join(_ROOT, "_work"))
import corpslice as CS
import _tk
import io
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")


def hits(needle):
    nq = _tk.norm(needle)
    out = []
    if not nq:
        return out
    for f, txt, nrm, mp in CS.FILES:
        st = 0
        while True:
            i = nrm.find(nq, st)
            if i < 0:
                break
            out.append((f, i, txt, nrm, mp))
            st = i + 1
    return out


def window(needle, before=760, after=340, k=0):
    hs = hits(needle)
    if len(hs) <= k:
        return None, None
    f, i, txt, nrm, mp = hs[k]
    nq = _tk.norm(needle)
    a = mp[max(0, i - before)]
    b = mp[min(len(nrm) - 1, i + len(nq) + after)] + 1
    return f, txt[a:b]


CASES = [
    (u"甲・藏他衣鉢戒（比丘單提第58條）",
     [u"藏他衣鉢", u"藏他衣缽", u"藏他鉢", u"藏衣鉢", u"藏他衣", u"舉他衣鉢", u"藏他"],
     u"藏他衣鉢"),
    (u"乙・乞美食戒（比丘單提第40條）",
     [u"無病自為", u"乞美食", u"自為乞美食", u"乞好食", u"美食", u"乞酥", u"乞乳"],
     u"無病自為"),
    (u"丙・七日藥戒（比丘捨墮第26條）",
     [u"齊七日得服", u"七日藥", u"殘藥酥", u"如王瓶沙庫藏", u"瓶沙庫藏", u"畢陵伽婆蹉"],
     u"齊七日得服"),
    (u"丁・生草上大小便（眾學法・尼單提第77～78條）",
     [u"生草上大小便", u"生草上", u"青草上", u"草上大小便", u"大小便", u"生草"],
     u"生草上"),
    (u"戊・瞻病（犍度・雜犍度／法犍度）",
     [u"不相瞻病", u"瞻病", u"看病比丘", u"若不相瞻病", u"瞻視"],
     u"瞻病"),
]
YI = [u"譏嫌", u"呵責", u"癡人", u"多種有漏處最初犯戒", u"十句義", u"少欲", u"知足",
      u"和合", u"慈心", u"慈悲", u"惱他", u"憂惱", u"殺心", u"害心"]

SEL = [a for a in sys.argv[1:] if a in u"甲乙丙丁戊"]
for title, forms, main in CASES:
    if SEL and title[0] not in SEL:
        continue
    print(u"\n" + u"=" * 78)
    print(u"== %s ==" % title)
    print(u"-- 已搜之形與命中數（名・物・事三軸）--")
    for fm in forms:
        hs = hits(fm)
        fs = sorted({h[0] for h in hs})
        print(u"  %-14s %3d 處 %s" % (fm, len(hs), u"・".join(fs)[:88]))
    hs = hits(main)
    if not hs:
        print(u"  ⚠主形查無，改以次形取窗")
        main = next((fm for fm in forms if hits(fm)), None)
        hs = hits(main) if main else []
    for k in range(min(2, len(hs))):
        f, w = window(main, k=k)
        if w is None:
            continue
        print(u"\n-- 窗%d（%s・主形「%s」・前760後340）--" % (k + 1, f, main))
        print(w)
        print(u"  窗內法益語：%s" % u"・".join(
            u"%s×%d" % (y, w.count(y)) for y in YI if y in w))