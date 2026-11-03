# -*- coding: utf-8 -*-
"""第 144 輪記帳：立第 31 尺 scicbk・平五句（長帳補一節・索引更新）。"""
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

ADD = u"""## 第 144 輪（2026-11-03・立第 31 尺 scicbk：科學斷語之約有守）

- **令**：『繼續』（第 143 輪帳內餘債『書中其餘同類弱語』一款）。
- **立尺前先數靶**：以「學科名 × 為證之動詞」同句共見為式，初版管轄過寬（裸形『認知』『神經』、動詞『全面』『顯示』）
  逮 11 句——其 6 屬**偽陽**（「神經衰弱」「全面繳械」「宿舍室友心理學之全面洗禮」之類修辭）。
  收緊為嚴格學科名（社會學・心理學・行為科學・行為經濟學・神經科學・神經學・腦科學・認知科學・統計學・生物學・科學）
  × 為證動詞（證實・證明・驗證・印證・表明・註腳・鐵則・無可辯駁・精準無比・銳不可當・研究成果），
  今 7 句（帶自限 2・待判 5）。**尺之單位須與被量者同域**（61 輪舊例在此重驗）。
- **尺**：`_work/scicbk.py`（第 31 尺・入 `hlbattery` 之 RULERS）。判：每一命中須帶**自限之稱**
  （假說・類比・框架・參照・通說・同調・不必執實・迭經質疑・讀作・兩造的對照・本書所設・科學之語），
  或在 LEDGER 帳中逐條記由；未帶而未入帳者紅並點名。自限之判取**全行**（同行之「按」屬貼身），
  命中之判取**同句**（跨句不認）——两口徑相反相成，俱寫入頭注。帳另有『帳目陳腐』之檢。
  負測植 2 桩：無據者須逮・帶自限者須放（今俱合）。
- **刀五**：節題「四、 現代行為科學的**印證**」→「**參照**」（H3 與目錄項各一，目錄由 `tocsync --go` 重建，不手抄）；
  L2461『社會學早已證實』→「社會學早有同調之說……此類說法本書讀作參照，不讀作律證」；
  L2770『現代神經學證明：』→「現代神經學之通說如此：」；
  L5836『在現代行為經濟學的聚光燈下，驗證了……永恆價值』→「在現代行為經濟學的說法旁取相參照，看見……至今仍然可用」。
- **教**：①**立約而無尺，約即空文**——凡例一條新約落冊，須同輪問「此職誰守」，無守則立尺（143 立約、144 立尺，隔輪始閉，宜同輪）；
  ②**改名須歸產生器**：節題一改，目錄即滯，`tocsync --go` 一行閉之（手改目錄行＝兩抄）。
- **尺況**：`hlbattery` **31 尺**・30 綠・`hlgrid` 紅於『陳印鑑』（**積輪 4**：141–144 未出冊）。
- **量**：正本 **%s 行・%s B・sha `%s`**。
- **債**：①escape 警告（正則未加 r 前綴，PY3.12 起現形）散在 `gen_appendix`／`refchk` 等舊器，宜專輪清；
  ②L54『認知神經科學與行為經濟學的最新映射』——其句有學科名而無為證動詞，故不在此尺管内，屬敘事之誇饰，
  可俟「字句歸实」專掃；③八敬法單章（結構須明令）；④尼末三篇與南山三大部之文（不可核，不抄）。
""" % (NL, NB, SHA)

CUTS = [
    (IDX, u"**第 143 輪止：6,661 行・842,513 B・sha `3facf47a037d`",
     u"**第 144 輪止：%s 行・%s B・sha `%s`" % (NL, NB, SHA)),
    (IDX, u"・29 尺綠・積輪 3（141–143 未出冊，hlgrid 陳印鑑）",
     u"・31 尺群（30 綠）・積輪 4（141–144 未出冊，hlgrid 陳印鑑）"),
    (IDX, u"pairchk 第 30 尺（尼・比『同甲部第N條』之條號對應",
     u"scicbk 第 31 尺（凡例『科學之語』之約的守者：嚴格學科名×為證動詞同句共見者，須帶自限之稱或入帳；自限判於全行、命中判於同句，負測兩桩）、pairchk 第 30 尺（尼・比『同甲部第N條』之條號對應"),
    (IDX, u"・143 立『**立約者必先平其反面**",
     u"・144 立『**立約而無尺，約即空文**：新約落冊之同輪須問此職誰守、無守则立尺』與『改名須歸產生器（節題一改，tocsync 一行閉之，手改目錄即兩抄）』"
     u"・143 立『**立約者必先平其反面**"),
    (IDX, u"歷戒明細俱在檔內（117 節）。", u"歷戒明細俱在檔內（118 節）。"),
]

t1 = io.open(LED, encoding="utf-8").read()
t2 = io.open(IDX, encoding="utf-8").read()
assert u"第 144 輪（2026-11-03" not in t1, u"帳已記過"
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
    print(u"錨｜%-22s｜命中 %d｜%s" % (os.path.basename(f), t.count(a), a[:20]))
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
    i0 = r2.find(u"第 144 輪止")
    print(u"覆讀｜%s" % r2[i0:i0 + 96])
