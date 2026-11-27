# -*- coding: utf-8 -*-
"""記帳：第 193 輪補・印面重建（奉「重建 PDF」）入專案記憶。

事實由 _work/hl193rebuildchk.py 向正本、舊備份、新 PDF、七檢、十四單、32 尺與 git 取證。
用法：python -X utf8 _work/mem193rebuild.py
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

## 第 193 輪補・印面重建（2026-11-26・奉「重建 PDF」）

**令**：「重建 PDF」。正本一字未動（6,850 行・904,568 B・sha `9b75695e7914`），
只重建影印／螢幕兩式；舊兩式先存 `_archive/備份/護欄/PDF重建前_20261126_第2次/`。

### 一・重建前後

| 式 | 重建前 | 重建後 |
| --- | --- | --- |
| 影印 | 7,213,514 B・sha `7a423c91b271`・11-26 08:09:39 | **7,213,579 B・sha `56f91b7d92a5`・11-26 12:37:11** |
| 螢幕 | 7,214,363 B・sha `290d044c9ef8`・11-26 08:12:29 | **7,214,428 B・sha `d81ddf3d779c`・11-26 12:38:34** |

兩式俱 **257 頁・408 書籤**；目錄 **311 條**注入＝實測，第一回合收斂；
頁眉章級 **22 條**、正文起 p24、蓋 **212 頁**，缺蓋／錯題／多蓋俱 0。

### 二・七檢與獨立驗收

* `verify_hulan.py` 兩式俱「甲乙丙丁戊己庚**七檢俱中**」。
* 篇題 **31／31** 居頁首；圍欄 **28／28** 同頁；抽驗應見 **573 條**缺 0；
  附錄三位數以上歷號 **79 枚**缺 0；頁眉四判負測俱點名。
* `pdfaccept190.py` 兩式三軸 **6 合・0 不合**：408／408 書籤逐頁命中、
  311／311 目錄三序列一致、PDF 結構／字型／幾何零病。
* 正文細於 9.0pt 之字 **0**（最細 9.4pt）；兩式各 **11 種字型全嵌**、全白頁 **0**、字框出頁 **0**。

### 三・全尺與積輪

* `hlgrid` **綠**；32 尺不合格唯 `srccchk`（九項俱在雙子星 `pair*.py`，依前裁不碰）。
* 十四張累積驗收單 **312 目俱綠**：verify172 43・180 25・181 21・182 24・183 23・
  184 32・185 31・186 19・187 15・188 15・189 22・190 14・191 12・192 16。
* 末次印面重建即本輪，**積輪 0**。兩式 PDF 皆晚於正本，`hlgrid` 之陳印鑑紅解除。
* 未推；靶點呈裁案仍候裁，靶點欄一字未動。

"""

raw = io.open(P, "rb").read()
s = raw.decode("utf-8")
assert s.count(chr(13)) == 0 and u"## 第 193 輪補・印面重建" not in s, u"重建節已記或行尾異常"
s2 = s.rstrip() + ENTRY
assert s2.count(u"## 第 193 輪補・印面重建") == 1 and s2.count(chr(13)) == 0
bak = HP.bakpath(u"mem193rebuild", src=P)
io.open(bak, "wb").write(raw)
io.open(P, "wb").write(s2.encode("utf-8"))
rb = io.open(P, "rb").read()
assert rb == s2.encode("utf-8") and rb.decode("utf-8").count(chr(13)) == 0
print(u"193 重建入帳成｜%d→%d B・sha %s→%s" % (
    len(raw), len(rb), hashlib.sha256(raw).hexdigest()[:12], hashlib.sha256(rb).hexdigest()[:12]))
print(u"備份 %s" % bak)
M = set(_simpmap.MAP) | set(_simpdict.MAP)
hits = sorted({c for c in ENTRY if c in M})
print(u"帳文簡形（引證之形宜目驗）：%s" % u"".join(hits))
for c in hits:
    print(u"  %s U+%04X｜%s" % (c, ord(c), [x[:70] for x in ENTRY.split(chr(10)) if c in x][:3]))
