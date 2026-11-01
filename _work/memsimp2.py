# -*- coding: utf-8 -*-
"""記憶檔簡形全掃：口徑 `_simpmap.MAP ∪ _simpdict.MAP`，引號內外皆報（內須目驗，非免較）。
用法：python -X utf8 _work/memsimp2.py            # 僅報
      python -X utf8 _work/memsimp2.py apply U+987B U+XXXX ...   # 只改點名之碼位
"""
import glob
import io
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLUG = re.sub(u"[^0-9A-Za-z]", u"-", ROOT)
DIRS = [os.path.expanduser(u"~/.qoder/memory"),
        os.path.expanduser(u"~/.qoder/projects/%s/memory" % SLUG)]
sys.path.insert(0, ROOT)
import _simpmap as SM
import _simpdict as SD
MAP = dict(SD.MAP)
MAP.update(SM.MAP)          # 兩張合一，口徑同 v39chk 第 263 輪


def scan():
    out = []
    for d in DIRS:
        for f in sorted(glob.glob(os.path.join(d, u"*.md"))):
            txt = io.open(f, encoding="utf-8").read()
            depth, mask = 0, []
            for ch in txt:
                mask.append(depth == 0)
                if ch in u"\u300c\u300e":
                    depth += 1
                elif ch in u"\u300d\u300f" and depth:
                    depth -= 1
            for i, c in enumerate(txt):
                if c in MAP:
                    out.append((f, i, c, MAP[c], mask[i], txt[max(0, i - 20):i], txt[i + 1:i + 16]))
    return out


hits = scan()
for f, _i, c, t, free, a, b in hits:
    print(u"%-34s｜U+%04X｜%s\u2192%s｜%s｜…%s[%s]%s…" % (
        os.path.basename(f), ord(c), c, t, u"引號外" if free else u"引號內",
        a.replace(u"\n", u"\u23ce"), b.replace(u"\n", u"\u23ce"), u""))
print(u"合計 %d 枚（引號外 %d・引號內 %d）" % (
    len(hits), len([h for h in hits if h[4]]), len([h for h in hits if not h[4]])))

if u"apply" in sys.argv:
    want = set()
    for a in sys.argv[sys.argv.index(u"apply") + 1:]:
        m = re.match(u"U\\+([0-9A-Fa-f]{4})", a)
        assert m, u"碼位形制不識：%s" % a
        want.add(chr(int(m.group(1), 16)))
    assert want, u"apply 須點名碼位，禁全圖自動改（後・台・干・里・面之屬一簡多繁，入列即誤傷）"
    n = 0
    for d in DIRS:
        for f in sorted(glob.glob(os.path.join(d, u"*.md"))):
            txt = io.open(f, encoding="utf-8").read()
            lst = list(txt)
            for i, c in enumerate(lst):
                if c in want:
                    lst[i] = MAP[c]
                    n += 1
            if n:
                io.open(f, "w", encoding="utf-8", newline=u"\n").write(u"".join(lst))
    print(u"已改 %d 枚：%s" % (n, u"、".join(u"U+%04X\u2192%s" % (ord(k), MAP[k]) for k in sorted(want))))
    print(u"復掃｜%s" % (u"0 枚" if not scan() else u"仍有 %d 枚（見上）" % len(scan())))
