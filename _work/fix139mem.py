# -*- coding: utf-8 -*-
"""第 139 輪記帳：長帳補一節・索引更新（形從法源取，數由產物算）。"""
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

ADD = u"""## 第 139 輪（2026-11-02・弱證自註義同字異・FORM 修至『若』起・pairchk 增『已註』Tier）

- **138 留債（弱證 2・未定位 2）今了，結論反轉**：四枚逐條查語料——
  ①**『尼端一字不易』如實**：比端細判確有全同之句（@62221『…若四反五反六反在前默然住得衣者善若不得衣過是求得衣者尼薩耆波逸提』），
     pairchk 之所以報未定位，是 `canonseg.FORM` 只認『若比[丘尼]』起頭，漏了以『若不得衣…』起之戒相——
     **尺瞎而書如實：先修器，不改書**（若冒然改書即造偽病）。
  ②第3 條一筆書中本已自註『與甲部第3條（非時衣）同一時制之兩面』，屬如實，不動。
  ③④第18・第30 兩條義同而字異（比端作『自手捉金銀若錢教人捉若置地受』・『知是僧物自求入己者』）
     → K6/K7 兩刀各附比端原句並自註『義同字異』。
- **器修**：`FORM` 改認任何『若』起之戒文句（不得禁句內之『若』——戒文自有『若過』『若不得衣』之疊，
  139 先試『禁 crossing 若』即把比1 之全句殺掉，是為過度收緊之戒），只以長度為限；比端三十條之諸式由 74 增至 107。
  pairchk 再增『已註』Tier：本句之內（宣稱之後 90 字）見『義同字異／字異義同／同一時制之兩面／與比丘端同／異文』者，
  歸已註而不占軟報之名——豁免所認之詞如實列於式旁。
- **量**：宣稱 9 枚今為 **合 6・已註 3・弱證 0・未定位 0・可疑 0**；負測五桩俱合（含『同一戒文改稱第5條須逮可疑』）。
- **教一・器之盲会让如實之文顯得有錯**：判『書病』前先問『尺看不看得见这一式』——
  本轮三处（一字不易・兩面・義同字異）皆然：先改器之視野，再談書。
- **教二・刀內取句不重打**：比端原句一律自 `canonseg.formulas` 之實句切出（去『若比丘』頭・去『尼薩耆波逸提』尾，
  並 assert 含所拾之詞＋norm 連寫見於語料）；臨時以碼位構『捉』字又成『插』（同型第七犯），法源取形之約再確。
- **自犯**：heredoc 逐條 assert 之 patch 中斷於第 5 目，致檔未寫而尺半改（NameError 現形）；
  覆以 Edit 三處補齊並 ast 復核。教：多目 patch 宜一次寫成一個檔，中斷即整檔重來，不做半成品。
- **量・册**：正本 **6,615 行・834,338 B・sha `03b3a185f50b`**；30 尺唯 hlgrid 紅（**積輪 4**：134–139 之書刀俱未出冊）；
  commit `8e8ff62`。探針用畢逐名刪除。
- **留債**：pairchk 只覆尼捨墮一篇之 9 枚宣稱（全書他處無『甲部第N條』之式）；
  若往後僧殘・單提也作如是對應宣稱，須補窗並重推閾。
"""
CUTS = [
    (IDX, u"**第 138 輪止：6,615 行・834,192 B・sha `d7e4698b3879`（137・138 無書刀）",
     u"**第 139 輪止：6,615 行・834,338 B・sha `%s`" % SHA),
    (IDX, u"・七檢俱中・30 尺全綠（hlgrid 紅於『陳印鑑』，積輪 3：134・135・136 未出冊）",
     u"・七檢俱中・30 尺全綠（hlgrid 紅於『陳印鑑』，積輪 4：134–139 之書刀未出冊）"),
    (IDX, u"喻體七刀＋計數名目四刀入冊", u"喻體七刀＋計數名目四刀＋自註義同字異兩刀入冊"),
    (IDX, u"pairchk 第 30 尺（尼・比『同甲部第N條』之條號對應：一條諸式取最大重合・閾 0.34 由產物之兩群空隙推・"
           u"合 5／弱證 2／可疑 0／未定位 2，弱與未皆軟報不紅）、",
     u"pairchk 第 30 尺（尼・比『同甲部第N條』之條號對應：一條諸式取最大重合・閾 0.34 由產物之兩群空隙推・"
     u"FORM 認任何『若』起之戒文句・四判為合 6／已註 3／弱證 0／未定位 0・可疑 0，弱・已註・未皆軟報不紅）、"),
    (IDX, u"＋`3f2cc04`（帳目之提交自此不追列）", u"＋`3f2cc04`＋`8e8ff62`（帳目之提交自此不追列）"),
    (IDX, u"、138 立『取那一式不可先驗定，須以兩端能否重合反證（一條諸式取 max）』",
     u"、139 立『器之盲会让如實之文顯得有錯——判書病前先問尺看不見哪一式（一字不易本如實，因 FORM 只認若比丘起頭而瞎）』與『多目 patch 一次寫成一檔，中斷即整檔重來』、138 立『取那一式不可先驗定，須以兩端能否重合反證（一條諸式取 max）』"),
    (IDX, u"歷戒明細俱在檔內（112 節）。", u"歷戒明細俱在檔內（113 節）。"),
]
t1 = io.open(LED, encoding="utf-8").read()
t2 = io.open(IDX, encoding="utf-8").read()
assert u"第 139 輪（2026-11-02" not in t1, u"帳已記過"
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
    print(u"覆讀｜帳 %d 行・索引見第 139：%s" % (r1.count("\n"), u"是" if u"第 139 輪止" in r2 else u"否"))
