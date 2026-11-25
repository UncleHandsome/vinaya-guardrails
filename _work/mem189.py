# -*- coding: utf-8 -*-
"""記帳：第 189 輪入 project-hulan-book-cases.md（量・刀・器・教・債）。

帳文之數由 _work/hl189memchk.py 向今產物、備份、登記器、git、PDF 與十一張驗收單取證。
用法：python -X utf8 _work/mem189.py
"""
import hashlib
import io
import os
import sys

_R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
for _p in (_R, os.path.join(_R, "_work")):
    if _p not in sys.path:
        sys.path.insert(0, _p)
import hulan_path as HP
import _simpmap
import _simpdict

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
P = os.path.join(r"C:\Users\lionc\.qoder\projects\C--Users-lionc-OneDrive-----------------\memory",
                 "project-hulan-book-cases.md")
NL = chr(10)
ENTRY = u"""

---

## 第 189 輪（2026-11-26）・自查輪：署名引文與自撰登記普查（兩真病・自撰 8→10・共用行數）

**奉令**：「繼續」。本輪查凡例 L75／L94 之署名引文規則：義引／非逐字須如實標記；
未覆核之概括不得掛粗體或署名逐字。既有 `hlregister` 只掃 `> ——` 題詞與六式自撰，
對行內署名概括無覆蓋。本輪不改靶點、不動正文結構、未重建 PDF。

### 一・普查與候選

| 軸 | 刀前 | 刀後 |
| --- | --- | --- |
| 署名候選 | **43** | **42** |
| 未登記自撰 | **2**（L996／L3026） | **0** |
| 直接歸屬 | **1**（L5624） | **0** |
| 登記器自撰 | **8** | **10** |
| 正文行數 | 6,848 | **6,850**（附錄再生＋2） |

初版另報四枚偽候選：L2706／L5866 是敘事中之人名與「說法」，L5622／L5623 是明言
「非道宣自著／非道宣原判」之術語與解說；收緊判式後排除，真病只剩三處。

### 二・三處歸真＋登記器修復

1. **L996**：已有「本書撮舉之喻，非彼經論之現成句」之自稱，卻不在六式名單；
   補入 `hlregister.MARKS`，不改正文。
2. **L3026**：明標「此據其義，非《鈔》文逐字」，仍加粗且未入登記；
   補入標記名單，並去掉粗體，只留本書概括。
3. **L5624**：舊作「道宣律師向全體漢傳佛教徒宣告：**…**」，無來源、無義引標記；
   改為「本書據南山『四分通大乘』之判，將持守二百五十戒理解為…」，去除虛假直接歸屬。

正文 diff 恰 L3026／L5624 兩行。隨後 `append_appendix.py --refresh --go --tag=r189apx`
重算登記表：自撰 8→10，附錄 615→617 行，全檔 6,848→6,850；`apxchk` 書對器合同齡。

### 三・共用行數與舊尺去硬綁

* **新 `hulan_shape.py`**：`EXPECTED_LINES = 6850`，verify184–188 不再各抄 6848。
* **verify182**：自撰帳期望 8→10，內容尺不變。
* **verify186**：兩枚組字豁免改按引文內容認，不再寫死 L6794；附錄增行後移至 L6796 不假紅。
* **verify188**：刪固定 r188a 備份差，保留三引號內容尺，目數 16→15。
* **verify189**：20 合・0 不合；三植各一子進程——刪 L3026 標記、刪 L996 自撰標記、
  植 L5622 直接宣告——各咬一點、零旁及。

### 四・器與尺

* **`probe189a.py`**：人名／師承＋引號或粗體共現，分 meta／title／source／self／mention／
  unregistered_self／direct_risk；對照 `hlregister.scan`，未登記自撰與直接歸屬逐枚點名。
* **`hlregister.py`**：新增「本書撮舉之喻」「此據其義，非」兩式，生成表自算 10 條。
* **十一張累積驗收單 268 目俱綠**：verify172 43・180 25・181 21・182 24・183 23・184 32・
  185 31・186 19・187 15・188 15・189 20。
* **既有兩鏡像尺＋apxchk**：`wufenchk`／`pentachk`／`apxchk` 俱 rc0。
* **32 尺**：不合格唯 `srccchk`（框架系，依前裁不碰）＋`hlgrid`（積輪）；同齡自證
  「正文檔未動：da0e2e8a8a2d（904505 bytes）」。

### 五・自犯與教（四則）

1. **登記器不能只收題詞行**——`hlregister` 原只掃 `> ——` 與六式自撰，行內已有自撰語義者漏帳；
   補標記後 L996／L3026 乃入。**教：登記器之管轄須按宣稱句式，不按行首樣式。**
2. **署名＋粗體宣告而無來源，是假歸屬高風險**——L5624 由內容尺全綠卻直接歸屬道宣；
   改為本書概括後，意思不失而責任歸位。**教：有無來源標記須與文字真假分尺。**
3. **生成表增行會推走行號白名單**——verify186 寫死 L6794，附錄＋2 後兩格移到 L6796 而假紅；
   改按引文內容認。**教：跨版本白名單不得用座標當鍵。**
4. **負測子進程須跳過固定態自證與漂移檢**——刪標記會讓探針自證 rc1、主文假植會讓 apxchk 漂移；
   子模式只量 TSV 病單，既有生成器檢查留母進程。**教：負測要隔離指定尺，不順帶重跑全鏈。**

### 六・今量與債

正本 **6,850 行・904,505 B・sha256 `da0e2e8a8a2d`**（刀前 904,290 B・`b1103c376f11`）｜
21 章・129 案｜附錄起 **L6234・617 行**｜印面段落 **2,644**・逾 320 字者 **0**｜
**32 尺紅唯二：`srccchk`＋`hlgrid`**｜**十一單 268 目俱綠**｜署名候選 **42＝35 mention＋4 title＋1 source＋2 self＋0 病**。

**債**：① **靶點呈裁案仍候裁**，未奉裁前靶點欄一字不動。
② 戒名／術語／評語之語義例外仍須人工目驗，器可硬守邊界，不能代判名字。
③ **積輪 6**：184・185・186・187・188・189 未出冊，兩式仍 11-17 20:53／20:55 之 257 頁，須令方建。
④ commit `b871728` 訊息之簡形舊債仍候示，非奉明令不 amend。
**待推**：二十四筆（188 止之二十二筆＋本輪書・帳兩筆）。

"""

