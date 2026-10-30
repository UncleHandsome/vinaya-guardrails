# -*- coding: utf-8 -*-
"""第 107 輪：附錄導言去工具路徑（讀者看不到 `_work/wufen.py`）。

產生器 `_work/gen_appendix.py` 已先改並重出草稿（diff 只此一句）；本刀同步書身，apxchk 驗漂移。
"""
import io
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, "_work"))
import hulan_path as HP

GO = u"--go" in sys.argv
NL = chr(13) + chr(10)
BOOK = HP.SRC
raw0 = io.open(BOOK, encoding="utf-8", newline=u"").read()
OLD = u"其文以彼典自證（見 `_work/wufen.py`），不與本表之四分律語料相混"
NEW = u"其文以彼典自證，不與本表之四分律語料相混"
assert raw0.count(OLD) == 1, u"錨 %d" % raw0.count(OLD)
raw = raw0.replace(OLD, NEW)
print(u"行 %d → %d｜B %d → %d" % (len(raw0.split(NL)), len(raw.split(NL)),
                                  len(raw0.encode()), len(raw.encode())))
if not GO:
    print(u"（乾跑：未寫檔）")
    sys.exit(0)
bk = HP.bakpath(u"107")
io.open(bk, "wb").write(raw0.encode("utf-8"))
io.open(BOOK, "wb").write(raw.encode("utf-8"))
assert io.open(BOOK, "rb").read().decode("utf-8") == raw
print(u"已入冊｜備份 %s｜回讀全等" % os.path.relpath(bk, HP.ROOT))
