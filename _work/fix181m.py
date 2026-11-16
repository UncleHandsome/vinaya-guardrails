# -*- coding: utf-8 -*-
"""第 181 輪・修刀九：沓婆一案新文之段長（hlannot ④）。

病：案7 之歸真把「真相大白後…」一句由 58 字擴至 294 字；此三行（第二輪・另一邊・真相大白後）
    相鄰無空行，pandoc 併為一段，合 476 漢字，逾書中 320 字之上限（尺之單位是印面段落，非源檔單行）。
治：於兩處語意轉折補空行——「另一邊」（同夥之尼）與「真相大白後」（檢問之果）各獨立成段。
    行尾之兩空格（硬斷標）隨之除（空行已分段，留之反成多餘），文字不動一字。
"""
import os as _hp_os
import sys as _hp_sys

_ROOT = _hp_os.path.dirname(_hp_os.path.dirname(_hp_os.path.abspath(__file__)))
_hp_sys.path.insert(0, _ROOT)
_hp_sys.path.insert(1, _hp_os.path.join(_ROOT, "_work"))
import hulan_path as HP
import io
import os
import sys
import hashlib

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
GO = u"--go" in sys.argv
NL = u"\r\n"
BLK = NL + NL

raw = io.open(HP.SRC, "rb").read()
txt = raw.decode("utf-8-sig")

SP = u"  " + NL
CUTS = [
    (u"段界一・『另一邊』獨立成段",
     SP + u"  另一邊，同夥的慈比丘尼",
     NL + u"  另一邊，同夥的慈比丘尼"),
    (u"段界二・『真相大白後』獨立成段",
     SP + u"  真相大白後，慈比丘尼被全體僧團",
     NL + u"  真相大白後，慈比丘尼被全體僧團"),
]

bad = 0
for tag, a, _b in CUTS:
    n = txt.count(a)
    if n != 1:
        bad += 1
    print(u"【%s】命中 %d" % (tag, n))
print(u"判｜刀 %d 事・不中 %d" % (len(CUTS), bad))
assert bad == 0, u"有刀不中，未寫檔"

if not GO:
    print(u"（試跑，未寫檔）")
    sys.exit(0)

bk = HP.bakpath(u"r181m")
io.open(bk, "wb").write(raw)
for tag, a, b in CUTS:
    txt = txt.replace(a, b, 1)

L2 = txt.split(NL)
assert txt.count(u"\r") == len(L2) - 1 == txt.count(u"\n"), u"CRLF 自證失敗"
body = txt.encode("utf-8")
if raw.startswith(b"\xef\xbb\xbf"):
    body = b"\xef\xbb\xbf" + body
io.open(HP.SRC, "wb").write(body)
assert io.open(HP.SRC, "rb").read() == body, u"回讀不合"
print(u"【書】%d 行｜%d B｜sha %s｜備檔 %s" % (
    len(L2), len(body), hashlib.sha256(body).hexdigest()[:12], os.path.basename(bk)))
