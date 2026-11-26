# -*- coding: utf-8 -*-
"""記帳：第 190 輪補・印面重建（奉「重建PDF」）入 project-hulan-book-cases.md。

帳文之數由 _work/hl190rebuildchk.py 向今產物、重建前備份、PDF、git 與十二張驗收單取證。
用法：python -X utf8 _work/mem190rebuild.py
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

## 第 190 輪補・印面重建（2026-11-26・奉「重建PDF」）

**令**：「重建PDF」。正本一字未動（6,850 行・904,505 B・sha `da0e2e8a8a2d`），
只重建《佛陀的護欄》影印／螢幕兩式；舊兩式先存 `_archive/備份/護欄/PDF重建前_20261126/`。

### 一・重建前後

| 式 | 重建前 | 重建後 |
| --- | --- | --- |
| 影印 | 7,206,626 B・sha `88cd5ddfe8f3`・11-17 20:53 | **7,213,514 B・sha `7a423c91b271`・11-26 08:09:39** |
| 螢幕 | 7,207,475 B・sha `2028a596993a`・11-17 20:55 | **7,214,363 B・sha `290d044c9ef8`・11-26 08:12:29** |

兩式俱 **257 頁・408 書籤**；目錄 **311 條**注入＝實測，第二回合收斂；
頁眉章級 **22 條**、正文起 p24、蓋 **212 頁**，缺蓋／錯題／多蓋俱 0。

### 二・七檢與字型

* `verify_hulan.py` 兩式俱「甲乙丙丁戊己庚**七檢俱中**」。
* 篇題 **31／31** 居頁首；圍欄 **28／28** 同頁；抽驗應見 **573 條**（結構 8＋逐字錨 565）缺 0；
  附錄三位數以上歷號 **79 枚**印面缺 0；頁眉四判負測俱點名。
* 正文細於 9.0pt 之字 **0**（最細 9.4pt）；頁眉帶 8.6pt 乃裝幀之制，非病。
* 兩式各 **11 種 Type0 字型全嵌**，未嵌 Type0 **0**；全白頁 **0**。
* 軟報尾白三處已目視：p16 目錄續頁、p251 現代著作登記頁、p223 節題＋引導段接 p224 完整表格；
  內容不缺，列為可接受留白，不作硬病。

### 三・全尺與積輪

* `hlgrid` **綠**；32 尺不合格唯 `srccchk`（九項俱在雙子星 `pair*.py`，依前裁不碰）。
* 十二張累積驗收單 **282 目俱綠**：verify172 43・180 25・181 21・182 24・183 23・184 32・
  185 31・186 19・187 15・188 15・189 20・190 14。
* 末次印面重建即本輪，**積輪 0**。兩式 PDF 皆晚於正本，`hlgrid` 之陳印鑑紅解除。
* 未推；靶點呈裁案仍候裁，靶點欄一字未動。

"""

raw = io.open(P, "rb").read()
s = raw.decode("utf-8")
assert s.count(chr(13)) == 0 and u"## 第 190 輪補・印面重建" not in s, u"重建節已記或行尾異常"
s2 = s.rstrip() + ENTRY.replace(chr(10), NL)
assert s2.count(u"## 第 190 輪補・印面重建") == 1 and s2.count(chr(13)) == 0
bak = HP.bakpath(u"mem190rebuild", src=P)
io.open(bak, "wb").write(raw)
io.open(P, "wb").write(s2.encode("utf-8"))
rb = io.open(P, "rb").read()
assert rb == s2.encode("utf-8") and rb.decode("utf-8").count(chr(13)) == 0
print(u"重建入帳成｜%d→%d B・sha %s→%s" % (
    len(raw), len(rb), hashlib.sha256(raw).hexdigest()[:12], hashlib.sha256(rb).hexdigest()[:12]))
print(u"備份 %s" % bak)
M = set(_simpmap.MAP) | set(_simpdict.MAP)
hits = sorted({c for c in ENTRY if c in M})
print(u"帳文簡形（引證之形宜目驗）：%s" % u"".join(hits))
for c in hits:
    print(u"  %s U+%04X｜%s" % (c, ord(c), [x[:70] for x in ENTRY.split(NL) if c in x][:3]))
