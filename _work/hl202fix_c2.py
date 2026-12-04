# -*- coding: utf-8 -*-
"""第 202 輪 C2：驚嘆號降溫。

口徑：只改**引號外**之「！」（正文 255 枚）；引號內 383 枚（律文／台詞）一律保留。
替換：句末改「。」；若前後已有標點則删去「！」，避免疊標點。
用法：python -X utf8 _work/hl202fix_c2.py [--go]
"""
import io
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
import hulan_path as HP  # noqa: E402

GO = u"--go" in sys.argv
L = io.open(HP.SRC, encoding="utf-8", newline=u"").read().split(u"\r\n")
h = next(i for i, l in enumerate(L, 1) if l.startswith(u"# 附錄"))
PUN = u"。，；！？、：）】」』》”’"


def masked(s):
    m = bytearray(len(s))
    for pat in (u"「[^」]*」", u"『[^』]*』"):
        for x in re.finditer(pat, s):
            for k in range(x.start(), x.end()):
                m[k] = 1
    return m


newL = list(L)
n = 0
samples = []
for i in range(1, h):
    s = L[i - 1]
    m = masked(s)
    out = []
    for k, c in enumerate(s):
        if c == u"！" and not m[k]:
            prev = out[-1] if out else u""
            nxt = s[k + 1] if k + 1 < len(s) else u""
            rep = u"" if ((prev and prev in PUN) or (nxt and nxt in PUN)) else u"。"
            if len(samples) < 14:
                samples.append((i, s[max(0, k - 22):k + 10], rep))
            out.append(rep)
            n += 1
        else:
            out.append(c)
    newL[i - 1] = u"".join(out)

print(u"C2｜可改 %d 枚引號外「！」" % n)
for i, ctx, rep in samples:
    print(u"  L%-5d …%s…→%s" % (i, ctx, u"刪" if rep == u"" else u"。"))
print(u"改後全書！＝%d（原 %d）" % (
    sum(l.count(u"！") for l in newL), sum(l.count(u"！") for l in L)))
if not GO:
    print(u"（乾跑，未寫檔）")
    sys.exit(0)

bak = HP.bakpath("202c2")
io.open(bak, "wb").write(io.open(HP.SRC, "rb").read())
out = u"\r\n".join(newL)
assert out.count(u"\r") == len(L) - 1 == out.count(u"\n"), u"形制不合"
io.open(HP.SRC, "wb").write(out.encode("utf-8"))
print(u"✓ 已改 %d 枚｜備份 %s" % (n, bak))
