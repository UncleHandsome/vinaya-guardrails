# -*- coding: utf-8 -*-
"""第 181 輪・修刀十：沓婆一案段界之補正（hlannot ④）。

前刀（修刀九）之失：錨取「兩空格＋換行」，替換卻只回填一個換行——硬斷標是去了，
空行並未生出，故印面段落仍為 476 字。尺（`hlpara.blocks`）当场紅，未蒙混。
今刀：於「另一邊」「真相大白後」兩處以真空行分段（NL+NL），文不動一字。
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

CUTS = [
    (u"段界一・『另一邊』前生空行",
     NL + u"  另一邊，同夥的慈比丘尼",
     BLK + u"  另一邊，同夥的慈比丘尼"),
    (u"段界二・『真相大白後』前生空行",
     NL + u"  真相大白後，慈比丘尼被全體僧團",
     BLK + u"  真相大白後，慈比丘尼被全體僧團"),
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

bk = HP.bakpath(u"r181m2")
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
BL = L2
apx = hlpara.apx_of(BL)
ov = [(c, n) for c, n in hlpara.census(BL, apx) if c > 320 and u"十一條如次" not in BL[n - 1]]
print(u"覆量｜正文印面段落 %d・逾 320 字（除連綴豁免）%d 段" % (
    len(hlpara.census(BL, apx)), len(ov)))
for c, n in ov:
    print(u"  長 L%-5d %d字" % (n, c))
assert not ov, u"段長仍未合，須再分段"