raw = io.open(P, "rb").read()
s = raw.decode("utf-8")
assert s.count(chr(13)) == 0 and u"## 第 189 輪" not in s, u"本輪已記或行尾異常"
s2 = s.rstrip() + ENTRY.replace(chr(10), NL)
assert s2.count(u"## 第 189 輪") == 1 and s2.count(chr(13)) == 0
bak = HP.bakpath(u"mem189", src=P)
io.open(bak, "wb").write(raw)
io.open(P, "wb").write(s2.encode("utf-8"))
rb = io.open(P, "rb").read()
assert rb == s2.encode("utf-8") and rb.decode("utf-8").count(chr(13)) == 0
print(u"入帳成｜%d→%d B・sha %s→%s" % (
    len(raw), len(rb), hashlib.sha256(raw).hexdigest()[:12], hashlib.sha256(rb).hexdigest()[:12]))
print(u"備份 %s" % bak)
M = set(_simpmap.MAP) | set(_simpdict.MAP)
hits = sorted({c for c in ENTRY if c in M})
print(u"帳文簡形（引證之形宜目驗）：%s" % u"".join(hits))
for c in hits:
    print(u"  %s U+%04X｜%s" % (c, ord(c), [x[:70] for x in ENTRY.split(NL) if c in x][:3]))
