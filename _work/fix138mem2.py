# -*- coding: utf-8 -*-
"""第 138 輪記帳二：137 之兩項判斷已被 138 覆——加『後覆』之注，不留誤導之教。"""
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
LED = os.path.join(D, u"project-hulan-book-cases.md")
IDX = os.path.join(D, u"MEMORY.md")
CUTS = [
    (LED, u"**教・取『第一』個核心句，非末個**：比端一段含因緣",
     u"**教・取『第一』個核心句，非末個**（**此教 138 輪已覆**：取首會挑到略句『若比丘畜長衣者…』、"
     u"取末會挑到細判釋文，兩犯方向相反；正解見 138『一條諸式取最大重合』）：比端一段含因緣"),
    (LED, u"- **不成尺之判（本輪之要）**：以『N竟』分段作比端條界，會把上一條之細判切進下一條——",
     u"- **不成尺之判（本輪之要）**（**138 覆：條界本來是對的**——第 k 段即第 k 條；錯在一條只取一式，非分段）："
     u"以『N竟』分段作比端條界，會把上一條之細判切進下一條——"),
    (IDX, u"與『核心句取第一段，非末段（末常為細判釋文）』",
     u"與『核心句取第一段』（**138 覆：取首取末皆誤，正解是一條諸式取 max**）"),
]
ts = {f: io.open(f, encoding="utf-8").read() for f, _a, _b in CUTS}
bad = []
for f, a, b in CUTS:
    picked = sorted({c for c in b if c in MAP})
    nb = u"".join(MAP[c] if c in MAP else c for c in b)
    if picked:
        print(u"歸簡換形｜%s" % u"、".join(u"%s→%s" % (c, MAP[c]) for c in picked))
    if [c for c in nb if c in MAP]:
        bad.append((os.path.basename(f), u"簡形未淨"))
    if ts[f].count(a) != 1:
        bad.append((os.path.basename(f), ts[f].count(a), a[:18]))
    if "138" not in b:
        bad.append((os.path.basename(f), u"後覆未標"))
    print(u"錨｜%-30s｜命中 %d" % (os.path.basename(f), ts[f].count(a)))
if bad:
    print(u"停刀｜%s" % bad)
    sys.exit(1)
print(u"校目｜俱中%s" % (u"（乾跑）" if u"--go" not in sys.argv else u""))
if u"--go" in sys.argv:
    for f, a, b in CUTS:
        nb = u"".join(MAP[c] if c in MAP else c for c in b)
        ts[f] = ts[f].replace(a, nb, 1)
    for f, txt in ts.items():
        io.open(f, "w", encoding="utf-8", newline="\n").write(txt)
    r = io.open(LED, encoding="utf-8").read()
    r2 = io.open(IDX, encoding="utf-8").read()
    print(u"覆讀｜帳兩處後覆齐：%s・索引後覆：%s" % (
        r.count(u"138 輪已覆") + r.count(u"138 覆：") >= 2, u"138 覆：" in r2))
