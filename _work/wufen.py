# -*- coding: utf-8 -*-
"""《五分律》語料源（彌沙塞部，T22n1421，三十卷）——第 96 輪建。

用途：本書以《四分律》為骨架，凡引《五分律》者另立【化地部鏡像】一欄，
      其逐字之核以此檔為法源（不與四分律語料混用，免兩典互冒）。

口徑：原檔三卷段（五分律/01-10・11-20・21-30原文.txt，UTF-8，帶標點）；
      比對時折標點與空白（與 `_tk.norm` 同法），故引文只可異標點，不可異字。
      異體（凈／淨、謦欬／謦咳）不折——原檔如何，引文即如何。
"""
import io
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILES = (u"01-10原文.txt", u"11-20原文.txt", u"21-30原文.txt")
PUNC = re.compile(u"[，、：；。（）「」『』…—·\\s\\*！？　]")
_FLAT = None


def flat():
    """全典折標點之連寫，供子串比對。"""
    global _FLAT
    if _FLAT is None:
        buf = []
        for f in FILES:
            p = os.path.join(ROOT, u"五分律", f)
            buf.append(io.open(p, encoding="utf-8", newline="").read())
        _FLAT = PUNC.sub(u"", u"".join(buf))
    return _FLAT


def norm(s):
    return PUNC.sub(u"", s)


def has(s):
    """引文（可含「……」分段）是否俱見於本典。"""
    parts = [p for p in re.split(u"…+", s) if norm(p)]
    return bool(parts) and all(norm(p) in flat() for p in parts)


def where(key, span=40):
    """回傳首見之上下文（供取證列印）。"""
    i = flat().find(norm(key))
    return u"" if i < 0 else flat()[max(0, i - span):i + span]


if __name__ == "__main__":
    print(u"五分律語料：%d 字（折標點後 %d）" % (
        sum(len(io.open(os.path.join(ROOT, u"五分律", f), encoding="utf-8").read()) for f in FILES),
        len(flat())))
    for k in (u"隨方", u"盡心盡壽供養父母", u"四十九日名為似人", u"九種得施", u"空三昧是大人法"):
        print(u"%-12s %s" % (k, u"有" if has(k) else u"無"))
