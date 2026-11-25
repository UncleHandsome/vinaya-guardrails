# -*- coding: utf-8 -*-
"""記帳：第 190 輪入 project-hulan-book-cases.md（量・刀・器・教・債）。

帳文之數由 _work/hl190memchk.py 向今產物、產生器、草稿、git、PDF 與十二張驗收單取證。
用法：python -X utf8 _work/mem190.py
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

## 第 190 輪（2026-11-26）・自查輪：現代學術著作登記普查（六作八作者全合・產生器補合著者斷言）

**奉令**：「繼續」。本輪查附錄「本書所稱現代著作之登記」與其產生器。
範圍先定：**六行學術著作及其八位作者**；阿姜曼、阿姜李、阿姜放、阿姜查等宗教師承名
是傳承敘事，不是本書所引學術著作，明列排除，不擴表。本輪書身文字未改，未重建 PDF。

### 一・普查結果

| 作品 | 作者 | 首見章 | 附錄行 |
| --- | --- | --- | --- |
| Nudge | 理查·塞勒、卡斯·桑斯坦 | 第十九章 | L6713 |
| Fogg Behavior Model | BJ·福格 | 第十九章 | L6714 |
| Atomic Habits | 詹姆斯·克利爾 | 第十九章 | L6715 |
| Ego Depletion | 羅伊·鮑邁斯特 | 第二十章 | L6716 |
| The Buddhist Monastic Code | 坦尼沙羅尊者 | 第十九章 | L6717 |
| Broken Windows Theory | 喬治·凱林、詹姆斯·威爾遜 | 第二章 | L6718 |

六作品、八作者、中文稱、原文名、首見章次、附錄實表逐項全合；無重複、無幽靈、無年份出版社。
**真病不在表，而在產生器覆蓋不足**：`gen_appendix.MODERN` 每作只帶一個人名錨，
Nudge 與 Broken Windows 之合著者未逐枚斷言，表今日雖對，來日刪一名仍可能靜默過關。

### 二・產生器修復

新增 `AUTHOR_ANCHORS`，八枚作者錨逐枚入斷言：
Nudge 驗理查·塞勒與卡斯·桑斯坦；Broken Windows 驗喬治·凱林與詹姆斯·威爾遜；
餘四作各驗其作者。`modern_section` 對每枚錨實掃正文，缺一即紅。

重算 `appendix_jieben.md` 前後 sha 均為 `dc648e002c53`，內容一字未漂；
書身仍 **904,505 B・`da0e2e8a8a2d`・6,850 行**，附錄 **L6234・617 行**。
`apxchk` 書對器合同齡，證明這次只硬化了產生器，沒有暗改產物。

### 三・器與尺

* **`probe190a.py`**：六作／八作者／首見章／附錄實表逐項對帳，宗教師承七名明列排除。
* **`verify190.py`：14 合・0 不合**。產生器八作者斷言＋實跑＋六作普查＋三植負測；
  合著者錨改字咬「產生器實跑」、Nudge 錯章咬「六作登記普查」、Atomic Habits 換幽靈鍵咬同名尺，零旁及。
* **十二張累積驗收單 282 目俱綠**：verify172 43・180 25・181 21・182 24・183 23・184 32・
  185 31・186 19・187 15・188 15・189 20・190 14。
* **兩鏡像尺＋apxchk**：`wufenchk`／`pentachk`／`apxchk` 俱 rc0。
* **32 尺**：不合格唯 `srccchk`（框架系，依前裁不碰）＋`hlgrid`（積輪）；同齡自證
  「正文檔未動：da0e2e8a8a2d（904505 bytes）」。

### 四、自犯與教（四則）

1. **產物全合不等於產生器全合**——六列表今日逐格皆對，源碼卻只驗每作一人；
   若無源碼審視，會把「表正確」誤當「法源嚴密」。**教：生成物與生成器須各立一尺。**
2. **合著者不能由一個代表錨代驗**——Nudge 之桑斯坦、破窗理論之凱林都是獨立作者；
   補八錨後，缺任一人都會即紅。**教：名單有幾人，斷言就須有幾枚。**
3. **範圍須先定，否則現代一詞會無限膨脹**——森林派師承亦是現代人名，但不是學術著作；
   明列七名排除，避免把傳承敘事硬塞進參考書目。**教：凡例之名詞範圍須由本輪宣稱句式劃定。**
4. **負測要分層**——改作者錨只該咬產生器，錯章／幽靈只該咬登記表；
   子模式用 `HL190_NEG_CASE` 隔離兩層，才得零旁及。**教：負測不可把生成鏈全跑一遍再數紅。**

### 五・今量與債

正本 **6,850 行・904,505 B・sha256 `da0e2e8a8a2d`（本輪未變）**｜21 章・129 案｜
附錄起 **L6234・617 行**｜印面段落 **2,644**・逾 320 字者 **0**｜
**32 尺紅唯二：`srccchk`＋`hlgrid`**｜**十二單 282 目俱綠**｜現代學術著作 **6＝6 ok・8 作者・0 缺・0 幽靈**。

**債**：① **靶點呈裁案仍候裁**，未奉裁前靶點欄一字不動。
② 戒名／術語／評語之語義例外仍須人工目驗，器可硬守邊界，不能代判名字。
③ **積輪 7**：184・185・186・187・188・189・190 未出冊，兩式仍 11-17 20:53／20:55 之 257 頁，須令方建。
④ commit `b871728` 訊息之簡形舊債仍候示，非奉明令不 amend。
**待推**：二十六筆（189 止之二十四筆＋本輪書・帳兩筆）。

"""

raw = io.open(P, "rb").read()
s = raw.decode("utf-8")
assert s.count(chr(13)) == 0 and u"## 第 190 輪" not in s, u"本輪已記或行尾異常"
s2 = s.rstrip() + ENTRY.replace(chr(10), NL)
assert s2.count(u"## 第 190 輪") == 1 and s2.count(chr(13)) == 0
bak = HP.bakpath(u"mem190", src=P)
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
