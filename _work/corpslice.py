# -*- coding: utf-8 -*-
"""corpslice.py ——律句之回切器（共器：逐字引文不從記憶重打，第 139・148 輪之教）。

法：以 `_tk.norm` 之形在《四分律》六十卷中定位（標點・空白皆折），再以位址映射回**原檔實形**，
    故回傳者即檔中實形（含律文自有之標點）；tail=True 方帶行末句調（。！？；），預設不帶。
用法：from corpslice import Q, V, audit
        line = u'律作%s，故……' % V(u"受已乃至衣時應畜")
      Q(needle) 回原檔實形（查無即擲）；V(needle) 回款①式樣；audit([...]) 印命中表。
邊界：只證『連寫可見』，不證『落在本條』——引何條之文仍由人判（指針須另查，勿假此器代）。
"""
import glob
import io
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
for _p in (ROOT, os.path.join(ROOT, u"_work")):
    if _p not in sys.path:
        sys.path.insert(0, _p)
import _tk  # noqa: E402

FILES = []
for _f in sorted(glob.glob(os.path.join(ROOT, u"原文", u"*.txt"))):
    _txt = re.sub(r"\s*", u"", io.open(_f, encoding="utf-8-sig", errors="replace").read())
    _nrm, _mp = u"", []
    for _i, _c in enumerate(_txt):
        _n = _tk.norm(_c)
        if _n:
            _nrm += _n
            _mp.append(_i)
    FILES.append((os.path.basename(_f), _txt, _nrm, _mp))


def slice_raw(needle, tail=False):
    """回（檔名，原檔實形）；查無回 (None, None)。"""
    nq = _tk.norm(needle)
    if not nq:
        return None, None
    for f, txt, nrm, mp in FILES:
        i = nrm.find(nq)
        if i >= 0:
            b = mp[i + len(nq) - 1] + 1
            marks = u"。！？；"
            k = 0
            while tail and k < 2 and b < len(txt) and txt[b] in marks:
                b += 1
                k += 1
            return f, txt[mp[i]:b]
    return None, None


def Q(needle, tail=False):
    f, seg = slice_raw(needle, tail)
    if seg is None:
        raise AssertionError(u"律查無：%s" % needle[:40])
    return seg


def V(needle, tail=False):
    return u"「**" + Q(needle, tail) + u"**」"


def audit(needles):
    """印命中表，回（命中數，查無名單）。"""
    miss = []
    for n in needles:
        f, seg = slice_raw(n)
        print(u"  %-4s｜%-14s｜%s" % (u"✓" if seg else u"查無", f or u"—", (seg or n)[:52]))
        if seg is None:
            miss.append(n)
    print(u"管轄｜需 %d 枚・命中 %d・查無 %d" % (len(needles), len(needles) - len(miss), len(miss)))
    return len(needles) - len(miss), miss


if __name__ == u"__main__":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    n, miss = audit([u"受已乃至衣時應畜", u"不自言作，應如優婆私所說治", u"必不是一句真話之詞"])
    sys.exit(0 if (n == 2 and miss == [u"必不是一句真話之詞"]) else 1)
