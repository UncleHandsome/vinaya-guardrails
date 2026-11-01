# -*- coding: utf-8 -*-
"""第 133 輪記帳兩處自正：數之宣稱須如實（供狀一枚不可抹）；引前犯須引對案。"""
import io
import os
import sys

sys.path.insert(0, u"_work")
sys.path.insert(0, os.path.expanduser(u"~/.qoder"))
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
import _simpmap as SM
import _simpdict as SD
MAP = dict(SD.MAP)
MAP.update(SM.MAP)

D = os.path.expanduser(u"~/.qoder/projects/C--Users-lionc-OneDrive-----------------/memory")
F = os.path.join(D, u"project-hulan-book-cases.md")
CUTS = [
    (u"\u672c\u6a94 126 \u8f2a\u5f8c\u5404\u6bb5 0 \u679a",
     u"\u672c\u6a94 126 \u8f2a\u5f8c\u9664\u300e\u593a\u300f\u4f9b\u72c0\u4e00\u679a\u5916 0 \u679a"),
    (u"\u540c\u7b2c 128\uff0f\u7b2c\u5341\u56db\u5ea6 `chr(0x593A)` \u5f97\u300e\u593a\u300f\u4e4b\u6848",
     u"\u540c\u524d\u8f2a\u300e" + chr(0x7562) + u"\u300f\u8aa4\u8a18 U+7462\uff08\u5be6\u6210\u300e\u7462\u300f\uff09"
     u"\u8207\u7b2c\u5341\u56db\u5ea6 `chr(0x593A)` \u5f97\u300e\u593a\u300f\u4e4b\u6848"),
]
t = io.open(F, encoding="utf-8").read()
for a, b in CUTS:
    assert t.count(a) == 1, u"錨不唯一：%s -> %d" % (a[:20], t.count(a))
    t = t.replace(a, b)
    assert b in t and a not in t
NEW = u"".join(b for _a, b in CUTS)


def in_evidence(text, i):
    return text.rfind(u"\u300e", 0, i) > -1 and u"\u300f" in text[i:i + 14]


hits = [(i, c) for i, c in enumerate(NEW) if c in MAP and not in_evidence(NEW, i)]
print(u"新文簡形（引號外）%d 枚：%s" % (len(hits), u"".join(sorted({c for _i, c in hits})) or u"\u7121"))
ev = [(i, c) for i, c in enumerate(NEW) if c in MAP and in_evidence(NEW, i)]
print(u"新文 MAP 形共 %d 枚（引號內供狀 %d：%s）" % (
    len([1 for _i, c in enumerate(NEW) if c in MAP]), len(ev),
    u"".join(sorted({c for _i, c in ev})) or u"\u7121"))
if u"--go" in sys.argv:
    assert not hits, u"\u6709\u7c21\u5f62\uff0c\u505c\u5200"
    io.open(F, "w", encoding="utf-8", newline="\n").write(t)
    r = io.open(F, encoding="utf-8").read()
    for a, b in CUTS:
        print(u"\u8986\u8b80\uff5c%s" % (u"\u5408" if b in r and a not in r else u"\u7591"))
        i = r.find(b)
        print(u"   ...%s..." % r[max(0, i - 26):i + len(b) + 14].replace("\n", "|"))
