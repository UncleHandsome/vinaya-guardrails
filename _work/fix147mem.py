# -*- coding: utf-8 -*-
"""第 147 輪記帳：帳補一節・索引五刀（形從法源取・數由產物算・新文先歸簡再覆讀）。"""
import io
import os
import sys
import hashlib

sys.path.insert(0, u".")
sys.path.insert(0, u"_work")
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
import hulan_path as HP
import _simpmap as SM
import _simpdict as SD
MAP = dict(SD.MAP)
MAP.update(SM.MAP)

raw = io.open(HP.SRC, "rb").read()
SHA = hashlib.sha256(raw).hexdigest()[:12]
NLINE = raw.count(b"\r\n") + 1
print(u"產物實量｜正本 %d 行・%d B・sha %s" % (NLINE, len(raw), SHA))

D = os.path.expanduser(u"~/.qoder/projects/C--Users-lionc-OneDrive-----------------/memory")
LED = os.path.join(D, u"project-hulan-book-cases.md")
IDX = os.path.join(D, u"MEMORY.md")

ADD = u"""## 第 147 輪（2026-11-03・修訂版兩項未決收官：尼端之治歸真・收徒門檻之數）

- **令**：『繼續』——收第 141 輪掛下之兩項未決，非開新案。
- **甲・尼僧殘之治**（第十三章 L4294・L4297）：
  - 去『若有覆藏須先補足覆藏日數』。**已搜之形**：『行覆藏』51 行（同帶『尼』者 2，俱是比丘行覆藏不得教授尼）・
    『波利婆沙』9 行・『別住』12 行（尼端之別住乃僧殘第15條『教莫別住』之別住，非治覆藏）・『四十人』0 行——
    本律不記尼端補日之制，覆藏行別住之文唯在比丘端。
  - 引本律實句**「比丘尼犯僧殘罪，應在二部僧中半月行摩那埵」**（比丘尼揵度第十七；入刀前 assert 其 norm 連寫，19 字）。
  - 『四十人』不刪其數而**識所出**：本律此段但作『二部僧』、未數其人；或以二部各二十推之，其說在《四分比丘尼戒本》
    （T22n1431）——此典不在本書校核之底（凡例『校核之底』六部），其文未及逐覆；同段給可核者為錨（比端「**足滿二十人出罪**」）。
- **乙・收徒門檻**（第十一章案例十五 L3644・L3650・L3656＋目錄 L294＋第十一線地圖 L583）：
  - 律段（雜揵度之三）以『有五法不應授人大戒』起手，**實開二十一組**（『有五法不應授人大戒』21 見，各附一組反句），
    末了律文自注「**五五為句**」；今稿稱『整整二十組』少一組。五處名數同改，目錄由 `tocsync --go --tag=r147toc`
    以正文標題閉之（一目一行，不手打）。
  - 目之所驗（書中『瞻病、開疑、斷諍』之撮述有據）：瞻病 4・疑 2・斷諍 1・二部毘尼 2・不知輕 2・不滿十歲 8。
- **量**：正本 **%d 行・%d B・sha `%s`**（行數不變）。刀器 `_work/fix147.py`（六刀・行號取錨，不以記憶重打；
  乾跑三攔：鑰於本行非唯一・殘留算式之誤・『整整二十組』另立一鑰）。
- **尺**：31 尺群・**30 綠**，唯 `hlgrid` 紅於『陳印鑑』（**積輪 7**：141–147 未出冊，俟『重建』之令）。
  刀後另掃：全書無一語再稱尼端須補覆藏日、或以別住治尼覆藏。
""" % (NLINE, len(raw), SHA)

CUTS = [
    (IDX, u"**第 146 輪止：6,663 行・843,936 B・sha `0b222b3ff622`",
     u"**第 147 輪止：%d 行・%s B・sha `%s`" % (NLINE, format(len(raw), u","), SHA)),
    (IDX, u"積輪 6（141–146 未出冊，hlgrid 陳印鑑）", u"積輪 7（141–147 未出冊，hlgrid 陳印鑑）"),
    (IDX, u"與學入第五章・久住諸佛歸真・兩部吻合收範圍・引文括號形歸一）入冊",
     u"與學入第五章・久住諸佛歸真・兩部吻合收範圍・引文括號形歸一）＋第六批六刀（尼端之治歸真・四十人識所出・收徒門檻二十一組）入冊"),
    (IDX, u"新撰之文同受此約』・145 立",
     u"新撰之文同受此約』・147 立『**數要數到『組』這一層**：稱『N 組』者須以該起手句式之 count 定之（律段實開二十一組，"
     u"今稿『整整二十組』少一），impression 之數與他人之數俱不可採"
     u"』與『**『不可核』須先分「典不可核」與「文未細查」**：外路兩掛未決之案，一比端句式可數、一尼端本律有文，一輪即結；"
     u"真不可核者（尼戒本四十人）不刪其數，存其數而識所出，並給可核之比端為錨"
     u"』・145 立"),
    (IDX, u"俱在檔內（120 節）。", u"俱在檔內（121 節）。"),
]

t1 = io.open(LED, encoding="utf-8").read()
t2 = io.open(IDX, encoding="utf-8").read()
assert u"第 147 輪（2026-11-03" not in t1, u"帳已記過"
leak = sorted({c for c in (ADD + u"".join(b for _f, _a, b in CUTS)) if c in MAP})
ADD = u"".join(MAP[c] if c in MAP else c for c in ADD)
CUTS = [(f, a, u"".join(MAP[c] if c in MAP else c for c in b)) for f, a, b in CUTS]
print(u"歸簡換形｜%d 枚：%s" % (len(leak), u"、".join(u"%s→%s" % (c, MAP[c]) for c in leak) or u"無需"))

bad = []
after = u"".join(b for _f, _a, b in CUTS) + ADD
rest = sorted({c for c in after if c in MAP})
print(u"字形｜簡形 %d 枚：%s" % (len(rest), u"".join(rest) or u"無"))
if rest:
    bad.append((u"簡形", u"".join(rest)))
for f, a, b in CUTS:
    t = t1 if f == LED else t2
    c = t.count(a)
    print(u"錨｜%-28s｜命中 %d｜段長 %d→%d" % (os.path.basename(f), c, len(a), len(b)))
    if c != 1:
        bad.append((os.path.basename(f), c, a[:18]))
if bad:
    print(u"停刀｜%s" % bad)
    sys.exit(1)
print(u"校目｜俱中%s" % (u"（乾跑）" if u"--go" not in sys.argv else u""))
if u"--go" in sys.argv:
    io.open(LED, "w", encoding="utf-8", newline="\n").write(t1.rstrip("\n") + "\n\n" + ADD)
    for _f, _a, _b in CUTS:
        t2 = t2.replace(_a, _b, 1)
    io.open(IDX, "w", encoding="utf-8", newline="\n").write(t2)
    r1 = io.open(LED, encoding="utf-8").read()
    r2 = io.open(IDX, encoding="utf-8").read()
    print(u"覆讀｜帳 %d 行・索引見第 147：%s・積輪 7：%s・節數 121：%s" % (
        r1.count("\n"), u"是" if u"第 147 輪止" in r2 else u"否",
        u"是" if u"積輪 7" in r2 else u"否", u"是" if u"（121 節）" in r2 else u"否"))
    for c in sorted({x for x in (r1[-3000:] + r2) if x in MAP}):
        print(u"覆讀病｜簡形 %s U+%04X" % (c, ord(c)))
