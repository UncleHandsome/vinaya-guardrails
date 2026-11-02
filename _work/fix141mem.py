# -*- coding: utf-8 -*-
"""第 141 輪記帳：舊版《修訂版》docx 第一批改正之帳（長帳補一節・索引更新）。

口徑如前：形從法源取（MAP 換形並印出）・數由產物算（行＝CR＋1、bytes、sha 俱實量）。
"""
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
NL = raw.count(b"\r\n") + 1
print(u"產物實量｜正本 %d 行・%d B・sha %s" % (NL, len(raw), SHA))

D = os.path.expanduser(u"~/.qoder/projects/C--Users-lionc-OneDrive-----------------/memory")
LED = os.path.join(D, u"project-hulan-book-cases.md")
IDX = os.path.join(D, u"MEMORY.md")

ADD = u"""## 第 141 輪（2026-11-03・收舊版《修訂版》docx・第一批改正十九刀）

- **令**：『將舊版本的修訂版的內容整合進去』（附 `佛陀的護欄_修訂版.docx`／`佛陀的護欄_追蹤修訂版.docx`）。
- **底**：兩份俱出**舊骨架**——修訂版封面自稱『六部·十九章』，章題與今冊全異（H1/H2 同名者僅 5 枚）。
  其附錄四自報：在我方『初版』之上 保留 772 段・改寫 1,719・刪 786・新增 440；追蹤本 w:ins 11,482・
  w:del 6,952，作者「Claude 修訂」，日期 2026-10-30（zip 內時 10-31 17:24，正在 `8a5cd7a` 之後）。
- **法（整合法）**：抽器 `_work/_docxrev.py`（rej＝拒所有修訂・acc＝接受所有・mark＝行內保序標記）。
  不整片搬文，改取修訂版自註「初版……今改」所引之**初版文**回查今稿：含『初版』284 段・提出所引 249 枚・
  仍見於今稿 202・今稿已無 47。**仍見者只是候選池**（多數屬作者文風之飾或本書術語，非虛報之逐字），
  再逐案向本地六典與本書附錄量測，唯實病入刀——此即『外路唯線索』在**整批交付**上的形。
- **刀 19（K1〜K14）**：K1 四波羅夷初犯者各異（須提那・檀尼迦・婆裘園中比丘・婆裘河邊安居諸比丘；
  『多種有漏處，最初犯戒』語料 296 見，非『出現四次、同對一人』）｜K2 僧殘之治（覆藏者方行別住，
  不覆藏者律但聽六夜摩那埵；二十人僧唯出罪，前行不在此數）｜K3 捉錢寶**不捨入僧**（「此是我所不應，
  汝當知之」）｜K4 犯諍以三滅滅（現前毘尼・自言治・草覆地）＋懺白明言「除重罪」——今稿『犯諍不用
  如草覆地』乃截半讀反｜K5 眾學法說法條之範圍（第6・52〜59；第60 條以下屬塔廟，非『第52〜100 近五十條』）｜
  K6 羊毛臥具之數（本書附錄自證 11〜17 凡七條，非『整整十條氈品』）｜K7 嚼飯作聲之判（同一罪之兩面，
  非『三重罪等』並科）｜K8 五百比丘尼「大愛道為首」＋律作「五大河」（今引『四河入海…同一釋姓』非律句）
  ＋去血液種姓之本質化語｜K9 驢自稱是牛喻歸『本書設喻』（六典俱無此喻，律但呵「汝自身未斷乳」）｜
  K10『無戒之定…狂慧…乾慧』去逐字式樣（三形六典 0 見）｜K11 制意題記補署名自限（弘一著作不在本地語料）｜
  K12 四十九年→四十餘年六處（留一處自註，說明『四十九年』乃漢地相承之說）｜K13『初法應捨／三法應捨』
  補名之所出｜K14 兩部六篇改稱**條數**全同（文句次第不必同）。
- **駁二**：①修訂版稱戒體三宗已核 T40n1805／X41n0728——我方無南山三大部語料，**不迎其『已核』**，
  原自限「本地未及覆核」照舊（採他人已核之文入己冊即虛報）；②『律中無隨方之文』——《四分律》0 見屬實，
  且本書別有【化地部鏡像·隨方毘尼】引《五分律》卷廿二，**已達**故不增。
- **偽病灶一**：其稱『初法應捨／三法應捨』非戒本之名——二形《四分律》實有（12／8 見，俱在尼端結文），
  病在今稿借以類分比丘十三僧殘，故註明所出而不削去。
- **未決二**：尼僧殘『若有覆藏須先補足覆藏日數』（本地無尼戒本 T22n1431；律中『四十人』0 見，不可核）；
  案例十五『收徒二十組門檻（每組五法）』（律但見「五五為句」，組數未定）。
- **尺**：29 綠・`hlgrid` 紅於『陳印鑑』（積輪 1，俟重建）。**新病型：落刀後立即跑批，頭一輪 srccchk／
  hlchk／refchk／claimchk／apxchk 五尺同報 rc=1，手跑與復跑俱 0**——檔未穩之假紅，紅須復跑一次再入診斷。
- **量**：正本 **%d 行・%d B・sha `%s`**（行 +1：K11 補題記署名一行）。
- **債（下一批起）**：修訂版之『新增素材』未整合——八敬法單章・尼末三篇（提舍尼 8／眾學 100／滅諍 7，
  今冊附錄乙部只收四組 233 條）・附錄一全戒本 250＋348 之別宣定文・業疏五義與戒體三宗・富羅那八事與
  七百集法・心理學證據一覽・附錄二『題記與自撰文句一覽』。其『情節改依律文』一類（刪律所未記之場面）
  屬作者文風，依『結構區須明令』不整片動刀，只逐處如實標記。
""" % (NL, len(raw), SHA)

