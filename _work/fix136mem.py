# -*- coding: utf-8 -*-
"""第 136 輪記帳：長帳補一節・索引更新（形由法源取；數由產物算）。"""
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
print(u"產物實量｜CR %d・行 %d・%d B・sha %s" % (CR, CR + 1, len(raw), SHA))

D = os.path.expanduser(u"~/.qoder/projects/C--Users-lionc-OneDrive-----------------/memory")
LED = os.path.join(D, u"project-hulan-book-cases.md")
IDX = os.path.join(D, u"MEMORY.md")

ADD = u"""## 第 136 輪（2026-11-02・立窗表 canonseg 與第 29 尺 occchk・篇名歸名兩刀）

- **債之來由**：135 留『見數宣稱之尺須先窮舉三式』與『篇聚之窗不可由尺覆核』兩項。今俱了。
- **窮舉三式**（probe136）：甲＝『詞』＋（不跨句讀）＋ N 見／次／處，全書 5 枚（俱合）；
  甲二＝詞＋『在本律出現』＋ N 次，1 枚（『六群』994 合）；丙＝『詞』…只此一見，2 枚（俱合）；
  乙＝無引號之『名＋數』（如『跋難陀 250 見』）11 枚——**逐枚驗之俱為敘事之數而非語料之數**
  （『世尊默然 3』對語料得 33、『阿難 3』得 357），故明文不閘，並把此據寫進尺之管轄行。
- **器・canonseg（篇聚之窗）**：以篇題兩端定一段語料，自證窗長・N竟 枚數・篇內見數——
  『尼三十捨墮之篇』＝216685–226283（9,598 字）、N竟 30 枚、結戒 13 見、『欲說戒者當如此說』1 見。
  只立宣稱實際用到的一座窗（無宣稱之窗不建，免虛器）。
- **器・occchk（第 29 尺）**：甲・甲二・丙三式入閘，範圍取**該枚宣稱所在之句**（同一長段中前句可稱篇聚、
  後句可稱全局，以全行為窗則把對的判成錯——今量得此病而改）；點名了篇聚而窗表無此名者，報『宣稱不可複查』；
  與 negchk 分工：彼管否定宣稱，此管肯定之計數宣稱，句式互斥不兩校。管轄自印（入閘 9・紅 0・窗 1 座・乙不閘之據）。
  負測七桩：對數放・錯數逮・窗名逮・只一見逮・出現式逮，逐枚點名俱合。
- **紅先行，逮我自己 135 的措辭**：尺一上即報三枚——『尼戒本』非窗表之名（不可複查）・
  『凡13 見』以全局對得 163。故 K5a/K5b 兩刀：把『尼戒本捨墮一篇』改稱『尼三十捨墮之篇』，
  並標其界（自『三十捨墮法』起、至『一百七十八單提法』止）——**宣稱之篇名須與器同名，否則無從覆核**。
- **教一・句式之閘須容空白**：『凡13 見』之『13』與『見』之間有空白，A2 未容即整式不發（負測第 7 桩現形）；
  又粗體柵 `**詞**` 使引號式不匹，須先去柵再判——尺之管轄由它所認的字形決定（承 126・130 之教）。
- **教二・範圍取句不取行**：長段一行之內可先稱篇聚後稱全局，以行為單位即假紅。
  凡『範圍』之判，先問『這一枚宣稱自己說的是哪一句』。
- **教三・ad hoc 之 escapes 又誤**：除錯時以码位臨時構『結戒／三十捨墮』，打成『結戢／三十承墮』，
  一時以為尺錯——實為測試數據自錯。教：測試數據亦須明文或自法源取，不可凭記憶構码位（第六犯同型）。
- **量**：正本 **6,615 行（CR 6,614）・834,192 B・sha `%s`**；**29 尺**全綠，唯 hlgrid 紅於『陳印鑑』
  （134・135・136 俱未出冊➔**積輪 3**）；commit `45684a9`。
- **留債**：窗表只一座（他篇聚之宣稱出現時再補）；『凡12 見』之類**無引號詞**之篇內數，現仍不閘（乙式之界）；
  印面積輪 3，俟『重建』之令。
""" % SHA

CUTS = [
    (IDX, u"**第 135 輪止：6,615 行・834,108 B・sha `a2c81d8d2844`",
     u"**第 136 輪止：6,615 行・834,192 B・sha `%s`" % SHA),
    (IDX, u"・七檢俱中・28 尺全綠（hlgrid 紅於『陳印鑑』，積輪 2：134・135 未出冊）",
     u"・七檢俱中・29 尺全綠（hlgrid 紅於『陳印鑑』，積輪 3：134・135・136 未出冊）"),
    (IDX, u"＋`a0578f6`（帳目之提交自此不追列）", u"＋`a0578f6`＋`45684a9`（帳目之提交自此不追列）"),
    (IDX, u"simchk 喻體之歸屬（甲＝款①含喻者一律入閘，不問律文句法；乙＝掛典據之喻須六典實見或貼身自限；窗之敏感度 3・3・4 段如實記）、",
     u"simchk 喻體之歸屬（甲＝款①含喻者一律入閘，不問律文句法；乙＝掛典據之喻須六典實見或貼身自限；窗之敏感度 3・3・4 段如實記）、"
     u"occchk 見數宣稱（甲／甲二／丙三式入閘・範圍取句不取行・點名篇聚須與窗表同名；無引號之名數 11 枚俱敘事之數，明文不閘；底為共器 `canonseg` 篇聚之窗）、"),
    (IDX, u"、135 立『尺未立之由須寫明（偽陽之兩型：配錯主詞・配錯動詞）』",
     u"、135 立『尺未立之由須寫明（偽陽之兩型：配錯主詞・配錯動詞）』、136 了此債並立『範圍取句不取行』與『宣稱之篇名須與器同名』"),
    (IDX, u"歷戒明細俱在檔內（109 節）。", u"歷戒明細俱在檔內（110 節）。"),
]
t1 = io.open(LED, encoding="utf-8").read()
t2 = io.open(IDX, encoding="utf-8").read()
assert u"第 136 輪（2026-11-02" not in t1, u"帳已記過"
BEF = ADD + u"".join(b for _f, _a, b in CUTS)
picked = sorted({c for c in BEF if c in MAP})
ADD = u"".join(MAP[c] if c in MAP else c for c in ADD)
CUTS = [(f, a, u"".join(MAP[c] if c in MAP else c for c in b)) for f, a, b in CUTS]
print(u"歸簡換形｜%s" % (u"、".join(u"%s→%s" % (c, MAP[c]) for c in picked) or u"無需"))
rest = sorted({c for c in (ADD + u"".join(b for _f, _a, b in CUTS)) if c in MAP})
print(u"字形｜簡形 %d 枚：%s" % (len(rest), u"".join(rest) or u"無"))
bad = []
if rest:
    bad.append((u"簡形", u"".join(rest)))
for f, a, b in CUTS:
    t = t1 if f == LED else t2
    if t.count(a) != 1:
        bad.append((os.path.basename(f), t.count(a), a[:18]))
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
    print(u"覆讀｜帳 %d 行・索引見第 136：%s" % (r1.count("\n"), u"是" if u"第 136 輪止" in r2 else u"否"))
