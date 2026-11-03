# -*- coding: utf-8 -*-
"""第 146 輪記帳：修訂版對照表其餘三項（與學・久住諸佛・兩部吻合）之查證與刀（長帳補一節・索引更新）。"""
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

ADD = u"""## 第 146 輪（2026-11-03・修訂版對照表其餘三項：與學・久住諸佛・兩部吻合）

- **令**：『繼續』。取修訂版〈新舊章節對照表〉尚未結案者逐條量：
  乙一『補犯而不覆者之與學（難提比丘）』——今稿『與學』**0 見**，而律中別記其事（『僧今與難提比丘波羅夷戒白四羯磨』
  ＋『與波羅夷戒已，當事事隨順行之』＋隨順之法歷數「不得授人具足戒・不得與人依止・不得畜沙彌」…）➜ **迎**；
  乙二『依律改正久住・不久住之佛名』——**今稿有實誤**：L1240 把『拘留孫佛』列入不久住之一對，律文實以
  毘婆尸・式・拘留孫・迦葉為久住，隨葉・拘那含牟尼為不久住；其引語「不為弟子廣說經法、不為弟子廣制戒律」亦非律句
  （律作『不廣為諸弟子說法……不結戒亦不說戒，故諸弟子疲厭，是以法不久住』）➜ **迎・全句歸真**；
  乙四『改正「幾乎全份吻合」之說』——篇聚與條次之核我方已做（合二百二十七），**因緣之文則未逐篇校**（兩部語言不同），
  而書中把因緣一起寫進了「幾乎全份吻合」➜ **收其範圍並如實標未校**；
  乙三『二不定・別住・出罪』➜ 已達（141 K2 已平・L166/L4212 之程序說如律）；
  乙五『新增明末寶華山一節』➜ **不抄**（南山系統與明清律家不在本地六典；且書中已自記「幾乎斷絕數百年」，
  未以沉默掩其gap）；乙六『業疏五義・戒體三宗』➜ 已有且自限如舊（『本地未及覆核』不撤）。
- **刀四**：K1 久住諸佛歸真（款①三段俱向 `_tk.norm` 自證）；K2 第五章§一補「與學」一段——律之嚴在派定其往後如何被對待，
  律之寬在不並抹其人；並記『與學／學悔乃後世律家之名，此二形本律無文』（計 0 見自證）；
  K3 兩部吻合收範圍；**K4 自犯自修**：新撰三段律文被我置於『』，而『』依凡例屬他部／非逐字——引文之**括號形亦是宣稱**，
  本律之文須歸「」，羯磨一句改款①。
- **尺**：`hlbattery` 31 尺・30 綠・`hlgrid` 紅於『陳印鑑』（**積輪 6**：141–146 未出冊）。
  K4 之改未觸款①之核（同為逐字，只換括號），故 hlchk・simchk・punctchk 俱不動。
- **教**：146 立『**校過什麼，才宣稱什麼**：因緣之同異未校，即不可隨條次之核而一概稱「吻合」』與
  『**引文之括號形亦是宣稱**（「」＋粗體＝本律逐字・『』＝他部/非逐字）——新撰之文須同受凡例約束』；
  又證『外路給方向、本地給判』：拘留孫之誤由修訂版一語點出，而其正誤只在一行 count() 之間。
- **量**：正本 **%s 行・%s B・sha `%s`**（K2 新增二段＋段間一行）。
- **債（修訂版一案至此收官）**：其『情節依律文』一類（刪律所未記之場面・人物・對白）屬作者文風，
  依『兩冊不合併之裁』與『結構區須明令』不整片動刀——若要全數照改，須您明示『照修訂版削情節』之程度。
  另：八敬法單章（結構）・明末寶華山與南山三大部（不可核）・「史上最」類赞叹（文風）俱俟明令；重建俟令。
""" % (NL, NB, SHA)

CUTS = [
    (IDX, u"**第 145 輪止：6,661 行・842,732 B・sha `d5d85e7b5a88`",
     u"**第 146 輪止：%s 行・%s B・sha `%s`" % (NL, NB, SHA)),
    (IDX, u"・31 尺群（30 綠）・積輪 5（141–145 未出冊，hlgrid 陳印鑑）",
     u"・31 尺群（30 綠）・積輪 6（141–146 未出冊，hlgrid 陳印鑑）"),
    (IDX, u"＋第四批十一處（自誇與無邊優先宣稱收限・scicbk 增丁目）入冊・",
     u"＋第四批十一處（自誇與無邊優先宣稱收限・scicbk 增丁目）＋第五批四刀（與學入第五章・久住諸佛歸真・兩部吻合收範圍・引文括號形歸一）入冊・"),
    (IDX, u"・145 立『**類之劃分以可否查核為界",
     u"・146 立『**校過什麼才宣稱什麼**（因緣未逐篇校，即不可隨條次之核而概稱吻合）』與"
     u"『**引文之括號形亦是宣稱**：「」＋粗體屬本律逐字、『』屬他部或非逐字，新撰之文同受此約』"
     u"・145 立『**類之劃分以可否查核為界"),
    (IDX, u"歷戒明細俱在檔內（119 節）。", u"歷戒明細俱在檔內（120 節）。"),
]

t1 = io.open(LED, encoding="utf-8").read()
t2 = io.open(IDX, encoding="utf-8").read()
assert u"第 146 輪（2026-11-03" not in t1, u"帳已記過"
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
    i0 = r2.find(u"第 146 輪止")
    print(u"覆讀｜%s" % r2[i0:i0 + 92])
