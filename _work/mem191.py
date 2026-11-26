# -*- coding: utf-8 -*-
"""記帳：第 191 輪・三盲側（款級指針／數值宣稱／非粗體歸屬）入專案記憶。

帳文事實由 _work/hl191memchk.py 向正本、備份、PDF、十三張驗收單、32 尺與 git 取證。
用法：python -X utf8 _work/mem191.py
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

## 第 191 輪（2026-11-26）・三盲側：款級指針、可枚舉數值、非粗體出處歸屬

**奉令**：「繼續 3」。三軸先立唯讀探針，逐候選查證後才動書；不重建 PDF。

### 一・三軸結果

| 軸 | 管轄與實測 | 判 |
| --- | --- | --- |
| 甲・款級強指針 | H4 款頭 42、座標 42；完整章節款／本章節款強指針 **0**。全書四枚 `款①／本款／同款` 皆凡例自舉、鏡像標籤或敘事，不是內部座標 | 無管轄，只作新式樣絛線，不立虛尺 |
| 乙・可枚舉總數 | **7／7 全合**：L460 四章 71 案、L1002 五重、L3470 三種、L4250 十七僧殘、L4719 109 條、L5758 表合計 227／250 | 合 |
| 丙・非粗體歸屬 | **9 候選、0 待查**：4 條理論／著作起源、5 條有標記；L5676 擬句已明標本書概括 | 合 |

### 二・唯一書身刀

L5676 原句把「學戒先須明其制意」直接掛成弘一提出的原則；本地六典查無該原形，
但這不構成「弘一未說」的反證。今改為：

> 是本書將其開示概括為「學戒先須明其制意」這一貫穿全篇的法理原則（本書概括，非逐字）

只改這一行：**6,850 行・904,568 B・sha `9b75695e7914`**；CRLF 6849／6849，
21 章・129 案・附錄 L6234／617 行・印面段落 2,644・逾 320 字 0。
靶點欄 134 格一字未動。

### 三・器與負測

* `verify191.py` **12 合・0 不合**；七植負測：幽靈款、錯總數、少一列表項、表合計錯、
  無標直接歸屬、加概括標記轉綠、單人名不紅，俱點名且零旁及。
* `verify189.py` 隨第三處安全概括更新：正文 diff 三行、署名候選 **43**、**22 合・0 不合**；
  三負測以 `HL189_NEG_TAG` 隔離目標軸，避免植入本身改類別而造成旁及。
* 十三張累積驗收單 **296 目俱綠**：verify172 43・180 25・181 21・182 24・183 23・
  184 32・185 31・186 19・187 15・188 15・189 22・190 14・191 12。
* 32 尺紅唯 `srccchk`（框架系，依前裁不碰）＋`hlgrid`（產物舊於正本）。

### 四・PDF 與債

兩式 PDF 未重建、未改：影印 **7,213,514 B・`7a423c91b271`**、螢幕 **7,214,363 B・`290d044c9ef8`**，
仍各 257 頁・408 書籤，mtime 仍 11-26 08:09:39／08:12:29；正本 mtime 為 09:43，
故 **積輪 1**，`hlgrid` 紅即此，非書病。未推；靶點呈裁案仍候裁，結構案依前裁不動。

### 五・教訓

1. **M＝0 不是綠**：款級強指針今日無管轄，四枚字面命中全是非指針；只立出現即查的絛線，不報常設尺已覆蓋。
2. **數值必須綁對容器**：L1352 的「共九條」在列表項內，是 2＋7 的算式，不是三點列表；L5746「列為一目」之一目是章目，不是 17 列表。先分流載體再比數。
3. **算式只取宣稱前方分量**：L460 同行後段另有十五／十六章，不能一起加進「四章合計」；改取宣稱前分量後 18＋18＋20＋15＝71。
4. **提出理論不等於逐字引句**：破窗、選擇架構、福格公式是理論起源；弘一擬句則須標本書概括。語料查無只能說無從證，不能反證未說。
5. **負測器自身也會改類別**：verify189 的植入若讓候選由 mention 變 self，會產生第二個紅；子進程只啟用目標軸，才維持一點名零旁及。

"""

raw = io.open(P, "rb").read()
s = raw.decode("utf-8")
assert s.count(chr(13)) == 0 and u"## 第 191 輪" not in s, u"本輪已記或行尾異常"
s2 = s.rstrip() + ENTRY
assert s2.count(u"## 第 191 輪") == 1 and s2.count(chr(13)) == 0
bak = HP.bakpath(u"mem191", src=P)
io.open(bak, "wb").write(raw)
io.open(P, "wb").write(s2.encode("utf-8"))
rb = io.open(P, "rb").read()
assert rb == s2.encode("utf-8") and rb.decode("utf-8").count(chr(13)) == 0
print(u"191 入帳成｜%d→%d B・sha %s→%s" % (
    len(raw), len(rb), hashlib.sha256(raw).hexdigest()[:12], hashlib.sha256(rb).hexdigest()[:12]))
print(u"備份 %s" % bak)
M = set(_simpmap.MAP) | set(_simpdict.MAP)
hits = sorted({c for c in ENTRY if c in M})
print(u"帳文簡形（引證之形宜目驗）：%s" % u"".join(hits))
for c in hits:
    print(u"  %s U+%04X｜%s" % (c, ord(c), [x[:70] for x in ENTRY.split(chr(10)) if c in x][:3]))
