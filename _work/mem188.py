# -*- coding: utf-8 -*-
"""記帳：第 188 輪入 project-hulan-book-cases.md（量・刀・器・教・債）。

帳文之數由 _work/hl188memchk.py 向今產物、備份、六部語料、git、PDF 與十張驗收單取證。
用法：python -X utf8 _work/mem188.py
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

## 第 188 輪（2026-11-26）・自查輪：鏡像／多棱鏡盲側嚴格普查（106 枚・三引號歸位・零 miss）

**奉令**：「繼續」。本輪接 187 之後，轉向他部逐字載體。既有 `wufenchk`（23 鏡）與
`pentachk`（4 面）先跑俱綠；但其盲側明確：短引只驗「兩典之一」、稜鏡只認句首部名且先切句、
組字碼不折。本輪不改靶點、不動結構、未重建 PDF。

### 一・嚴格探針與管轄

| 軸 | 刀前 | 刀後 |
| --- | --- | --- |
| 鏡像／稜鏡 | 23／4 塊 | 23／4 塊 |
| 引文紀錄 | **106** | 106 |
| mirror full | 45 | **48** |
| mirror exempt | 22 | 22 |
| mirror miss | **3** | **0** |
| prism full | 36 | 36 |
| prism miss／未路由／空 | 0／0／0 | 0／0／0 |

判準：鏡像 `「」` 專指五分、`『』` 專指四分；稜鏡只認 `『』`，按引文前最近且不在引號內之部名路由，
不先切句，故跨句引文仍可查。省略號須同檔依序；只折已知組字 `[真/心]→瞋`，未知組字不冒充正字。
22 枚語義豁免逐一有名：戒名、程序名、人名、本書術語、評語與工具註記（如「不復成比丘」「看牆外」
「此形在此律 0 見」），不因出現在引號內就冒充源文。

### 二・三枚真病：四分源文誤用五分引號

| 行 | 舊形 | 今形 |
| --- | --- | --- |
| L2963 | 《四分律》以捨墮第三十「斷僧物而自入己」 | 《四分律》以捨墮第三十『斷僧物而自入己』 |
| L4222 | 本律作「腋已下、膝已上」 | 本律作『腋已下、膝已上』 |
| L4222 | 本律云「犯此八事故」 | 本律云『犯此八事故』 |

三段皆先證 `_tk.norm(q) in _tk.VINAYA`，只改引號樣式，文字不動。刀前 904,290 B・`6c09d2e2de2e`；
刀後 904,290 B・`b1103c376f11`（位元組數不變，sha 變），diff 恰兩行。

### 三・器與尺

* **`probe188a.py`**：六部語料各自路由，輸出每枚引文之部、狀態、檔、上下文與缺口；
  鏡像巢狀引號不丟，稜鏡本書術語之「」不誤入，空引跳過。
* **`verify188.py`：16 合・0 不合**。三引號落地＋106 枚嚴格普查＋22 豁免點名＋既有兩尺＋三植負測；
  負測各一子進程：偽源文咬全鏡像尺、刪「本律」咬形制尺、改評語文字咬全鏡像尺，零旁及。
* **既有兩尺**：`wufenchk` rc0、`pentachk` rc0，主軸未因收緊盲側而倒退。
* **十張累積驗收單 249 目俱綠**：verify172 43・180 25・181 21・182 24・183 23・184 32・
  185 31・186 19・187 15・188 16。
* **32 尺**：不合格唯 `srccchk`（框架系，依前裁不碰）＋`hlgrid`（積輪）；同齡自證
  「正文檔未動：b1103c376f11（904290 bytes）」。

### 四・自犯與教（四則）

1. **引號樣式本身是來源宣稱**——`wufenchk` 短引只驗「兩典之一」，會把四分源文誤用五分引號之處放行；
   嚴格按鏡像兩式路由後，三枚真病乃現。**教：異部引文不可只證存在，須證引號樣式與所屬部相合。**
2. **語義豁免須先入尺**——初版把稜鏡本書術語之「」也當源引，得 8 枚偽候選；鏡像短引又混入戒名與評語。
   改為稜鏡只認『』、鏡像 22 枚明列豁免，真候選只剩 3。**教：形制器不可假裝能讀語義；例外須逐枚具名。**
3. **負測子進程不跑既有兩尺，免旁及**——偽源文會同時觸新尺與 `wufenchk`；子模式跳過舊尺後，
   三植才各咬一點。**教：負測要量的是指定尺，不是順帶重跑全軍。**
4. **累積尺不可硬綁輪次備份**——`verify187` 因固定 r187a diff 把本輪兩行也算入而假紅；
   刪備份差檢查、保留四行初制內容尺，目數 17→15。**教：輪次指紋與備份差屬帳文覆核器，不屬累積內容尺。**

### 五・今量與債

正本 **6,848 行・904,290 B・sha256 `b1103c376f11`**（刀前 `6c09d2e2de2e`・位元組數不變）｜
21 章・129 案｜附錄起 **L6234・615 行**｜印面段落 **2,644**・逾 320 字者 **0**｜
**32 尺紅唯二：`srccchk`＋`hlgrid`**｜**十單 249 目俱綠**｜鏡像／稜鏡 **106＝84 full＋22 exempt＋0 miss**。

**債**：① **靶點呈裁案仍候裁**，未奉裁前靶點欄一字不動。
② 戒名／術語／評語之語義例外仍須人工目驗，器可硬守邊界，不能代判名字。
③ **積輪 5**：184・185・186・187・188 未出冊，兩式仍 11-17 20:53／20:55 之 257 頁，須令方建。
④ commit `b871728` 訊息之簡形舊債仍候示，非奉明令不 amend。
**待推**：二十二筆（187 止之二十筆＋本輪書・帳兩筆）。

"""

raw = io.open(P, "rb").read()
s = raw.decode("utf-8")
assert s.count(chr(13)) == 0 and u"## 第 188 輪" not in s, u"本輪已記或行尾異常"
s2 = s.rstrip() + ENTRY.replace(chr(10), NL)
assert s2.count(u"## 第 188 輪") == 1 and s2.count(chr(13)) == 0
bak = HP.bakpath(u"mem188", src=P)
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
