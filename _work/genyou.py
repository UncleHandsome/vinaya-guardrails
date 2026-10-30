# -*- coding: utf-8 -*-
"""《根本說一切有部律》語料源（根本說一切有部，大正藏 T23n1442 比丘五十卷＋T23n1443 尼二十卷）——第 116 輪建。

用途：供五部律比較之取證（暫不入書；書今凡例仍稱「唯《五分律》」）。
口徑：由 CBETA TEI-XML 轉出（_work/mk_corpus.py）：正文取 <lem>，棄 <rdg>（異讀）與
      <note>（校注）；<g ref> 之字面照錄；每卷前加「根本說一切有部（苾芻尼）毘奈耶卷第X」。
      比對時折標點與空白（與 `wufen` 同法），故引文只可異標點，不可異字。
      根有之篇名自成一套（波羅市迦・僧伽伐尸沙・泥薩祇波逸底迦・波逸底迦・波羅底提舍尼），
      不得以四分語（波羅夷・僧殘・捨墮・單提・提舍尼）套之。
"""
import io
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PUNC = re.compile(u"[，、：；。（）「」『』…—·\\s\\*！？　]")
_FLAT = None


def files():
    d = os.path.join(ROOT, u"根本說一切有部律")
    return [os.path.join(d, f) for f in sorted(os.listdir(d)) if f.endswith(u".txt")]


def flat():
    global _FLAT
    if _FLAT is None:
        _FLAT = PUNC.sub(u"", u"".join(
            io.open(p, encoding="utf-8", newline="").read() for p in files()))
    return _FLAT


def norm(s):
    return PUNC.sub(u"", s)


def has(s):
    parts = [p for p in re.split(u"…+", s) if norm(p)]
    return bool(parts) and all(norm(p) in flat() for p in parts)


def raw():
    """未折標點之全文——卷題與後文相黏者，須以原文之換行為界取之。"""
    return u"".join(io.open(p, encoding="utf-8", newline=u"").read() for p in files())


def where(key, span=40):
    i = flat().find(norm(key))
    return u"" if i < 0 else flat()[max(0, i - span):i + span]


if __name__ == "__main__":
    import sys
    sys.stdout.reconfigure(encoding="utf-8")
    print(u"根有律語料：%d 檔・%d 字（折標點後 %d）" % (
        len(files()),
        sum(len(io.open(p, encoding="utf-8").read()) for p in files()),
        len(flat())))
    for k in (u"波羅市迦", u"僧伽伐尸沙", u"泥薩祇波逸底迦", u"苾芻尼"):
        print(u"%-10s %s" % (k, u"有" if has(k) else u"無"))
