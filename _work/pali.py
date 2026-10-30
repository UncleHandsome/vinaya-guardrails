# -*- coding: utf-8 -*-
"""《巴利律》語料源（上座部 Theravāda，Vinayapiṭaka；SuttaCentral root/pli/ms/vinaya）——第 117 輪建。

用途：供五部律比較之取證（暫不入書；書今凡例仍稱「唯《五分律》」）。
口徑：由 `_work/mk_pali.py` 自逐段 JSON 併出：六檔依律藏次第（戒本二・分別二・犍度・附隨），
      段間換行，不加任何標記行。比對時折標點與空白（含巴利語之 ’ ‘ “ ” 與連字號）；
      變音符號（ā ī ū ṅ ñ ṭ ḍ ṇ ḷ ṃ ḥ ś ṣ）不折——語料如何，引文即如何。
"""
import io
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = os.path.join(ROOT, u"巴利律")
PUNC = re.compile(u"[\\s\\.\\,\\;\\:\\!\\(\\)\\[\\]\\{\\}\u2018\u2019\u201c\u201d'\"\\-—–…]")
_FLAT = None


def files():
    return [os.path.join(D, f) for f in sorted(os.listdir(D)) if f.endswith(u".txt")]


def flat():
    global _FLAT
    if _FLAT is None:
        _FLAT = PUNC.sub(u"", u"".join(
            io.open(p, encoding="utf-8", newline=u"").read() for p in files()))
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
    print(u"巴利律語料：%d 檔・%d 字（折標點後 %d）" % (
        len(files()),
        sum(len(io.open(p, encoding="utf-8").read()) for p in files()),
        len(flat())))
    for k in (u"Pārājika", u"Saṅghādisesa", u"Nissaggiya", u"Sekhiya"):
        print(u"%-16s %s" % (k, u"有" if has(k) else u"無"))
