# -*- coding: utf-8 -*-
"""第 135 輪記帳：長帳補一節・134 之行數口徑自正・索引更新（形由法源取，數由產物算）。"""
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
print(u"產物實量｜CR %d・行（CR+1）%d・%d B・sha %s" % (CR, CR + 1, len(raw), SHA))

D = os.path.expanduser(u"~/.qoder/projects/C--Users-lionc-OneDrive-----------------/memory")
LED = os.path.join(D, u"project-hulan-book-cases.md")
IDX = os.path.join(D, u"MEMORY.md")

ADD = u"""## 第 135 輪（2026-11-02・敘事之計數與名目四刀＋频次宣稱俱經反查）

- **取證・频次宣稱俱合**：『六群』994・跋難陀 250・迦留陀夷 172・修治講堂 4・講堂 32・作功德 12——
  逐一反查本地《四分律》語料，L773／L776 之數全中，故不動刀（查無病亦是帳）。
- **取證・篇聚之計**：尼戒本捨墮一篇（語料 216685–226283，9,598 字）之內，『自今已去與比丘尼結戒』
  **凡 13 見**：篇首一見統第一至十八條，第十九條起每條各別再起（12 見）；『欲說戒者當如此說』
  全六十卷只 1 見；『當如是說』通計 463 見。
- **病（計數與名目兩類）**：L4535 舊文稱十八條之中『十一條各別起結戒、七條徑宣戒文』——與上不合：
  十八條全在篇首總起之下，各別起結者屬第十九條以下；書中之 11／7 自分實乃本書省篇幅之便，非律中之異。
  另 L1506 稱『兩組比喻』而其次段乃對比事例＋恐畏林記事（非喻）；L1780 稱『前三階段』而同節之名作「第N環節」。
- **四刀**：K1a 起結戒之實數歸真（保留『只此一見』之舊核）；K1b 於【讀法有三】之上增『（本地語料之計）』一段，
  並如實標出『篇首總起・各別結戒』以第十九條為界，與本書『同制／特設』之分**並非同一線**
  （尼條第2 屬特設而在連誦之內，第27 屬同制而各別起結）；K2『兩組比喻』→『兩段話——一喻、一事』；
  K3『前三階段』→『前三環節』；K4 小磨『只1 見』→『只此一見』（同段兩式相雜非體例）。
- **教一・尺未立之由須寫明**：『見數宣稱』之句式零散——緊句式（詞與數相鄰）全書僅 1 條；
  寬句式偽陽兩型：**配錯主詞**（『跋難陀 250 見』之數配給『六群』）與**配錯動詞**（敘事之『看不見』當成 0 見之宣稱）。
  故本輪不立尺，只記債：須先窮舉三式（相鄰計數／只此一見／本律無文）再定閘，否則一綠即假綠。
- **教二・數由產物算入刀**：fix135 先向語料量得 13／1／463，再 assert『文中所寫者＝量得者』——
  此目一開即照出 134 之行數口徑漂移（CR 6612 誤記為『6,612 行』，以 CR+1 計當為 6,613）。今正之，並定口徑：**行數＝CR＋1（末行無 CR）**。
- **自犯**：U+30FB 第五犯（刀文 2 枚由閘下，改用『、』且明寫轉換，不默改）；『当场・此处』三枚簡形洩入腳本註解
  （以 MAP 歸正；腳本非冊，只記）；**路徑一字符之誤**——把 `C:\\Users\\lionc` 打成 `C:\\Users,lionc`，
  誤建目錄一枚並在其中寫了一支探針；發覺後逐檔查證（內只此一檔）再整株移除，真正之使用者目錄未動。
  教：Write 之後須覆讀『路徑是否原本存在』，新路徑即錯路徑。
- **量**：正本 **6,615 行（CR 6,614）・834,108 B・sha `a2c81d8d2844`**；28 尺唯 hlgrid 紅於『陳印鑑』
  （134・135 俱未出冊➔**積輪 2**）；commit `a0578f6`。
- **留債**：見數宣稱之尺（三式窮舉後立）；篇聚之窗（`canonvol` 有卷別而無『三十捨墮法』等篇聚定位，
  故『此篇之內凡 N 見』之宣稱暫由刀內自量，不可由尺覆核）。
"""

