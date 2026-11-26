# -*- coding: utf-8 -*-
"""記帳：第 192 輪・源表／T 冊號／canon 矩陣成員集入專案記憶。

事實由 _work/hl192memchk.py 向正本、PDF、十四張驗收單、32 尺與 git 取證。
用法：python -X utf8 _work/mem192.py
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

## 第 192 輪（2026-11-26）・三盲側：源表、T 冊號、canon 矩陣成員集

**奉令**：「繼續 3」。三軸皆唯讀普查；正本與 PDF 未改、未重建。

### 一・三軸結果

| 軸 | 管轄與實測 | 判 |
| --- | --- | --- |
| 甲・全書源表 | **20 表／207 資料列**；欄數、空表頭、合計、非正當完全重列皆 0。首鍵重複 60 處屬案例矩陣／分類表；附錄唯一完全重列有兩個正文題詞同源 | 合 |
| 乙・T 冊號 | **16 枚／8 種**；一號一名、一名一號、冊名、總卷數皆 0 病。根有 T23n1442／1443 共用七十卷按合計；《城喻經》歸《中阿含經》 | 合 |
| 丙・canon 矩陣 | **11 組全合**：四波羅夷、十三僧殘、三十捨墮、九十單提兩分表聯集、十七僧殘、尼三十捨墮、109 不共單提兩矩陣聯集；缺號／越界／交疊皆 0 | 合 |

### 二、器與負測

`verify192.py` **16 合・0 不合**，十植負測：多一欄、合計 227→228、普通重列、逸管放行、
T22n1421／1425 互換、五分 30→31 卷、幽靈 T99n9999、十三僧殘 13→14、
九十單提後表 11→7、四波羅夷殺戒改名，逐一咬對軸且零旁及。

十四張累積驗收單 **312 目俱綠**：verify172 43・180 25・181 21・182 24・183 23・
184 32・185 31・186 19・187 15・188 15・189 22・190 14・191 12・192 16。
32 尺紅唯 `srccchk`（框架系，依前裁不碰）＋`hlgrid`（積輪 1）。

### 三・今量與債

正本仍 **6,850 行・904,568 B・sha `9b75695e7914`**；PDF 仍影印 `7a423c91b271`／螢幕 `290d044c9ef8`，
各 257 頁・408 書籤。**積輪 1** 不變，未重建；靶點呈裁案仍候裁，靶點欄未動；未推。

### 四・教訓

1. **重複不等於病**：案例矩陣同一案例跨多條、分類表同一所有權跨多列，都是正當重鍵；
   只有完全重列才查，且同源題詞允許多行。
2. **數字要認語境**：板塊標題「（15條）」是數量，不是第 15 條；先掩護 count label 再取條號。
3. **分表驗聯集，不驗互等**：九十單提兩塊合計 90、109 兩矩陣合計 109，彼此互補；
   拿一張分表當全集會假紅，拿兩分表互等也會假紅。
4. **多 T 號共用卷數按合計**：根有兩號合稱七十卷，不能拿 70 去和單書 50／20 比。
5. **負測要先自證植入生效**：本輪三植曾因合計迴圈清空、T 號計數取全行、四重只找單字而啞；
   修正後逐枚點名，才報綠。

"""

raw = io.open(P, "rb").read()
s = raw.decode("utf-8")
assert s.count(chr(13)) == 0 and u"## 第 192 輪" not in s, u"本輪已記或行尾異常"
s2 = s.rstrip() + ENTRY
assert s2.count(u"## 第 192 輪") == 1 and s2.count(chr(13)) == 0
bak = HP.bakpath(u"mem192", src=P)
io.open(bak, "wb").write(raw)
io.open(P, "wb").write(s2.encode("utf-8"))
rb = io.open(P, "rb").read()
assert rb == s2.encode("utf-8") and rb.decode("utf-8").count(chr(13)) == 0
print(u"192 入帳成｜%d→%d B・sha %s→%s" % (
    len(raw), len(rb), hashlib.sha256(raw).hexdigest()[:12], hashlib.sha256(rb).hexdigest()[:12]))
print(u"備份 %s" % bak)
M = set(_simpmap.MAP) | set(_simpdict.MAP)
hits = sorted({c for c in ENTRY if c in M})
print(u"帳文簡形（引證之形宜目驗）：%s" % u"".join(hits))
for c in hits:
    print(u"  %s U+%04X｜%s" % (c, ord(c), [x[:70] for x in ENTRY.split(chr(10)) if c in x][:3]))
