# -*- coding: utf-8 -*-
"""尺（tocsync）——目錄覆蓋器：第 211 輪起，目錄之唯一法源為正文標題。

舊器按「含案例之節題」整塊重算，新稿案例分布 H3/H4/H5、章節升 H2、中間層多形，
舊算法一改即把新目抹成舊形（覆核模式已見 +59 行之漂移），不再是尺而是刀。
今改為呼叫 `hltoc211`：每次以正文重算目標文本，逐字比對現目；覆核模式只報差額，
`--go` 才備份寫入。如此本尺與 `toccensus`／`tocnum`／產器共用同一口徑。

用法：python -X utf8 _work/tocsync.py [--go] [--tag=...]
"""
import io
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
import hulan_path as HP  # noqa: E402
import hltoc211  # noqa: E402  單一法源：導入即算好 hltoc211.txt

raw, txt = hltoc211.raw, hltoc211.txt
diff = sum(1 for a, b in zip(raw.split("\r\n"), txt.split("\r\n")) if a != b)
print(u"覆蓋：現目 %d 行／正文重建 %d 行｜異行 %d（章 %d・節 %d・案例 %d）" % (
    len(hltoc211.L), len(txt.split("\r\n")), diff,
    hltoc211.n_ch, hltoc211.n_sec, hltoc211.n_case))
if txt == raw:
    print(u"覆核模式（未寫檔）：目錄已與正文同步")
elif u"--go" in sys.argv:
    tag = next((a.split(u"=", 1)[1] for a in sys.argv if a.startswith(u"--tag=")), "toc")
    bk = HP.bakpath(tag)
    with open(bk, "wb") as fh:
        fh.write(raw.encode("utf-8"))
    with open(HP.SRC, "wb") as fh:
        fh.write(txt.encode("utf-8"))
    assert io.open(HP.SRC, "rb").read().decode("utf-8") == txt, u"回讀不等"
    print(u"已寫檔｜備份 %s｜回讀全等" % os.path.basename(bk))
else:
    print(u"覆核模式（未寫檔）")
