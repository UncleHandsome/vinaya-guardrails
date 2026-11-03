# -*- coding: utf-8 -*-
"""第 143 輪記帳：凡例『科學之語』・題記與自撰登記・平四處科學斷語（長帳補一節・索引更新）。"""
import hashlib
import io
import os
import sys

sys.path.insert(0, u"_work")
sys.path.insert(0, u".")
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
import hulan_path as HP
import _simpmap as SM
import _simpdict as SD

MAP = dict(SD.MAP)
MAP.update(SM.MAP)
raw = io.open(HP.SRC, "rb").read()
SHA = hashlib.sha256(raw).hexdigest()[:12]
NL = u"{:,}".format(raw.count(b"\r\n") + 1)
NB = u"{:,}".format(len(raw))
print(u"產物實量｜正本 %s 行・%s B・sha %s" % (NL, NB, SHA))

D = os.path.expanduser(u"~/.qoder/projects/C--Users-lionc-OneDrive-----------------/memory")
LED = os.path.join(D, u"project-hulan-book-cases.md")
IDX = os.path.join(D, u"MEMORY.md")

ADD = u"""## 第 143 輪（2026-11-03・收修訂版第三批：詮釋守分寸）

- **令**：『繼續』（第 142 輪帳內餘債之『證據一覽』與『自撰文句一覽』兩款）。
- **量靶先行**：全書『研究顯示』『實驗證明』『統計顯示』俱 **0 見**（不引數據屬實）；而多巴胺 17・前額葉 18・
  演化心理學 2・公地悲劇 3・千分之一秒 6・褪黑 1 見——**類比之語成羣而向無一約**，故立約不逐句改寫
  （逐句動文風即越『結構區須明令』之界）。
- **刀一（凡例）**：新第 6 條『（科學之語）』——此類語是**本書所設之框架與類比**，不是文獻之引證；
  全書不引研究、不報數據，讀者當以**假說**待之；其可取處在能否指出作案條件，不在聽起來是否「科學」；
  把戒律還原為心理機制亦非本書立場。
- **刀二（附錄）**：新增『## 附・本書題記與自撰之登記』——署名題詞 **12** 條（各記其核證之層：
  撮意／未及逐覆／附冊號可檢索／本律所出）＋正文自稱自撰之辭 **7** 條（本書設喻・今譯其意・括其大意非逐字・
  撮譯大旨・據喻意作今語）。算在新器 `_work/hlregister.py`（只登書中已有自稱者，不另立新說），
  接線在 `gen_appendix.py`→`append_appendix --refresh`：**筆仍落在產生器**，apxchk 漂移檢随閉。
- **自犯而自查（本輪之教）**：約甫落刀，覆讀全書即逮四句與之**正面相衝**——
  L5821『以實驗數據……無可辯駁的科學註腳』・L5890『最新研究成果……全面證實』・
  L5758『向全人類證實……精準無比、銳不可當』・L6026『……生物學與心理學鐵則』。四句俱平（刀四〜七）。
  **立約者必先平其反面**，否則新約即成第二樁『半實半虛之宣稱』（133 輪舊例）。
- **器之小教**：產生器之錨以整串字面值寫死，一次「・→·」之字形清理便使錨命中 0——**錨須自檔中取形**
  （`for l in g.splitlines(): if l.startswith(u"# 終筆（第 89 輪")`），不從記憶重打。
- **尺**：`hlbattery` 29 綠・`hlgrid` 紅於『陳印鑑』（**積輪 3**：141・142・143 未出冊）。
  pentachk 卯目之『凡例稱部』宣稱區随新條 5→6，自報俱合。
- **量**：正本 **%s 行・%s B・sha `%s`**（附錄 431→460 行，登記表 +29）。
- **餘債**：①八敬法單章（結構區，須明令；內容已達）；②尼末三篇歷條（本地無 T22n1431，不抄他人逐字，
  已由附錄如實說明）；③南山三大部之文（業疏五義・戒體三宗）——自限照舊；④正則字串未加 r 前綴之
  escape 警告（PY3.12 起現形）散在數支舊器，宜另輪統一（今日只知，未動）；⑤書中其餘「證實／鐵則」類弱語（如 L2461
  『社會學早已證實』）屬同類，本轮只平與新約正面相衝者，餘俟逐案。
""" % (NL, NB, SHA)

CUTS = [
    (IDX, u"**第 142 輪止：6,630 行・838,879 B・sha `48493fced1d6`",
     u"**第 143 輪止：%s 行・%s B・sha `%s`" % (NL, NB, SHA)),
    (IDX, u"・29 尺綠・積輪 2（141・142 未出冊，hlgrid 陳印鑑）",
     u"・29 尺綠・積輪 3（141–143 未出冊，hlgrid 陳印鑑）"),
    (IDX, u"第二批三刀（富羅那八事・七百集法鏡像・附錄考釋）入冊・",
     u"第二批三刀（富羅那八事・七百集法鏡像・附錄考釋）＋第三批七刀（凡例『科學之語』・題記與自撰登記・平四處科學斷語）入冊・"),
    (IDX, u"・142 立『「查無」之宣稱須以一行 count() 自證（本輪兩筆假否定由此攔下）』",
     u"・143 立『**立約者必先平其反面**：新約一落，即覆讀全書找與之相衝之舊語（本輪逮四句）」與"
     u"『他檔之錨須自檔中取形，不以記憶重打（字形一清即命中 0）』"
     u"・142 立『「查無」之宣稱須以一行 count() 自證（本輪兩筆假否定由此攔下）』"),
    (IDX, u"歷戒明細俱在檔內（116 節）。", u"歷戒明細俱在檔內（117 節）。"),
]

t1 = io.open(LED, encoding="utf-8").read()
t2 = io.open(IDX, encoding="utf-8").read()
assert u"第 143 輪（2026-11-03" not in t1, u"帳已記過"
picked = sorted({c for c in (ADD + u"".join(b for _f, _a, b in CUTS)) if c in MAP})
ADD = u"".join(MAP[c] if c in MAP else c for c in ADD)
CUTS = [(f, a, u"".join(MAP[c] if c in MAP else c for c in b)) for f, a, b in CUTS]
print(u"歸簡換形｜%s" % (u"、".join(u"%s→%s" % (c, MAP[c]) for c in picked) or u"無需"))
rest = sorted({c for c in (ADD + u"".join(b for _f, _a, b in CUTS)) if c in MAP})
bad = []
print(u"字形｜簡形 %d 枚：%s" % (len(rest), u"".join(rest) or u"無"))
if rest:
    bad.append((u"簡形", u"".join(rest)))
for f, a, b in CUTS:
    t = t1 if f == LED else t2
    if t.count(a) != 1:
        bad.append((os.path.basename(f), t.count(a), a[:16]))
    print(u"錨｜%-22s｜命中 %d｜%s" % (os.path.basename(f), t.count(a), a[:22]))
if bad:
    print(u"停刀｜%s" % bad)
    sys.exit(1)
print(u"校目｜俱中%s" % (u"（乾跑）" if u"--go" not in sys.argv else u""))
if u"--go" in sys.argv:
    io.open(LED, "w", encoding="utf-8", newline="\n").write(t1.rstrip("\n") + "\n\n" + ADD)
    for _f, a, b in CUTS:
        t2 = t2.replace(a, b, 1)
    io.open(IDX, "w", encoding="utf-8", newline="\n").write(t2)
    r2 = io.open(IDX, encoding="utf-8").read()
    i0 = r2.find(u"第 143 輪止")
    print(u"覆讀｜%s" % r2[i0:i0 + 92])
