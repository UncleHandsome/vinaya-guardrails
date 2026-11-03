# -*- coding: utf-8 -*-
"""第 148 輪記帳：帳補一節・索引六刀（形從法源取・數由產物算・新文先歸簡再覆讀）。"""
import io
import os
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
NL = format(NLINE, u",")
NB = format(len(raw), u",")
print(u"產物實量｜正本 %s 行・%s B・sha %s" % (NL, NB, SHA))

D = os.path.expanduser(u"~/.qoder/projects/C--Users-lionc-OneDrive-----------------/memory")
LED = os.path.join(D, u"project-hulan-book-cases.md")
IDX = os.path.join(D, u"MEMORY.md")

ADD = u"""## 第 148 輪（2026-11-03・完結核：修訂版自註廿九則之回查與甲類廿五刀）

- **令**：『繼續』——此輪不開新案，乃**證明 141–147 之收官無漏**（收官須有帳，不可只據宣稱）。
- **核法**（`_work/_r148_audit.py`・`_r148_live.py`）：取修訂版自註「初版…今改」之 249 則為靶，
  以 12 字邊界分三层：**泛靶 1・短稱 139・準靶 109**；準靶逐一回查今檔 → **仍見 77**；
  77 再按其判據之性質分三類：**甲＝可比對之律制・引文・人物・術語（分內，徑治）；
  乙＝情節增飾・誇張修辭（依『結構區須明令』與『兩冊不合併之裁』俟令）；丙＝他典不可核（歷批已自限）**。
- **甲類廿五刀**（`_work/fix148.py`，律句 41 枚俱經回切自證）：目證定罪之次第（優婆私・自言治）・
  急施衣之畜限（乃至衣時，非自恣日交割）・嫌臥具之文歸本條・擲錢界外非此段律文・
  跋難陀索衣之對白（旧引乃尼端之文）・軍中宿但稱『有因緣』・沓婆二語各歸其席・
  拘睒彌之去（本律作神足還舍衛，帕利雷亞與象王出巴利傳統）・中道遇賊尼就地受戒（非二部僧）・
  擲籌之『不見者』不云盲人・摇身之譏詞歸律・去『性荷爾蒙』之無據比附（兩處）・
  遇賊但記賊謀『觸嬈』不記逼婚賣妓院・隔牆潑便所墮乃大臣非婆羅門・止諍之求與休道・
  度人但記『父母夫主皆來將去』不記官兵圍寺・數胎中月不給月數且律作十四日說戒日・
  呪術之開緣五条・三條單提非『極刑』・工師種之罵不記罵者出身・問義先求聽・
  第五章節題『唯一沒有事後程序』改（146 既立『與學』，題須隨）＋地圖指針一章次歸位。
- **新器 `_work/corpslice.py`（共器）**：以 `_tk.norm` 定位、按位址映射回**原檔實形**（含律文自有標點），
  `V()` 即出款①式樣——此即『逐字引文要複製不可重打』之器形化；
  `tail` 參數：True 方帶行末句調（。！？；），預設不帶（氣口由文稿自供）。
- **尺紅三事之治**：`hlannot` 印面單段逾 320 字 2 段 → 於語意轉折處**分塊**（補空行，不削文，+3 行）；
  `mapchk` L570 指針「第十六章案例六」與附錄倒排（第十五章案例六）不合 → 歸位。
  **此錯在 147 止之檔已存在**：以 `HULAN_SRC` 指舊檔跑 mapchk 俱綠，因彼時該行未入『點名』之數——
  **器之覆蓋一寬，舊債自浮**（別驚，亦勿因新紅而疑新刀）。
- **自犯三則（皆碼位之失）**：以記憶構碼位而錯换 ——『贊歎』誤作 U+8D5A（實乃『赚』之簡）・
  『歎』誤作 U+6BCE（實乃『毎』）・『帶』誤作 U+5E26（簡形）。教：**難字可繞，不必硬構**
  （本輪改書『誇張修辭之語』），構碼須向法源檔取形並印 `U+%%04X` 覆讀。
- **量**：正本 **%s 行・%s B・sha `%s`**（行數 +4：空行三・新目一行）。
  31 尺群・**30 綠**，唯 `hlgrid` 紅於『陳印鑑』（**積輪 8**：141–148 未出冊，俟『重建』之令）。
""" % (NL, NB, SHA)

CUTS = [
    (IDX, u"**第 147 輪止：6,663 行・844,364 B・sha `d27787c35aeb`",
     u"**第 148 輪止：%s 行・%s B・sha `%s`" % (NL, NB, SHA)),
    (IDX, u"積輪 7（141–147 未出冊，hlgrid 陳印鑑）", u"積輪 8（141–148 未出冊，hlgrid 陳印鑑）"),
    (IDX, u"收徒門檻二十一組）入冊",
     u"收徒門檻二十一組）＋第七批廿五刀（完結核之甲類：律制・引文・人物・術語之歸真）入冊"),
    (IDX, u"印象之數與他人之數俱不可採』與『**『不可核』須先分「典不可核」與「文未細查」**",
     u"印象之數與他人之數俱不可採』與『**『不可核』須先分「典不可核」與「文未細查」**"),
    (IDX, u"並給可核之比端為錨』・145 立",
     u"並給可核之比端為錨』・148 立『**收官須有帳：以對手指自註為靶・按 12 字邊界分泛靶／短稱／準靶三層回查今檔**，"
     u"仍見者再分甲（可比對・徑治）乙（情節修辭・俟令）丙（他典不可核）——宣稱『结案』之前必經此核』"
     u"與『**逐字回切須連原檔句讀一起回（tail 開關），氣口由文稿自供**；"
     u"印面單段超長須於語意轉折處**分塊**而非削文』與『**器之覆蓋一寬，舊債自浮**"
     u"（本輪 mapchk 因點名之數增一而逮出一行章次之誤；先量舊檔以辨新病與舊債）』・145 立"),
    (IDX, u"俱在檔內（121 節）。", u"俱在檔內（122 節）。"),
]

t1 = io.open(LED, encoding="utf-8").read()
t2 = io.open(IDX, encoding="utf-8").read()
assert u"第 148 輪（2026-11-03" not in t1, u"帳已記過"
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
    print(u"覆讀｜帳 %d 行・索引見第 148：%s・積輪 8：%s・節數 122：%s" % (
        r1.count("\n"), u"是" if u"第 148 輪止" in r2 else u"否",
        u"是" if u"積輪 8" in r2 else u"否", u"是" if u"（122 節）" in r2 else u"否"))
    print(u"覆讀｜裸數之形（只計本輪新增）行 %d・B %d" % (
        len(__import__("re").findall(r"(?<![\d,])\d{4,6}(?= 行)", ADD)),
        len(__import__("re").findall(r"(?<![\d,])\d{6}(?= B)", ADD))))
    for c in sorted({x for x in (r1[-3500:] + r2) if x in MAP}):
        print(u"覆讀病｜簡形 %s U+%%04X" % (c, ord(c)))
