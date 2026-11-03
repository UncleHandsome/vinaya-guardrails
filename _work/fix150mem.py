# -*- coding: utf-8 -*-
"""第 150 輪記帳：兩式重建之帳（器補一盲・索引更新；形從法源取・數由產物算）。"""
import io
import os
import re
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
NL = format(raw.count(b"\r\n") + 1, u",")
NB = format(len(raw), u",")
P1 = os.path.join(HP.ROOT, u"_print", u"佛陀的護欄_四分律戒律之行為心理學解析_影印版.pdf")
P2 = os.path.join(HP.ROOT, u"_print", u"佛陀的護欄_四分律戒律之行為心理學解析_螢幕版.pdf")
import pymupdf
n1, n2 = len(pymupdf.open(P1)), len(pymupdf.open(P2))
print(u"產物實量｜正本 %s 行・%s B・sha %s｜影印 %d 頁・螢幕 %d 頁" % (NL, NB, SHA, n1, n2))

D = os.path.expanduser(u"~/.qoder/projects/C--Users-lionc-OneDrive-----------------/memory")
LED = os.path.join(D, u"project-hulan-book-cases.md")
IDX = os.path.join(D, u"MEMORY.md")

ADD = u"""## 第 150 輪（2026-11-03・兩式重建：積輪 9 清，並除驗收器一盲）

- **令**：『重建 commit & push』。依次出影印版・螢幕版（兩式共用 `_toccache*.json`／`_hulantoc*.json`，故不並行）。
- **產物**：影印版 **%d 頁**・6655 KB（62 秒）・內嵌大綱 403 條（定位失敗 0）・目錄頁碼注入 312 條／實測 312 條
  （2 回合收斂）・圍欄 28/28 段俱合版寬（第 1 回合縮 6 段，最細 6.2pt 者 1 段為圍欄自動縮字）・
  頁眉蓋 199 頁・跳前置 24・餘白不足 0。螢幕版 **%d 頁**・6655 KB（59 秒）・同綱。
  **兩式 `verify_hulan.py` 甲乙丙丁戊己庚七檢俱中**（己：歷號 79 枚印面缺 0・字母誤植 0；庚：管轄 221 頁四判俱點名）。
- **器之盲（本輪最重）**：`verify_hulan.page_body` 只削『行首／行尾之純數字行』；p82 之頁眉先入文字流，
  頁碼遂落第二位而未被削 ⇒ 跨頁之句「彼破一鉢，求眾多鉢畜」夾入『82』而誤報【戊1】應見未見（假紅）。
  今改為**凡『純數字且等於頁序』之孤立行一律削去**，驗舊檔即自消。
  教：**頁內文字流之來序不可假設**（第 78 輪同一函已因『削首行』之假設錯一次，此次是其變體）；
  **假紅須先以舊檔復跑辨真偽，再決是否動書**——本輪若貿然改文，即為器病而削書。
- **書之病（148 輪自造）**：分塊時於 L1741 前補空行，使下一行（原為列表之續行，前置五空格）墮為
  **縮排代碼塊** ⇒ 印面漏出『*』『**』（【戊2】應無而有）。去其行首空白即癒，重建後俱清。
  教：**以空行切段，必查被切出之段首有無列表縮排**——此乃『插入之文須自帶行尾』之另一形（縮排即其『行首』）。
- **量**：正本 **%s 行・%s B・sha `%s`**（本輪只去五行首空白）；`hlbattery` **31 尺全綠**；**積輪 9 → 0**。
  印面自 140 版之 241 頁增為 **%d 頁**（+4：141–149 之書刀與凡例新款累加所致）。
- **餘**：乙類（情節增飾・誇張修辭）仍俟明令；八敬法單章（結構）・「史上最」类赞叹之收平程度同俟令。
""" % (n1, n2, NL, NB, SHA, n1)

CUTS = [
    (IDX, u"**第 149 輪止：6,669 行・847,177 B・sha `6bd2918a8588`",
     u"**第 150 輪止：%s 行・%s B・sha `%s`" % (NL, NB, SHA)),
    (IDX, u"兩式 241 頁（140 版出，七檢俱中；印面即 140 版）・31 尺群（30 綠）・積輪 9（141–149 未出冊，hlgrid 陳印鑑）",
     u"兩式 %d 頁（150 版出，七檢俱中；印面即 150 版）・31 尺群（**全綠**）・積輪 0" % n1),
    (IDX, u"（凡例立『祖師之說』一款・十九章補指針）入冊",
     u"（凡例立『祖師之說』一款・十九章補指針）＋第 150 輪兩式重建（器除頁碼之盲・書除縮排代碼塊）入冊"),
    (IDX, u"俱在檔內（123 節）。", u"俱在檔內（124 節）。"),
    (IDX, u"（附錄之比丘戒本）』・145 立",
     u"（附錄之比丘戒本）』・150 立『**假紅先以舊檔復跑辨真偽，再決是否動書**（頁碼落在文字流第二位即足以夾斷跨頁之句——"
     u"來序不可假設，此為第 78 輪同一函之第二犯）**』與『**以空行分塊必查被切出段首之縮排**"
     u"（列表續行一旦獨立成塊，四空格即墮為代碼塊，星號直漏印面）**』・145 立『**類之劃分以可否查核為界"
     u"，不以修辭強弱為界**（贊歎與成語留，可比對之優先／完備宣稱收）"
     u"——尺之偽陽源於把修辭當宣稱』與『新宣稱之約先問能否併入既有尺（共器不兩抄：scicbk 由甲目生丁目）』"
     u"・144 立『**立約而無尺，約即空文**"),
]

t1 = io.open(LED, encoding="utf-8").read()
t2 = io.open(IDX, encoding="utf-8").read()
assert u"第 150 輪（2026-11-03" not in t1, u"帳已記過"
leak = sorted({c for c in (ADD + u"".join(b for _f, _a, b in CUTS)) if c in MAP})
ADD = u"".join(MAP[c] if c in MAP else c for c in ADD)
CUTS = [(f, a, u"".join(MAP[c] if c in MAP else c for c in b)) for f, a, b in CUTS]
print(u"歸簡換形｜%d 枚：%s" % (len(leak), u"、".join(u"%s→%s" % (c, MAP[c]) for c in leak) or u"無需"))
bad = []
rest = sorted({c for c in (ADD + u"".join(b for _f, _a, b in CUTS)) if c in MAP})
print(u"字形｜簡形 %d 枚：%s" % (len(rest), u"".join(rest) or u"無"))
if rest:
    bad.append((u"簡形", u"".join(rest)))
print(u"裸數（本輪新增須 0）｜行 %d・B %d" % (
    len(re.findall(r"(?<![\d,])\d{4,6}(?= 行)", ADD)), len(re.findall(r"(?<![\d,])\d{6}(?= B)", ADD))))
for f, a, b in CUTS:
    t = t1 if f == LED else t2
    c = t.count(a)
    print(u"錨｜%-26s｜命中 %d｜段長 %d→%d" % (os.path.basename(f), c, len(a), len(b)))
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
    print(u"覆讀｜帳 %d 行・索引見第 150：%s・積輪 0：%s・全綠：%s・節數 124：%s" % (
        r1.count("\n"), u"是" if u"第 150 輪止" in r2 else u"否",
        u"是" if u"積輪 0" in r2 else u"否", u"是" if u"（**全綠**）" in r2 else u"否",
        u"是" if u"（124 節）" in r2 else u"否"))
    for c in sorted({x for x in (r1[-3600:] + r2) if x in MAP}):
        print(u"覆讀病｜簡形 %s U+%04X" % (c, ord(c)))
