# -*- coding: utf-8 -*-
"""第 145 輪記帳：scicbk 增丁目・平自誇與無邊優先宣稱十一處・器清 escape（長帳補一節・索引更新）。"""
import hashlib
import io
import os
import sys

sys.path.insert(0, u"_work")
sys.path.insert(0, u".")
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
import hulan_path as HP
import _simpmap as SM
import _simpdict as SD

MAP = dict(SD.MAP)
MAP.update(SM.MAP)
raw = io.open(HP.SRC, "rb").read()
SHA = hashlib.sha256(raw).hexdigest()[:12]
NL = u"{:,}".format(raw.count(b"\r\n") + 1)
NB = u"{:,}".format(len(raw))
print(u"產物實量｜正本 %s 行・%s B・sha %s" % (NL, NB, SHA))

D = os.path.expanduser(u"~/.qoder/projects/C--Users-lionc-OneDrive-----------------/memory")
LED = os.path.join(D, u"project-hulan-book-cases.md")
IDX = os.path.join(D, u"MEMORY.md")

ADD = u"""## 第 145 輪（2026-11-03・scicbk 增丁目：優先宣稱須有範圍；平自誇十一處；器清 escape）

- **令**：『繼續』（第 144 輪帳內二債：escape 警告・L54 一類敘事誇饰）。
- **器**：以 `compile()` 收 SyntaxWarning 之法掃本書在用之器 **39 檔**（名冊取自 `hlbattery`，含產生器與
  `_print/` 兩件；歷史刀檔 `fix*.py` 不動——改即毀帳），得警告僅 2 處（`gen_appendix` L282・`refchk` L73
  之裸反斜線 s）；補成雙寫反斜線（語義全同，不用 r 前綴以就本冊 u"…" 之式樣），復掃 **0 警**，
  兩尺重跑行爲全同（refchk 疑點 0・apxchk 漂移合）。**此債閉。**
- **刀・甲類（關於本書自身之優先／完備宣稱，五處）**：L54『不僅**首次**將…『完整還原』』→「把…逐一還原」
  （同句之「行為經濟學的最新映射」並收為「可相參照之說法」）；L980『為您**完整還原**這座』→「為您層層剖開」；
  L1006 城郭之喻下補界：「同心圓之五重乃本書之排設，非祖師之舊科——三層之別說詳第十八章」
  （L1000『這三個名字是本書撮舉之喻』與 L5599『本書把五重戒相排作同心圓，則是今說，非古德之文』俱在，此乃同約之補帳）；
  L4113『**人類歷史上最早、最勇敢的**女性…共同體』→「佛教史上最早的」；L4922『人類法制史上最精密的一套』→「本書所見律中最縝密的一套」。
- **刀・乙類（無邊之人類史優先宣稱，六處七見——名兩處者俱改）**：
  「人類最早的女性法治自治體」（目錄項與第三部小節題同名）→「**文獻所見**最早」；
  「全人類最早的官方道歉特使機制」「全人類最早的公共衛生與客宿 SOP」→「**律中所見**最早」；
  「人類歷史上最早的專業准入盡職調查」→「**古代法文獻中罕其匹**的」；
  「這是人類歷史上第一次，女性可以合法地…」→「這在**佛教的制度內**是第一次：…」；
  「人類最早、最嚴密的一套年度營運閉環」→「**律中少見其匹、縝密成套**的」。
- **尺**：不另立新尺——此類與甲類同屬「本書之斷語須有界」，**併入 scicbk 為丁口**（共器不兩抄）。
  丁式：`(人類|全人類|世界|史上).{0,14}(最早|第一次|首次|首創)` 須含範圍之限
  （文獻・律中・佛教・已知・書中・古代・早期・罕・所見・之一・稀見），否則紅並點名。
  今：甲 2 句俱帶自限・丁 2 句俱已限範圍；負測四桩（兩逮兩放）俱合。
  **口徑寫入頭注**：命中判於同句、自限判於全行——两口徑相反，不記則後人疑其寬。
- **分界之據（本輪之教）**：類之劃分以『**可否查核**』為界，不以修辭強弱為界——
  「創始人」「第一次排練」「率先崩塌」不涉人類史優先，掃而不予；「空前絕後的文明衝擊」「最後的諾亞方舟」
  「人類最頂級的工程師」屬成語与赞叹（其義在框架內成立），留之不動；
  而「最早／首次／完整還原／史上最精密」是**可比對之命題**，必收。**尺之偽陽之源即把修辭當宣稱。**
- **尺況**：`hlbattery` 31 尺・30 綠・`hlgrid` 紅於『陳印鑑』（**積輪 5**：141–145 未出冊）。
- **量**：正本 **%s 行・%s B・sha `%s`**。
- **債**：①「史上最」尚有 14 見屬赞叹／比較級修辭（多不在丁式管内）——若欲盡歸實屬文風之改，宜奉明示再動；
  ②八敬法單章（結構區，須明令）；③尼末三篇與南山三大部（不可核，不抄）；④兩式列印俟「重建」之令。
""" % (NL, NB, SHA)

CUTS = [
    (IDX, u"**第 144 輪止：6,661 行・842,624 B・sha `68c68b26af56`",
     u"**第 145 輪止：%s 行・%s B・sha `%s`" % (NL, NB, SHA)),
    (IDX, u"・31 尺群（30 綠）・積輪 4（141–144 未出冊，hlgrid 陳印鑑）",
     u"・31 尺群（30 綠）・積輪 5（141–145 未出冊，hlgrid 陳印鑑）"),
    (IDX, u"＋第三批七刀（凡例『科學之語』・題記與自撰登記・平四處科學斷語）入冊・",
     u"＋第三批七刀（凡例『科學之語』・題記與自撰登記・平四處科學斷語）＋第四批十一處（自誇與無邊優先宣稱收限・scicbk 增丁目）入冊・"),
    (IDX, u"scicbk 第 31 尺（凡例『科學之語』之約的守者：嚴格學科名×為證動詞同句共見者，須帶自限之稱或入帳；自限判於全行、命中判於同句，負測兩樁）",
     u"scicbk 第 31 尺（凡例『科學之語』之約的守者：甲＝嚴格學科名×為證動詞同句共見者須帶自限之稱或入帳；"
     u"丁＝人類／史上×最早／第一次之優先宣稱須含範圍之限（文獻所見・律中・佛教・罕其匹・之一）；"
     u"自限判於全行、命中判於同句，負測四桩兩逮兩放）"),
    (IDX, u"・144 立『**立約而無尺，約即空文**",
     u"・145 立『**類之劃分以可否查核為界，不以修辭強弱為界**（赞叹與成語留，可比對之優先／完備宣稱收）"
     u"——尺之偽陽源於把修辭當宣稱』與『新宣稱之約先問能否併入既有尺（共器不兩抄：scicbk 由甲目生丁目）』"
     u"・144 立『**立約而無尺，約即空文**"),
    (IDX, u"歷戒明細俱在檔內（118 節）。", u"歷戒明細俱在檔內（119 節）。"),
]

t1 = io.open(LED, encoding="utf-8").read()
t2 = io.open(IDX, encoding="utf-8").read()
assert u"第 145 輪（2026-11-03" not in t1, u"帳已記過"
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
    print(u"錨｜%-22s｜命中 %d｜%s" % (os.path.basename(f), t.count(a), a[:20]))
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
    i0 = r2.find(u"第 145 輪止")
    print(u"覆讀｜%s" % r2[i0:i0 + 92])
