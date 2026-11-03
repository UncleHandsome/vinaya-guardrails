# -*- coding: utf-8 -*-
"""第 142 輪記帳：富羅那・七百集法・附錄歸產生器之帳（長帳補一節・索引更新）。"""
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
NB = u"{:,}".format(len(raw))
NS = u"{:,}".format(NL)
print(u"產物實量｜正本 %s 行・%d B・sha %s" % (NS, len(raw), SHA))

D = os.path.expanduser(u"~/.qoder/projects/C--Users-lionc-OneDrive-----------------/memory")
LED = os.path.join(D, u"project-hulan-book-cases.md")
IDX = os.path.join(D, u"MEMORY.md")

ADD = u"""## 第 142 輪（2026-11-03・收修訂版第二批：富羅那・七百集法・附錄歸產生器）

- **令**：『繼續』（還第 141 輪帳所列之『新增素材』債）。
- **查證**：修訂版自報「補富羅那八事・七百集法毘尼」。向本地語料核——《四分律》**自有**七百集法
  （「爾時世尊般涅槃後百歲，毘舍離跋闍子比丘行十事」「在毘舍離七百阿羅漢集論法毘尼，故名七百集法毘尼」），
  而本書早已入冊（第十七章四節『按』與【化地部鏡像·空三昧】）➜ **不補**；『富羅那』今稿 0 見 ➜ **迎**。
  - ⚠**自犯為器所擒**：刀稿初版欲立「本律但記五百集法，不記七百」一句否定宣稱，
    `assert V.count(七百集法)==0` 當場逮破（實 2 見）——**想當然之『查無』經不起一行自證**；
    negchk 之帳因此免落一筆假宣稱（若先入帳再落刀，帳即成虛帳）。
- **刀**：K1 第十七章四節新增「#### 3. 窟內並非全無異議：富羅那的「唯除八事」」——七段俱款①
  （「時長老富羅那聞王舍城五百阿羅漢共集法毘尼……」「我盡忍可此事，唯除八事」「佛聽內宿、內煮、自煮、
  自取食、早起受食、從彼持食來、若雜菓、若池水所出可食者如是，皆聽不作餘食法得食」「世尊以穀貴時……
  慈愍比丘故聽此八事；時世還豐熟……佛還制不聽」「不應制已還開、開已復制」「宜制已還開、開已復制」），
  並出**鐵律之第二式**「是佛所不制不應制，是佛所制則不應却，如佛所制戒應隨順而學」——與本章前引
  「若佛先所不制，今不應制」義同字異，同出一卷而兩見；末附〔本書之解·異議者的清單〕。
  K2【化地部鏡像·七百集法】——《五分律》卷第三十作「跋耆」「十非法」並歷數四位上座，本律作『跋闍子』
  『行十事』而但記問答之人。K3 附錄考釋精確化：「律於尼犍度**多**但云如前……（尼端自結之悔過法，
  律別宣者唯『乞酥』一類）」——窮舉尼端自結『可呵法』得 2 見，俱屬乞酥。
- **器病一（舊戒再驗）**：K3 先直改書中附錄 ➜ `apxchk` 漂移檢雙紅（書≠產生器草稿・凡例缺『至通數之別』句）。
  治法：還原書中直改 → 改 `gen_appendix.py` 之 `_TONG`（單一法源）→ `gen_appendix --go` 重算草稿 →
  `append_appendix --refresh` 一鍵換版。**凡有產生器之區塊，筆須落在產生器。**
- **尺病一**：`wufenchk` 辰 逮『一切去』在鏡像引文窗內無據——旧寫以「……」略去二・三上座，
  名遂被推出可定位之引文段。改引全文（64 字連寫），四名俱落同窗。**以略文成句時，專名須仍在被引之段內。**
- **尺**：`hlbattery` 29 綠・`hlgrid` 紅於『陳印鑑』（**積輪 2**：141・142 之書刀俱未出冊）。
- **量**：正本 **%s 行・%s B・sha `%s`**（第 141 輪 6,616 → 本輪 %s；含 K1 之 14 行與附錄換版 −1 行）。
- **餘債（修訂版尚未整合者）**：①八敬法單立一章——**屬結構區，須明令**；其內容本書已達
  （第十四章案例八・L4133 已自標『「八敬」之名本律無文，本律自作「教授者八不可違法，何等八」』，
  該款①逐字已向語料核實）。②尼末三篇歷條——本地無《四分尼戒本》T22n1431，不可抄他人之逐字，
  已改由附錄如實說明（K3 收其半）。③業疏五義・戒體三宗——南山三大部未收，自限照舊。
  ④心理學證據一覽・附錄二『題記與自撰文句一覽』——屬本書自撰之新表，尚未作。
""" % (NS, NB, SHA, NS)

CUTS = [
    (IDX, u"**第 141 輪止：6,616 行・836,074 B・sha `ead55fc8d9ed`",
     u"**第 142 輪止：%d 行・%d B・sha `%s`" % (NL, len(raw), SHA)),
    (IDX, u"・29 尺綠・積輪 1（hlgrid 陳印鑑）", u"・29 尺綠・積輪 2（141・142 未出冊，hlgrid 陳印鑑）"),
    (IDX, u"舊版《修訂版》docx 第一批改正十九刀入冊・",
     u"舊版《修訂版》docx 第一批十九刀＋第二批三刀（富羅那八事・七百集法鏡像・附錄考釋）入冊・"),
    (IDX, u"與『落刀即跑批之假紅：五尺同紅而復跑俱綠——紅須復跑一次再入診斷』",
     u"與『落刀即跑批之假紅：五尺同紅而復跑俱綠——紅須復跑一次再入診斷』・142 立"
     u"『「查無」之宣稱須以一行 count() 自證（本輪兩筆假否定由此攔下）』與"
     u"『有產生器之區塊直改產物即被漂移檢紅——筆須落在產生器』與"
     u"『以「……」成句時專名須仍在被引之段內，否則鏡像之辰目推窗無據』"),
    (IDX, u"歷戒明細俱在檔內（115 節）。", u"歷戒明細俱在檔內（116 節）。"),
]

t1 = io.open(LED, encoding="utf-8").read()
t2 = io.open(IDX, encoding="utf-8").read()
assert u"第 142 輪（2026-11-03" not in t1, u"帳已記過"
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
    print(u"錨｜%-22s｜命中 %d｜%s" % (os.path.basename(f), t.count(a), a[:24]))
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
    i0 = r2.find(u"第 142 輪止")
    print(u"覆讀｜%s" % r2[i0:i0 + 120])
