# -*- coding: utf-8 -*-
"""第 149 輪記帳：帳補一節・索引四刀（形從法源取・數由產物算・新文先歸簡再覆讀）。"""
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
NLINE = raw.count(b"\r\n") + 1
NL, NB = format(NLINE, u","), format(len(raw), u",")
print(u"產物實量｜正本 %s 行・%s B・sha %s" % (NL, NB, SHA))

D = os.path.expanduser(u"~/.qoder/projects/C--Users-lionc-OneDrive-----------------/memory")
LED = os.path.join(D, u"project-hulan-book-cases.md")
IDX = os.path.join(D, u"MEMORY.md")

ADD = u"""## 第 149 輪（2026-11-03・丙類之收：凡例立『（祖師之說）』一款）

- **令**：『繼續』——接第 148 輪三類之丙（他典不可核），非開新案。
- **核**（四层管轄・`_work/_r149_dom.py`・`_r149_two.py`）：先以域詞掃全書（南山／道宣／元照／弘一／二部戒本／阿含／善見／明清律家／近人），
  得 114 段；再限「涉三師而同句帶引號」者 40 行，按四层判：**同句自限 5・同段自限 1・章級承接 14・無任何自限 20**。
  20 行逐條目視：**附錄之『比丘戒本／尼戒本』名目乃本書自制之結構**（非他典宣稱）、
  「大律師」「深層心理學大師」之類係常言被域詞誤捕（偽陽）；**真候選唯各章之概說**——
  第十九章三處將「四分通大乘」「以遮衛性」「明其制意」歸於三師、第二十一章之戒體說（已有指針回第十八章）。
- **刀（兩處，`_work/fix149.py`）**：
  1. **凡例新款『（祖師之說）』**（L90）：三師之義理事跡語錄所出（南山三大部・資持記・弘一全集・後世律家記載）
     俱在『校核之底』六部以外 ⇒ 本書但存其說、**不掛逐字之式樣**；書中三師之言或作撮述或作意引，俱屬撮意而非逐字；
     其義是漢地律學之詮釋，不是《四分律》之文；**可核者只一件**——引三師之說而涉戒相者必另出本律原文為據；
     第十八章章首題記即守此約之例（241 字）。
  2. **第十九章 L5828 補指針**：「……然此三者屬漢地律學之詮釋，非律文之說（說詳第十八章與凡例『祖師之說』條）」。
- **尺之職（第 135・144 輪之教・如實記其由）**：此約之**可執者在式樣**——sigchk 甲目（同句有署名而掛「」＋粗體者須連寫於語料）已守，今值 0；
  又 pentachk 卯目之『凡例稱部』管轄因新款而由 6 條升至 **7 條宣稱區**，其自限之稱俱入閘（虛稱 0）——**舊器已能吃下新約，故不立新尺**（共器不兩抄）。
  義理歸屬之「概說是否如實」非器所能判，以凡例通約＋章級宣告＋指針收之。
- **自犯一則**：新款初稿以「以『』或「」出之者」成句——**空括號對自成病形**（且與凡例『』＝非逐字之約自衝），改「或作撮述、或作意引」；
  另新款之分隔符一律用「、」不用「・」（正本 U+30FB 凡 0，此為禁形），刀器已改硬檢。
- **量**：正本 **%s 行・%s B・sha `%s`**（行數 +2：新款与其前空行）。
  31 尺群・**30 綠**，唯 `hlgrid` 紅於『陳印鑑』（**積輪 9**：141–149 未出冊，俟『重建』之令）。
- **至此修訂版一案三類俱結**：甲（可比對）148 輪廿五刀・乙（情節修辭）依前裁俟令・丙（不可核）149 輪凡例通約。
""" % (NL, NB, SHA)

CUTS = [
    (IDX, u"**第 148 輪止：6,667 行・846,316 B・sha `721c5934fcaa`",
     u"**第 149 輪止：%s 行・%s B・sha `%s`" % (NL, NB, SHA)),
    (IDX, u"積輪 8（141–148 未出冊，hlgrid 陳印鑑）", u"積輪 9（141–149 未出冊，hlgrid 陳印鑑）"),
    (IDX, u"律制・引文・人物・術語之歸真）入冊",
     u"律制・引文・人物・術語之歸真）＋丙類之收（凡例立『祖師之說』一款・十九章補指針）入冊"),
    (IDX, u"逮出一行章次之誤；先量舊檔以辨新病與舊債）』・145 立",
     u"逮出一行章次之誤；先量舊檔以辨新病與舊債）』・149 立『**不可核之域以通約收，不以逐條收**："
     u"一處凡例款＋一章級宣告＋各章指針，勝過逐段加括注（加註必遺漏，通約無遺角）**』與"
     u"『**立約前先查既有器能否吃下此約**（本輪 pentachk 卯目『凡例稱部』由 6 條升至 7 條而自限俱入閘，"
     u"故不立新尺）；偽陽之來源有二：域詞誤捕常言（『大律師』）與本書自制名目被當他典宣稱（附錄之『比丘戒本』）**』・145 立"),
    (IDX, u"俱在檔內（122 節）。", u"俱在檔內（123 節）。"),
]

t1 = io.open(LED, encoding="utf-8").read()
t2 = io.open(IDX, encoding="utf-8").read()
assert u"第 149 輪（2026-11-03" not in t1, u"帳已記過"
leak = sorted({c for c in (ADD + u"".join(b for _f, _a, b in CUTS)) if c in MAP})
ADD = u"".join(MAP[c] if c in MAP else c for c in ADD)
CUTS = [(f, a, u"".join(MAP[c] if c in MAP else c for c in b)) for f, a, b in CUTS]
print(u"歸簡換形｜%d 枚：%s" % (len(leak), u"、".join(u"%s→%s" % (c, MAP[c]) for c in leak) or u"無需"))
bad = []
rest = sorted({c for c in (ADD + u"".join(b for _f, _a, b in CUTS)) if c in MAP})
print(u"字形｜簡形 %d 枚：%s" % (len(rest), u"".join(rest) or u"無"))
if rest:
    bad.append((u"簡形", u"".join(rest)))
for f, a, b in CUTS:
    t = t1 if f == LED else t2
    c = t.count(a)
    print(u"錨｜%-26s｜命中 %d｜段長 %d→%d" % (os.path.basename(f), c, len(a), len(b)))
    if c != 1:
        bad.append((os.path.basename(f), c, a[:18]))
print(u"裸數（本輪新增須 0）｜行 %d・B %d" % (
    len(re.findall(r"(?<![\d,])\d{4,6}(?= 行)", ADD)), len(re.findall(r"(?<![\d,])\d{6}(?= B)", ADD))))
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
    print(u"覆讀｜帳 %d 行・索引見第 149：%s・積輪 9：%s・節數 123：%s" % (
        r1.count("\n"), u"是" if u"第 149 輪止" in r2 else u"否",
        u"是" if u"積輪 9" in r2 else u"否", u"是" if u"（123 節）" in r2 else u"否"))
    for c in sorted({x for x in (r1[-3600:] + r2) if x in MAP}):
        print(u"覆讀病｜簡形 %s U+%04X" % (c, ord(c)))
