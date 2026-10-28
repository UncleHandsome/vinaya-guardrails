# -*- coding: utf-8 -*-
"""第 86 輪・外路第三十四報之真病（其『1 0 9』頁眉已四度證偽：p163–183 之眉帶實為章題全題）：
   甲、『手摶』三處（目錄條・矩陣圖・案例題）與『（摶，第79條）』一處——語料作『手搏』（7 見）而無『手摶』；
       條文與附錄已作『搏』，唯書自己之題與圖仍作『摶』。歸『搏』（眾學法之『大摶飯食』不動，彼是語料原形）。
   乙、第十一章案例九：題與律制引文俱『七種』，其下唯舉五目（末二名合為一目、『呵不止』一名未釋）——
       於導語補一語交代，免讀者對不上數。
   丙、第五章『人踩空了怎麼辦？……先讓他出去』——犯波羅夷與捨戒還家有別（犯則斷頭、捨戒則可再受），
       原句易被讀成『犯了再還俗仍可重受』；補『趁未犯』三字以正其界。
"""
import hashlib
import io
import os
import sys
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
import hulan_path as HP                                        # noqa: E402

GO = u"--go" in sys.argv
raw = io.open(HP.SRC, encoding="utf-8", newline="").read()
L = raw.split(u"\r\n")
sha0 = hashlib.sha256(raw.encode("utf-8")).hexdigest()[:12]
errs = []


def one(pred, what):
    got = [i for i, s in enumerate(L) if pred(s)]
    if len(got) != 1:
        errs.append(u"%s 命中 %d（宜 1）" % (what, len(got)))
        return None
    return got[0]


# 甲
n_a = 0
for k, s in enumerate(L):
    if u"手摶" in s:
        n_a += s.count(u"手摶")
        L[k] = s.replace(u"手摶", u"手搏")
print(u"甲｜手摶→手搏 %d 處" % n_a)
i = one(lambda s: u"（摶，第79條）" in s, u"甲之夾注")
if i is not None:
    L[i] = L[i].replace(u"（摶，第79條）", u"（搏，第79條）")

# 乙
i = one(lambda s: u"精確抽象為**七種典型錯誤模型**：" in s, u"乙之導語")
if i is not None:
    L[i] = L[i].replace(
        u"精確抽象為**七種典型錯誤模型**：",
        u"精確抽象為**七種典型錯誤模型**（下舉五目：末二名『法相似別眾』與『法相似和合』合為一目；"
        u"其第七『呵不止』，律文列名而未詳其相，本書存名不釋）：")

# 丙
i = one(lambda s: u"人踩空了怎麼辦？律藏給的答案出乎意料地現代：**先讓他出去。**" in s, u"丙之句")
if i is not None:
    L[i] = L[i].replace(
        u"人踩空了怎麼辦？律藏給的答案出乎意料地現代：**先讓他出去。**",
        u"人自知守不住、將要踩空時怎麼辦？律藏給的答案出乎意料地現代：**趁未犯，先讓他出去。**")

if errs:
    for e in errs:
        print(u"✗ " + e)
    sys.exit(1)
print(u"行數 %d → %d" % (len(raw.split(u"\r\n")), len(L)))
if not GO:
    print(u"（乾跑：加 --go 始寫檔）")
    sys.exit(0)
BK = HP.bakpath(u"86a")
io.open(BK, "wb").write(raw.encode("utf-8"))
out = u"\r\n".join(L)
for k in range(3):
    try:
        io.open(HP.SRC, "wb").write(out.encode("utf-8"))
        break
    except OSError as e:
        print(u"  寫檔重試 %d：%s" % (k + 1, e))
        time.sleep(2)
chk = io.open(HP.SRC, "rb").read().decode("utf-8")
print(u"已寫檔｜sha %s→%s｜回讀%s｜備份 %s" % (
    sha0, hashlib.sha256(chk.encode("utf-8")).hexdigest()[:12],
    u"全等" if chk == out else u"不等!", os.path.relpath(BK, ROOT)))
