# -*- coding: utf-8 -*-
"""第 137 輪記帳：長帳補一節・索引更新（本輪無書刀，故今量不變——如實記）。"""
import io
import os
import sys

sys.path.insert(0, u"_work")
sys.path.insert(0, u".")
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
import hashlib
import hulan_path as HP
import _simpmap as SM
import _simpdict as SD
MAP = dict(SD.MAP)
MAP.update(SM.MAP)

raw = io.open(HP.SRC, "rb").read()
CR = raw.count(b"\r\n")
SHA = hashlib.sha256(raw).hexdigest()[:12]
print(u"產物實量｜行（CR+1）%d・%d B・sha %s" % (CR + 1, len(raw), SHA))

D = os.path.expanduser(u"~/.qoder/projects/C--Users-lionc-OneDrive-----------------/memory")
LED = os.path.join(D, u"project-hulan-book-cases.md")
IDX = os.path.join(D, u"MEMORY.md")

ADD = u"""## 第 137 輪（2026-11-02・『同甲部第N條』對應：取證・成窗・降器不成尺）

- **目標**：第十四章之結構全立於『同制／不共』之判，書中逐條標『同甲部第N條』，歷尺無一校此對應。
- **副產物（成）·canonseg 兩座窗**：新增『甲三十捨墮之篇』（46171–90543，44,372 字・切 30 段・比結戒 27 見），
  並得逐段核心句抽取。**教・取『第一』個核心句，非末個**：比端一段含因緣・戒文・細判，
  末個『若比丘…尼薩耆波逸提』常是細判之釋文（如『一日得衣二日得衣…』），取末則與尼端戒文零重合。
- **巴利轉寫亦量過**：書中含變音符號之轉寫 327 枚，其中自稱語言者 31 枚——
  稱『巴利』者 26 枚俱見於 SuttaCentral 語料（原形或詞幹）・稱『梵』者 5 枚（Saṅghāvaśeṣa・
  Naiḥsargika-prāyaścittika 等）本地無梵語料，故**只列不判**（此是界）。本輪未立巴利之尺（無病可逮，虛器也）。
- **不成尺之判（本輪之要）**：以『N竟』分段作比端條界，會把上一條之細判切進下一條——
  量據：尼1 畜長衣（『衣已竟迦絺那衣已捨畜長衣經十日…』）之最合段落在比端**第2**（0.35）、
  尼6 乞衣（『從非親里居士居士婦乞衣』）之最合段落在**第7**（0.18–0.45），皆偏一格。
  於是書中真確之對應反報『可疑』＝**假紅**。假紅比無尺更壞（它訓練執尺者忽略紅），
  故 pairchk **降為探器**：不入 hlbattery（29 尺之數不變）、一律退 0、把可疑如實印出並註明成因。
- **債（升級之路，寫明於 pairchk 頭注）**：正確條界須取於『三十捨墮法之N』之 heading，
  或以戒文公式『自今已去與比丘結戒…欲說戒者當如是說』為界，先立『尼・比三十捨墮對位表』，再議尺。
  與他冊『同案合一之前提未齊』（碼在不等於文在）同一型。
- **量**：正本未動（本輪無書刀）——6,615 行・834,192 B・sha `d7e4698b3879`；29 尺唯 hlgrid 紅（積輪 3）；
  commit `fb73fbb`。取證六支探針用畢逐名刪除。
"""
CUTS = [
    (IDX, u"**第 136 輪止：6,615 行・834,192 B・sha `d7e4698b3879`",
     u"**第 137 輪止：6,615 行・834,192 B・sha `d7e4698b3879`（137 無書刀）"),
    (IDX, u"occchk 見數宣稱（甲／甲二／丙三式入閘・範圍取句不取行・點名篇聚須與窗表同名；無引號之名數 11 枚俱敘事之數，明文不閘；底為共器 `canonseg` 篇聚之窗）、",
     u"occchk 見數宣稱（甲／甲二／丙三式入閘・範圍取句不取行・點名篇聚須與窗表同名；無引號之名數 11 枚俱敘事之數，明文不閘；底為共器 `canonseg` 篇聚之窗〔尼・甲三十捨墮兩座〕）、pairchk 降為探器（『同甲部第N條』之條界未準，假紅比無尺更壞，不入跑批）、"),
    (IDX, u"、136 了此債並立『範圍取句不取行』與『宣稱之篇名須與器同名』",
     u"、136 了此債並立『範圍取句不取行』與『宣稱之篇名須與器同名』、137 立『假紅比無尺更壞——器不準即降為探器，不入跑批』與『核心句取第一段，非末段（末常為細判釋文）』"),
    (IDX, u"＋`45684a9`（帳目之提交自此不追列）", u"＋`45684a9`＋`fb73fbb`（帳目之提交自此不追列）"),
    (IDX, u"歷戒明細俱在檔內（110 節）。", u"歷戒明細俱在檔內（111 節）。"),
]
t1 = io.open(LED, encoding="utf-8").read()
t2 = io.open(IDX, encoding="utf-8").read()
assert u"第 137 輪（2026-11-02" not in t1, u"帳已記過"
BEF = ADD + u"".join(b for _f, _a, b in CUTS)
picked = sorted({c for c in BEF if c in MAP})
ADD = u"".join(MAP[c] if c in MAP else c for c in ADD)
CUTS = [(f, a, u"".join(MAP[c] if c in MAP else c for c in b)) for f, a, b in CUTS]
print(u"歸簡換形｜%s" % (u"、".join(u"%s→%s" % (c, MAP[c]) for c in picked) or u"無需"))
rest = sorted({c for c in (ADD + u"".join(b for _f, _a, b in CUTS)) if c in MAP})
bad = []
print(u"字形｜簡形 %d 枚：%s" % (len(rest), u"".join(rest) or u"無"))
if rest:
    bad.append((u"簡形", u"".join(rest)))
for f, a, b in CUTS:
    t = t1 if f == LED else t2
    if t.count(a) != 1:
        bad.append((os.path.basename(f), t.count(a), a[:16]))
    print(u"錨｜%-30s｜命中 %d" % (os.path.basename(f), t.count(a)))
if bad:
    print(u"停刀｜%s" % bad)
    sys.exit(1)
print(u"校目｜俱中%s" % (u"（乾跑）" if u"--go" not in sys.argv else u""))
if u"--go" in sys.argv:
    io.open(LED, "w", encoding="utf-8", newline="\n").write(t1.rstrip("\n") + "\n\n" + ADD)
    for _f, a, b in CUTS:
        t2 = t2.replace(a, b, 1)
    io.open(IDX, "w", encoding="utf-8", newline="\n").write(t2)
    r2 = io.open(IDX, encoding="utf-8").read()
    r1 = io.open(LED, encoding="utf-8").read()
    print(u"覆讀｜帳 %d 行・索引見第 137：%s" % (r1.count("\n"), u"是" if u"第 137 輪止" in r2 else u"否"))
