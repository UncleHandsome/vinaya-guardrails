# -*- coding: utf-8 -*-
"""《十誦律》語料源（說一切有部，大正藏 T23n1435，六十一卷）——第 114 輪建。

用途：供五部律比較之取證（暫不入書；書今凡例仍稱「唯《五分律》」）。
口徑：本語料由 CBETA TEI-XML 轉出（_work/mk_ship.py）：正文取 <lem>，棄 <rdg>（異讀）與
      <note>（校注）；<g ref> 之字面照錄；每卷前加「十誦律卷第X」，以存卷次。
      比對時折標點與空白（與 `wufen` 同法），故引文只可異標點，不可異字。
      異體（凈／淨、謦欬／謦咳）不折——語料如何，引文即如何。
"""
import io
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILES = (u"01-10原文.txt", u"11-20原文.txt", u"21-30原文.txt",
         u"31-40原文.txt", u"41-50原文.txt", u"51-61原文.txt")
PUNC = re.compile(u"[，、：；。（）「」『』…—·\\s\\*！？　]")
_FLAT = None


def flat():
    """全典折標點之連寫，供子串比對。"""
    global _FLAT
    if _FLAT is None:
        buf = []
        for f in FILES:
            p = os.path.join(ROOT, u"十誦律", f)
            buf.append(io.open(p, encoding="utf-8", newline="").read())
        _FLAT = PUNC.sub(u"", u"".join(buf))
    return _FLAT


def norm(s):
    return PUNC.sub(u"", s)


def has(s):
    parts = [p for p in re.split(u"…+", s) if norm(p)]
    return bool(parts) and all(norm(p) in flat() for p in parts)


def where(key, span=40):
    i = flat().find(norm(key))
    return u"" if i < 0 else flat()[max(0, i - span):i + span]


if __name__ == "__main__":
    import sys
    sys.stdout.reconfigure(encoding="utf-8")
    import glob
    print(u"十誦律語料：%d 字（折標點後 %d）" % (
        sum(len(io.open(os.path.join(ROOT, u"十誦律", f), encoding="utf-8").read()) for f in FILES),
        len(flat())))
    for k in (u"四波羅夷法", u"僧殘法", u"毘尼序", u"比丘尼"):
        print(u"%-8s %s" % (k, u"有" if has(k) else u"無"))
