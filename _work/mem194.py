# -*- coding: utf-8 -*-
"""記帳：第 194 輪・外路報告查證與修正入 project-hulan-book-cases.md。

事實由 _work/hl194memchk.py 向正本、附錄、PDF、十五張驗收單、32 尺與 git 取證。
用法：python -X utf8 _work/mem194.py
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

## 第 194 輪（2026-11-28）・外路報告查證：義理、分類、索引、附錄與 meta-note

**令**：外路長評。先按現行正本逐條量測，再分真病／偽病灶／已自辨／結構提案；不照報告盲改。

### 一・真病與修正

* **急施衣**：報告稱「全無遞減」是誤讀。《四分律》卷十明寫自恣前十日至一日逐日遞減，
  自恣後不受迦絺那衣一月、受者五月。書只補明「自恣前／衣時接續」兩段，未刪正確倒數。
* **根本靶點**：凡例新增【防禦靶點之讀】，明定它是行為機理回溯比對，不是罪級改判；
  九處法律距離過遠的標籤改為僧殘／單提／信施／照護／親屬同意等具體範圍。
* **尼172**：刪「命令閉嘴」「當街踐踏」，改為重制允許先求聽後問，問題在提問姿態與場合。
* **一歲／別住**：補明一歲是前次任事間隔；別住有 Parivāsa 與責令分居兩義。
* **波羅夷**：兩處「開除僧籍」改回「不共住」。
* **蒜戒**：不搬條，改案例題與總結為「欲望邊界」，明說第70條是無厭／知足對照，非性欲或藥性。
* **第八章圖**：移除屬於第九章板塊四的濾水囊／覆苫，圖改三重構；生態一句移入第九章結語。
* **索引同步**：吃肉→要食；第七章案例七補跋難陀；第九章案例六補覆瘡衣細軟與「我有患」。
* **初制重制**：產生器補回十組源文配對，43→53；第21條條文歸初制並另標重制；
  導言「凡四條」改「凡五案九條」。
* **meta-note／錯字**：刪 `.py` 路徑、外路爭辯、舊按／今補等作業語；修斷子絕絕、推杯換藥；
  對照表篇名改「單提（波逸提）」。現行正本未再出現報告所指異體字。

### 二、偽病灶與不辦

* 五重陣地的跳號、雙翼與第五重內部職司，書本已有【另辨一名】自辨；屬模型命名，不重構。
* 板塊五雜項、案例縫合與移蒜戒屬結構提案，依兩冊不合併之前裁不辦；只修框架誤導。
* 附錄不再冒稱窮盡所有重制，改為「已識別而可明確配對者全數列出」；53 組全部可定位。

### 三、今量與尺

正本 **6,862 行・907,787 B・sha `4fbcf60c762f`**｜21 章・129 案｜附錄 **L6236／627 行**｜
印面段落 **2,645**・逾 320 字 0｜靶點欄 134 格未動。
`verify193.py` **11 合**；十五張累積驗收單 **322 目俱綠**；32 尺紅唯 `srccchk`＋`hlgrid`。
兩式 PDF 未重建，**積輪 1**；`hlgrid` 紅即產物舊於正本，非書病。未推。

### 四、器之教

1. **行號會漂移**：本輪四支舊尺因插入而假紅，改用案件短語／鏡題／引文內容回錨，負測不再自崩。
2. **負測不可刪定位錨**：植入須保留同行穩定語，否則子進程在判式前就中止，紅數 0 不是綠。
3. **生成物與生成器同改**：53 組補配只寫在 `chongzhi.py`，附錄一律 refresh，未手改生成表。
4. **報告之真病先量後收**：急施衣與浬字兩項偽病灶即由原文回切／全文計數駁回。

"""

raw = io.open(P, "rb").read()
s = raw.decode("utf-8")
assert s.count(chr(13)) == 0 and u"## 第 194 輪" not in s, u"本輪已記或行尾異常"
s2 = s.rstrip() + ENTRY
assert s2.count(u"## 第 194 輪") == 1 and s2.count(chr(13)) == 0
bak = HP.bakpath(u"mem194", src=P)
io.open(bak, "wb").write(raw)
io.open(P, "wb").write(s2.encode("utf-8"))
rb = io.open(P, "rb").read()
assert rb == s2.encode("utf-8") and rb.decode("utf-8").count(chr(13)) == 0
print(u"194 入帳成｜%d→%d B・sha %s→%s" % (
    len(raw), len(rb), hashlib.sha256(raw).hexdigest()[:12], hashlib.sha256(rb).hexdigest()[:12]))
print(u"備份 %s" % bak)
M = set(_simpmap.MAP) | set(_simpdict.MAP)
hits = sorted({c for c in ENTRY if c in M})
print(u"帳文簡形（引證之形宜目驗）：%s" % u"".join(hits))
for c in hits:
    print(u"  %s U+%04X｜%s" % (c, ord(c), [x[:70] for x in ENTRY.split(chr(10)) if c in x][:3]))
