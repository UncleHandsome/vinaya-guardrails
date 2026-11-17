# -*- coding: utf-8 -*-
"""第 182 輪・修刀甲二：案例十六新文之段界（hlannot ④）。

病：②之兩刀把「案發現場」一拍擴到 393 字（標籤行＋三句散文相鄰無空行，pandoc 併為一段）。
治：於「然而」（寬與嚴之轉折）與「剃髮前」（程序三事之目）各補真空行——單位是印面段落，
    故刀末仍以 `hlpara.census` 量產物覆核，不只看命中數（181 輪段病兩犯之戒）。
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
    (u"段界一・『然而』前生空行", NL + u"  然而，佛陀在放寬地域限制", BLK + u"  然而，佛陀在放寬地域限制"),
    (u"段界二・『剃髮前』前生空行", NL + u"  剃髮前「", BLK + u"  剃髮前「"),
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

bk = HP.bakpath(u"r182a2")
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

import hlpara
apx0 = hlpara.apx_of(L2)
cen = hlpara.census(L2, apx0)
ov = [(c, n) for c, n in cen if c > 320 and u"十一條如次" not in L2[n - 1]]
print(u"覆量｜印面段落 %d・逾 320 字（除連綴豁免）%d 段" % (len(cen), len(ov)))
for c, n in ov:
    print(u"  長 L%-5d %d字｜%s" % (n, c, L2[n - 1][:44]))
assert not ov, u"段長仍未合，須再分段"
