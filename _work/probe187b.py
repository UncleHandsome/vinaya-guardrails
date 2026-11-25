# -*- coding: utf-8 -*-
"""第 187 輪・四提舍尼初制戒文取證（唯讀）。

從各現引文首句定位原檔，向前找最近「欲說戒者當如是說」，再取其後第一層外引號；
    印現引文前綴、初制全形、原檔跨度，供 fix187a 回切。
用法：python -X utf8 _work/probe187b.py
"""
import io
import os
import sys

_R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
for _p in (_R, os.path.join(_R, "_work")):
    if _p not in sys.path:
        sys.path.insert(0, _p)
import hulan_path as HP
import corpslice as CS
import _tk

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
L = HP.text().split(chr(13) + chr(10))
ANCHORS = {
    6404: u"若比丘，入村中自受比丘尼食食者",
    6405: u"若比丘至白衣家內食",
    6406: u"若比丘知是學家",
    6407: u"若比丘在阿蘭若",
}


def extract(anchor):
    nq = _tk.norm(anchor)
    for f, txt, nrm, mp in CS.FILES:
        i = nrm.find(nq)
        if i < 0:
            continue
        a = mp[i]
        lead = txt.rfind(u"欲說戒者當如是說", 0, a)
        assert lead >= 0, u"無初制引句"
        op = txt.rfind(u"「", 0, lead)
        assert op >= 0, u"無包住宣句之外引號"
        cl = txt.find(u"」", lead)
        assert cl >= 0, u"外引號未閉合"
        colon = txt.find(u"：", lead, cl)
        assert colon >= 0, u"宣句後無冒號"
        q = txt[colon + 1:cl]
        return f, q, txt[op + 1:cl]
    raise AssertionError(u"anchor 查無：%s" % anchor)


for n, anchor in ANCHORS.items():
    f, q, raw = extract(anchor)
    print(u"\n===== L%d｜%s =====" % (n, f))
    print(u"初制：%s" % q)
    print(u"原跨度：%s" % raw)
    print(u"現引文前 80：%s" % L[n - 1][:80])
    assert L[n - 1].find(q) >= 0, u"現引文不含此初制全形"
