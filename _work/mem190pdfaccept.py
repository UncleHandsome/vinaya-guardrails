# -*- coding: utf-8 -*-
"""記帳：第 190 輪補二・PDF 獨立驗收（奉「繼續 3」）入 project-hulan-book-cases.md。

帳文之事實由 _work/hl190pdfacceptchk.py 向正本、兩式 PDF、驗收器、累積尺與 git 取證。
用法：python -X utf8 _work/mem190pdfaccept.py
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
ENTRY = u"""

---

## 第 190 輪補二・PDF 獨立驗收（2026-11-26・奉「繼續 3」）

**令**：「繼續 3」。正本與兩式 PDF 俱未改、未重建；只補三項獨立驗收：
全書籤逐條對頁、全目錄頁碼對題、PDF 結構／字型／頁面幾何。

### 一・三軸結果

| 軸 | 管轄 | 實測 | 判 |
| --- | --- | --- | --- |
| 甲・全書籤 | 兩式各 408 條 | 實際 408＝中介 md 重算 408；定位缺 0、目標頁缺題 0、大綱全等 | 合 |
| 乙・全目錄 | 兩式各 311 條 | cache 311＝印面重算 311＝PDF 右緣數字 311；三序列逐項全等；版本 v1、頁數 257、全頁退路 0 | 合 |
| 丙・結構／字型／幾何 | 兩式各 257 頁 | 未修復、未加密；594.96×841.92pt、旋轉 0；11 種字型全嵌；全白頁 0、正文細於 9pt 0、字框出頁 0 | 合 |

`pdfaccept190.py` 兩式各三軸，**6 合・0 不合**。頁眉仍由 `verify_hulan.py` 第七檢逐頁校之；
此次結構軸另量字框邊界，頁眉帶 8.6pt 不混入正文細字。

### 二・指紋與累積驗收

* 正本仍 **6,850 行・904,505 B・sha `da0e2e8a8a2d`**；靶點欄 134 格一字未動。
* 影印仍 **7,213,514 B・sha `7a423c91b271`**；螢幕仍 **7,214,363 B・sha `290d044c9ef8`**；
  兩式皆 **257 頁・408 書籤**，mtime 仍為 11-26 08:09:39／08:12:29。
* `verify_hulan.py` 兩式七檢俱中；十二張累積驗收單 **282 目俱綠**；`hlbattery.py` 紅唯 `srccchk`。
* **積輪 0**；未推。靶點呈裁案仍候裁，結構案依前裁不動。

### 三・器之修正與教訓

* 書籤期望表必須取**實際送排之中介 md**：`headings(md)` 為 408；直接取正本為 413，
  差五題在送排前已被處理。拿正本冒充建置表會假紅，這與第 244 輪「手抄樣本落後」同族。
* 目錄右緣數字不得再用 `y < 90% 頁高` 裁頁尾：每張目錄末行會被誤刪，實測少 5 枚；
  右緣位置已足以排除置中頁碼，故只留右緣門限。
* cache 之版本、頁數、311 枚頁碼與印面重算、印面數字三序列同時對合；任一環節為零或不等即紅。
* `_work/pdfaccept190.tsv` 只是本輪明細，驗收器不依賴它；清場後仍可獨立復跑。

"""

raw = io.open(P, "rb").read()
s = raw.decode("utf-8")
assert s.count(chr(13)) == 0 and u"## 第 190 輪補二・PDF 獨立驗收" not in s, u"本節已記或行尾異常"
s2 = s.rstrip() + ENTRY
assert s2.count(u"## 第 190 輪補二・PDF 獨立驗收") == 1 and s2.count(chr(13)) == 0
bak = HP.bakpath(u"mem190pdfaccept", src=P)
io.open(bak, "wb").write(raw)
io.open(P, "wb").write(s2.encode("utf-8"))
rb = io.open(P, "rb").read()
assert rb == s2.encode("utf-8") and rb.decode("utf-8").count(chr(13)) == 0
print(u"PDF 驗收入帳成｜%d→%d B・sha %s→%s" % (
    len(raw), len(rb), hashlib.sha256(raw).hexdigest()[:12], hashlib.sha256(rb).hexdigest()[:12]))
print(u"備份 %s" % bak)
M = set(_simpmap.MAP) | set(_simpdict.MAP)
hits = sorted({c for c in ENTRY if c in M})
print(u"帳文簡形（引證之形宜目驗）：%s" % u"".join(hits))
for c in hits:
    print(u"  %s U+%04X｜%s" % (c, ord(c), [x[:70] for x in ENTRY.split(chr(10)) if c in x][:3]))