CUTS = [
    (LED, u"- **量**：正本 **6,612 行・833,474 B・sha `f794b55d09d2`**",
     u"- **量**：正本 **6,613 行（CR＋1 之口徑，134 時誤以 CR 計）・833,474 B・sha `f794b55d09d2`**"),
    (IDX, u"**第 134 輪止：6,612 行・833,474 B・sha `f794b55d09d2`",
     u"**第 135 輪止：6,615 行・834,108 B・sha `a2c81d8d2844`"),
    (IDX, u"・七檢俱中・28 尺全綠（hlgrid 紅於『陳印鑑』，俟重建）・喻體七刀入冊・",
     u"・七檢俱中・28 尺全綠（hlgrid 紅於『陳印鑑』，積輪 2：134・135 未出冊）・喻體七刀＋計數名目四刀入冊・"),
    (IDX, u"＋`59d09f3`（帳目之提交自此不追列）", u"＋`59d09f3`＋`a0578f6`（帳目之提交自此不追列）"),
    (IDX, u"・134 立『尺之管轄須以敏感度量定後寫入頭注』",
     u"、135 立『尺未立之由須寫明（偽陽之兩型：配錯主詞・配錯動詞）』與『數由產物算入刀之 assert（行數口徑 CR＋1）』・134 立『尺之管轄須以敏感度量定後寫入頭注』"),
    (IDX, u"歷戒明細俱在檔內（108 節）。", u"歷戒明細俱在檔內（109 節）。"),
]
FIXED = []
t1 = io.open(LED, encoding="utf-8").read()
t2 = io.open(IDX, encoding="utf-8").read()
assert u"第 135 輪（2026-11-02" not in t1, u"帳已記過"
NEWALL = ADD + u"".join(b for _f, _a, b in CUTS)
# 形從法源取：傳遞層歸簡之字一律以 MAP 換回正形，換了什麼逐枚點名（豁免亦是宣稱，故印出）。
BEF = sorted({c for c in NEWALL if c in MAP})
ADD = u"".join(MAP[c] if c in MAP else c for c in ADD)
CUTS = [(f, a, u"".join(MAP[c] if c in MAP else c for c in b)) for f, a, b in CUTS]
print(u"歸簡換形｜%s" % (u"、".join(u"%s→%s" % (c, MAP[c]) for c in BEF) or u"無需"))
NEWALL = ADD + u"".join(b for _f, _a, b in CUTS)
simp = sorted({c for c in NEWALL if c in MAP})
print(u"字形｜簡形 %d 枚：%s" % (len(simp), u"".join(simp) or u"無"))
for c in sorted(set(simp)):
    print(u"   U+%04X %s→%s" % (ord(c), c, MAP[c]))
for f, a, b in CUTS:
    t = t1 if f == LED else t2
    n = t.count(a)
    if n != 1:
        FIXED.append((os.path.basename(f), n, a[:18]))
    print(u"錨｜%-30s｜命中 %d" % (os.path.basename(f), n))
if FIXED or simp:
    print(u"停刀｜%s" % (FIXED or u"簡形"))
    sys.exit(1)
print(u"校目｜六錨俱唯一・字形俱中")
if u"--go" in sys.argv:
    io.open(LED, "w", encoding="utf-8", newline="\n").write(
        t1.rstrip("\n") + "\n\n" + ADD)
    for f, a, b in CUTS:
        if f != IDX:
            continue
        t2 = t2.replace(a, b, 1)
    io.open(IDX, "w", encoding="utf-8", newline="\n").write(t2)
    r1 = io.open(LED, encoding="utf-8").read()
    r2 = io.open(IDX, encoding="utf-8").read()
    print(u"覆讀｜帳 %d 行・索引見第 135：%s" % (r1.count("\n"), u"是" if u"第 135 輪止" in r2 else u"否"))
