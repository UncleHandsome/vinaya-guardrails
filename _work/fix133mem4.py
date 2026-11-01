# -*- coding: utf-8 -*-
"""第 133 輪收尾記帳二：commit 3fc96b0 入帳入目（尾 bullet 與索引之 commits 串）。
形不從記憶取：錨與新文俱以明文直書，落刀前以 MAP 全形掃擋簡形洩漏。
"""
import io
import os
import sys

sys.path.insert(0, u"_work")
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
import _simpmap as SM
import _simpdict as SD
MAP = dict(SD.MAP)
MAP.update(SM.MAP)

D = os.path.expanduser(u"~/.qoder/projects/C--Users-lionc-OneDrive-----------------/memory")
CUTS = [
    (os.path.join(D, u"project-hulan-book-cases.md"),
     u"27 尺復跑俱綠。雙子星側",
     u"27 尺復跑俱綠；器與記帳之 commit `3fc96b0`。雙子星側"),
    (os.path.join(D, u"MEMORY.md"),
     u"＋`79a9e37`**；negchk",
     u"＋`79a9e37`＋`3fc96b0`**；negchk"),
]
for f, a, b in CUTS:
    t = io.open(f, encoding="utf-8").read()
    assert t.count(a) == 1, u"%s 錨不唯一：%d" % (os.path.basename(f), t.count(a))
    assert b not in t, u"%s 已補過" % os.path.basename(f)
    hits = [c for c in b if c in MAP]
    print(u"%-30s｜新文簡形 %d 枚" % (os.path.basename(f), len(hits)))
    for c in sorted(set(hits)):
        print(u"   U+%04X %s→%s" % (ord(c), c, MAP[c]))
    if u"--go" in sys.argv:
        assert not hits, u"有簡形，停刀"
        io.open(f, "w", encoding="utf-8", newline="\n").write(t.replace(a, b))
        r = io.open(f, encoding="utf-8").read()
        i = r.find(b)
        print(u"   覆讀｜...%s..." % r[max(0, i - 34):i + len(b) + 16].replace("\n", "|"))
