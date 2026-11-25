# -*- coding: utf-8 -*-
"""第 186 輪・引文候選之語料取證（唯讀）。

逐枚印：norm 命中數、首見檔、原檔實跨度、前 240／後 320 字窗；
    由此判「全文不合」究竟是首句異形、拆段不依序、缺字或書自撰。
用法：python -X utf8 _work/probe186b.py
"""
import os
import sys

_R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
for _p in (_R, os.path.join(_R, "_work")):
    if _p not in sys.path:
        sys.path.insert(0, _p)
import corpslice as CS
import _tk

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
NEEDLES = [
    u"須提那癡人",
    u"世尊爾時以此因緣集比丘僧",
    u"爾時世尊以此因緣集比丘僧",
    u"聽為護身護衣護臥具故",
    u"是我所遮便更作餘事",
    u"若有欲供養我者當供養病人",
    u"瞻病者厭患與非所應食令斷命",
    u"不應久忍大小便",
    u"彼至廁外應彈指若謦咳",
    u"自今已去為舊比丘制法",
    u"若比丘尼度他與童男男子相敬愛",
    u"若比丘尼知女人與童男男子相敬愛",
    u"舒手得及戶",
    u"若悔聽還",
    u"諸惡莫作眾善奉行",
    u"我喝兩口依然能保持正念",
]


def one(nd):
    nq = _tk.norm(nd)
    hits = []
    for f, txt, nrm, mp in CS.FILES:
        start = 0
        while True:
            i = nrm.find(nq, start)
            if i < 0:
                break
            a, b = mp[i], mp[i + len(nq) - 1] + 1
            hits.append((f, a, b, txt[a:b]))
            start = i + 1
    print(u"\n===== %s｜norm %d 字｜命中 %d =====" % (nd, len(nq), len(hits)))
    if not hits:
        return
    f, a, b, raw = hits[0]
    txt = next(t for ff, t, _n, _m in CS.FILES if ff == f)
    print(u"首見 %s｜原跨度：%s" % (f, raw))
    print(u"前窗：%s" % txt[max(0, a - 240):a])
    print(u"後窗：%s" % txt[b:b + 320])
    if len(hits) > 1:
        print(u"其餘命中：%s" % u"｜".join(u"%s:%s" % (ff, rr) for ff, _a, _b, rr in hits[1:8]))


for nd in NEEDLES:
    one(nd)
