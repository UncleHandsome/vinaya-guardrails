# -*- coding: utf-8 -*-
"""第 144 輪・刀一〜四：平『以現代學科為律作證』之五句（新尺 scicbk 之管轄下）。

尺先立而後校尺：scicbk 初版之管轄過寬（『全面』『顯示』『認知／神經』裸形）逮 11 句，其 6 屬偽陽
（「神經衰弱」「全面繳械」之類修辭）——收緊為「嚴格學科名 × 為證之動詞」，今 7 句（自限 2・待判 5），
負測植 2 句：無據者逮・帶自限者放。偽陽之災小於漏網，但**尺之單位須與被量者同域**（61 輪舊例）。
目錄項 L115 與節題 L936 同改，目錄由 tocsync 重建（筆不兩抄）。
"""
import io
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, "_work"))
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
import hulan_path as HP
import _simpmap as SM
import _simpdict as SD

MAP = dict(SD.MAP)
MAP.update(SM.MAP)

CUTS = [
    (u"K1・節題之印證", u"### 四、 現代行為科學的印證：「破窗效應」與「微小習氣滾雪球」",
     u"### 四、 現代行為科學的參照：「破窗效應」與「微小習氣滾雪球」"),
    (u"K2・社會學證實",
     u"社會學早已證實，「共同進餐」是建立小團體特權與排他性情感的最強儀式。",
     u"社會學早有同調之說，謂「共同進餐」是建立小團體特權與排他性情感的最強儀式（凡例『科學之語』條：此類說法本書讀作參照，不讀作律證）。"),
    (u"K3・神經學證明", u"現代神經學證明：酒精進入人體後",
     u"現代神經學之通說如此：酒精進入人體後"),
    (u"K4・行為經濟學驗證",
     u"並在現代行為經濟學的聚光燈下，驗證了這套情境行為工程學的永恆價值",
     u"並在現代行為經濟學的說法旁取相參照，看見這套情境行為工程學至今仍然可用"),
]

raw = io.open(HP.SRC, "rb").read()
txt = raw.decode("utf-8-sig").replace("\r\n", "\n")
bad = []
for who, a, b in CUTS:
    n = txt.count(a)
    print(u"%-16s｜錨命中 %d｜段長 %d→%d" % (who, n, len(a), len(b)))
    if n != 1:
        bad.append((who, n))
NEW = u"".join(b for _w, _a, b in CUTS)
dots = NEW.count(u"\u30fb")
simp = sorted({c for c in NEW if c in MAP})
print(u"禁形｜U+30FB %d・簡形 %d 枚：%s" % (dots, len(simp), u"".join(simp) or u"無"))
if dots or simp:
    bad.append((u"字形", u"%d/%d" % (dots, len(simp))))
print(u"殘印｜『印證』%d 見（其旁無學科名者不在此尺）" % sum(1 for s in txt.split("\n") if u"印證" in s))
if bad:
    print(u"校目｜病：%s，停刀" % bad)
    sys.exit(1)
print(u"校目｜俱中%s" % (u"（乾跑）" if u"--go" not in sys.argv else u""))
if u"--go" in sys.argv:
    t2 = txt
    for _w, a, b in CUTS:
        t2 = t2.replace(a, b, 1)
    out = t2.replace("\n", "\r\n").encode("utf-8")
    io.open(HP.bakpath(u"r144"), "wb").write(raw)
    io.open(HP.SRC, "wb").write(out)
    assert io.open(HP.SRC, "rb").read() == out, u"復讀不合"
    print(u"落刀｜行 %d→%d・位元組 %d→%d" % (raw.count(b"\r\n") + 1, out.count(b"\r\n") + 1, len(raw), len(out)))
