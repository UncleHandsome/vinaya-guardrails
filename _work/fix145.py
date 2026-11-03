# -*- coding: utf-8 -*-
"""第 145 輪・書刀五：平「本書自誇」類之實病（優先性・完備性・史上之最）。

口徑（scicbk 之教）：只判**關於本書自身**之優先／完備宣稱——同句需有主詞之指（本書・我們）與
     優先／完備之標（首次・完整還原・人類歷史上最早・法制史上最精密）。成語修辭（空前絕後）、
     信仰性結語（最後之諾亞方舟）、內心之語（前所未有的謙卑）不在此類——強判即假紅。
"""
import io
import os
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
    (u"K1・首次與完整",
     u"不僅首次將漢傳《四分律》的二百五十條比丘戒、三百四十八條比丘尼戒，完整還原為立體的「城郭宮殿防禦模型」"
     u"；更跨越歷史公案，從阿難的遺言爭端、歷代三大律祖的發微，一路延伸至當代泰國森林派的見證，"
     u"以及二十一世紀認知神經科學與行為經濟學的最新映射。",
     u"把漢傳《四分律》的二百五十條比丘戒、三百四十八條比丘尼戒，逐一還原為立體的「城郭宮殿防禦模型」"
     u"；更跨越歷史公案，從阿難的遺言爭端、歷代三大律祖的發微，一路延伸至當代泰國森林派的見證，"
     u"以及二十一世紀認知神經科學與行為經濟學可相參照之說法。"),
    (u"K2・完整還原", u"為您完整還原這座由外圍護城河", u"為您層層剖開這座由外圍護城河"),
    (u"K3・五重之歸屬",
     u"留下了著名的『城郭宮殿之喻』（此四字的喻名出後人之撮舉）。這座由佛陀親手督造的修道城堡，"
     u"從最外圍的斥候巡邏線，一直到國王最深邃的寢宮，共有五道嚴密嵌套的防禦同心圓。",
     u"留下了著名的『城郭宮殿之喻』（此四字的喻名出後人之撮舉）。這座由佛陀親手督造的修道城堡，"
     u"從最外圍的斥候巡邏線，一直到國王最深邃的寢宮，共有五道嚴密嵌套的防禦同心圓"
     u"——同心圓之五重乃本書之排設，非祖師之舊科，三層之別說詳第十八章。"),
    (u"K4・人類史上最早", u"見證人類歷史上最早、最勇敢的**女性獨立自治法治共同體**",
     u"見證佛教史上最早的**女性獨立自治法治共同體**"),
    (u"K5・法制史上最精密", u"我們讀到的是人類法制史上最精密的一套「客舍借宿產權與交接協議」",
     u"我們讀到的是本書所見律中最縝密的一套「客舍借宿產權與交接協議」"),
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
print(u"殘標｜『首次』%d・『完整還原』%d・『人類歷史上最早』%d・『法制史上最精密』%d" % (
    txt.count(u"首次"), txt.count(u"完整還原"), txt.count(u"人類歷史上最早"), txt.count(u"法制史上最精密")))
if bad:
    print(u"校目｜病：%s，停刀" % bad)
    sys.exit(1)
print(u"校目｜俱中%s" % (u"（乾跑）" if u"--go" not in sys.argv else u""))
if u"--go" in sys.argv:
    t2 = txt
    for _w, a, b in CUTS:
        t2 = t2.replace(a, b, 1)
    left = [k for k in (u"首次將", u"完整還原", u"人類法制史上最精密") if k in t2]
    assert not left, u"未平：%s" % left
    out = t2.replace("\n", "\r\n").encode("utf-8")
    io.open(HP.bakpath(u"r145"), "wb").write(raw)
    io.open(HP.SRC, "wb").write(out)
    assert io.open(HP.SRC, "rb").read() == out, u"復讀不合"
    print(u"落刀｜行 %d→%d・位元組 %d→%d" % (raw.count(b"\r\n") + 1, out.count(b"\r\n") + 1, len(raw), len(out)))
