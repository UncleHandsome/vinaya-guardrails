# -*- coding: utf-8 -*-
"""記帳：第 195 輪・廣義編輯元語言殘留硬尺入 project-hulan-book-cases.md。

事實由 _work/hl195memchk.py 向正本、metachk、十五單、33 尺、PDF 與 git 取證。
用法：python -X utf8 _work/mem195.py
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

## 第 195 輪（2026-11-28）・廣義編輯元語言殘留硬尺

**令**：「繼續」。補第 194 輪精確黑名單之外的通用硬尺，防路徑、輪次報告、舊補、草稿與工具流程語復發。

### 一、普查與修正

廣義候選 35 枚，逐枚分流後真殘留僅附錄一處「驗收器」；其餘為心理模型、演算法、第一輪辯論、
開緣增補、物品歸位等正常語，不因關鍵詞命中而刪。附錄改「不合者由校核逐處點名」。
另收斂四處閱讀層元語言：圖今補→圖中最下列、完美歸位→完整照應、歸位的深遠意義→直接題述、
第47／59條的歸位→照應。條文、律義、分類結構與靶點欄未動。

### 二、硬尺

新增 `metachk.py` 並入 `hlbattery`，33 尺自此包含：
路徑／腳本名、輪次與外路報告、舊按今補、草稿待補、工具流程、AI／報告六域。
引文、圍欄、正常評論詞豁免；當前命中 0，七植負測＋四豁免 **11／11 合**，故零命中不是啞尺。

### 三、今量與尺

正本 **6,862 行・907,766 B・sha `a7aa6e9330a1`**｜21 章・129 案｜附錄 **L6236／627 行**｜
印面段落 **2,645**・逾 320 字 0。`apxchk` 同齡；十五單 **322 目俱綠**；
33 尺紅唯 `srccchk`＋`hlgrid`。PDF 未重建，**積輪 1**；未推，靶點呈裁案仍候裁。

### 四、教

1. **廣義詞不能硬刪**：模型、演算法、第一輪、增補、歸位皆有正常法律／心理／敘事義；
   硬尺只收帶編輯流程語境的窄式。
2. **零命中須自證**：以七植逐類證明能紅，四例證明引文／圍欄／敘事輪次／正常模型能放。
3. **黑名單會長出新形**：第 194 輪只封 `.py／外路第六批／舊按`，本輪補成路徑、輪次、舊補、草稿、工具六域。
4. **負測要唯一**：`（雜犍度）` 全書先現別處，改帶粗體邊界的唯一串，才不會植錯行。

"""

raw = io.open(P, "rb").read()
s = raw.decode("utf-8")
assert s.count(chr(13)) == 0 and u"## 第 195 輪" not in s, u"本輪已記或行尾異常"
s2 = s.rstrip() + ENTRY
assert s2.count(u"## 第 195 輪") == 1 and s2.count(chr(13)) == 0
bak = HP.bakpath(u"mem195", src=P)
io.open(bak, "wb").write(raw)
io.open(P, "wb").write(s2.encode("utf-8"))
rb = io.open(P, "rb").read()
assert rb == s2.encode("utf-8") and rb.decode("utf-8").count(chr(13)) == 0
print(u"195 入帳成｜%d→%d B・sha %s→%s" % (
    len(raw), len(rb), hashlib.sha256(raw).hexdigest()[:12], hashlib.sha256(rb).hexdigest()[:12]))
print(u"備份 %s" % bak)
M = set(_simpmap.MAP) | set(_simpdict.MAP)
hits = sorted({c for c in ENTRY if c in M})
print(u"帳文簡形（引證之形宜目驗）：%s" % u"".join(hits))
for c in hits:
    print(u"  %s U+%04X｜%s" % (c, ord(c), [x[:70] for x in ENTRY.split(chr(10)) if c in x][:3]))