CUTS = [
    (IDX, u"**第 140 輪止：6,615 行・834,338 B・sha `03b3a185f50b`・兩式 241 頁（21 章・125 案；140 重建，印面即 139 版）・七檢俱中・30 尺全綠（**積輪 0**）",
     u"**第 141 輪止：%d 行・%d B・sha `%s`・兩式 241 頁（21 章・125 案；印面仍 140 版）・29 尺綠・積輪 1（hlgrid 陳印鑑）" % (NL, len(raw), SHA)),
    (IDX, u"喻體七刀＋計數名目四刀＋自註義同字異兩刀入冊・",
     u"喻體七刀＋計數名目四刀＋自註義同字異兩刀＋舊版《修訂版》docx 第一批改正十九刀入冊・"),
    (IDX, u"與『多目 patch 一次寫成一檔，中斷即整檔重來』",
     u"與『多目 patch 一次寫成一檔，中斷即整檔重來』・141 立『整批外路之合法：以其自註「初版…今改」"
     u"為索引→回查今稿（仍見者只作候選池，非病灶判據）→逐案向語料與產物量測→唯實病入刀；他人已核之文不採為己據』"
     u"與『落刀即跑批之假紅：五尺同紅而復跑俱綠——紅須復跑一次再入診斷』"),
    (IDX, u"歷戒明細俱在檔內（114 節）。", u"歷戒明細俱在檔內（115 節）。"),
]

t1 = io.open(LED, encoding="utf-8").read()
t2 = io.open(IDX, encoding="utf-8").read()
assert u"第 141 輪（2026-11-03" not in t1, u"帳已記過"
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
    print(u"錨｜%-24s｜命中 %d｜%s" % (os.path.basename(f), t.count(a), a[:26]))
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
    print(u"覆讀｜帳 %d 行・索引見第 141：%s・見十九刀：%s・見 115 節：%s" % (
        r1.count("\n"), u"是" if u"第 141 輪止" in r2 else u"否",
        u"是" if u"第一批改正十九刀" in r2 else u"否", u"是" if u"（115 節）" in r2 else u"否"))
