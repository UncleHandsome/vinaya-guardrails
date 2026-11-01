# -*- coding: utf-8 -*-
"""第 138 輪記帳：長帳補一節・索引更新（形從法源取：兩張字典合一掃，洩簡者 MAP 直換）。"""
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
SHA = hashlib.sha256(raw).hexdigest()[:12]
print(u"產物實量｜行（CR+1）%d・%d B・sha %s" % (raw.count(b"\r\n") + 1, len(raw), SHA))

D = os.path.expanduser(u"~/.qoder/projects/C--Users-lionc-OneDrive-----------------/memory")
LED = os.path.join(D, u"project-hulan-book-cases.md")
IDX = os.path.join(D, u"MEMORY.md")

ADD = u"""## 第 138 輪（2026-11-02・pairchk 升為第 30 尺：一條諸式取最大重合）

- **債之來自 137 而診斷反轉**：137 判『以「竟」分段會把細判切進他條，故條界未準』。今驗得**條界本來就對**
  （第 k 段即第 k 條：段 1 含『畜長衣』、段 3 含『非時衣』、段 30 含『知是僧物自求入己』），
  錯在**一條只取一式**：137 取末式→抓到細判釋文；138 先改取首式→抓到略句『若比丘畜長衣者尼薩耆波逸提』，
  略句與尼端長句四字組零重合——**兩輪同處兩犯，方向相反**。
- **教・『取那一式』不可先验定，須以两端能否重合反證**：故 `canonseg.formulas()` 收一段內全部戒文式
  （去重；比 30 條共 74 式），對應之判**對諸式取最大重合**。此即『一條一式』之誤的另一面：
  戒文在因緣・正文・釋文三處屢見，形異而條一。
- **閾由產物推**：可對者落在 0.50–1.00，異文過大者落在 0.00–0.20，兩群之間有空隙，閾置 **0.34**（寫入尺之頭注）。
- **四判（不判非放行）**：合 5・**弱證** 2（最佳即所稱之條而重合未及閾：『知物向僧自求入己』對『知是僧物自求入己』0.20、
  『自取金銀若錢若教人取』對『自手捉金銀若錢教人捉』0.09）・**可疑** 0（紅）・**未定位** 2
  （『四五六反默然住得衣者』對『過二三往語索過六往默然立』0.04；『以非時衣受作時衣』對『得非時衣疾疾成衣』0.00——
  書中本已自註『同一時制之兩面』，非同一句）。
- **尺**：pairchk 入 hlbattery ➔ **30 尺**。負測五桩：對號合・錯號逮（同一戒文改稱第5條須報可疑）・
  異文過大只落軟報不紅・假戒文無候選・皆逐枚點名。管轄自印（宣稱 9・比端 30 條・74 式）。
  全書『甲部第N條』宣稱只這 9 枚（俱在 L4537），故此尺暫只覆尼捨墮一篇；他篇聚有宣稱時再補窗。
- **量**：正本未動（138 無書刀）——6,615 行・834,192 B・sha `d7e4698b3879`；30 尺唯 hlgrid 紅（積輪 3）；
  commit `3f2cc04`。探針用畢逐名刪除。
- **留債**：弱證 2・未定位 2 之人工覆核（可於書中該條加注『義同字異』，属分內小刀，下一輪可了）；
  僧殘・單提兩篇聚之對應宣稱目前為 0，無需窗。
"""
CUTS = [
    (IDX, u"**第 137 輪止：6,615 行・834,192 B・sha `d7e4698b3879`（137 無書刀）",
     u"**第 138 輪止：6,615 行・834,192 B・sha `d7e4698b3879`（137・138 無書刀）"),
    (IDX, u"・七檢俱中・29 尺全綠（hlgrid 紅於『陳印鑑』，積輪 3：134・135・136 未出冊）",
     u"・七檢俱中・30 尺全綠（hlgrid 紅於『陳印鑑』，積輪 3：134・135・136 未出冊）"),
    (IDX, u"pairchk 降為探器（『同甲部第N條』之條界未準，假紅比無尺更壞，不入跑批）、",
     u"pairchk 第 30 尺（尼・比『同甲部第N條』之條號對應：一條諸式取最大重合・閾 0.34 由產物之兩群空隙推・"
     u"合 5／弱證 2／可疑 0／未定位 2，弱與未皆軟報不紅）、"),
    (IDX, u"＋`fb73fbb`（帳目之提交自此不追列）", u"＋`fb73fbb`＋`3f2cc04`（帳目之提交自此不追列）"),
    (IDX, u"、137 立『假紅比無尺更壞——器不準即降為探器，不入跑批』",
     u"、137 立『假紅比無尺更壞——器不準即降為探器，不入跑批』、138 立『取那一式不可先验定，須以兩端能否重合反證（一條諸式取 max）』與『閾由產物兩群之空隙推』"),
    (IDX, u"歷戒明細俱在檔內（111 節）。", u"歷戒明細俱在檔內（112 節）。"),
]
t1 = io.open(LED, encoding="utf-8").read()
t2 = io.open(IDX, encoding="utf-8").read()
assert u"第 138 輪（2026-11-02" not in t1, u"帳已記過"
picked = sorted({c for c in (ADD + u"".join(b for _f, _a, b in CUTS)) if c in MAP})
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
    r1 = io.open(LED, encoding="utf-8").read()
    r2 = io.open(IDX, encoding="utf-8").read()
    print(u"覆讀｜帳 %d 行・索引見第 138：%s" % (r1.count("\n"), u"是" if u"第 138 輪止" in r2 else u"否"))
