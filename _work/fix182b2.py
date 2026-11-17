# -*- coding: utf-8 -*-
"""第 182 輪・修刀乙二：質多羅之證果無據（本地律文但稱『信樂檀越』）＋段界。

一・病：『質多羅居士是已證聖果的在家大士』——本地《四分律》十五見『質多羅』，無一處與果位之語連寫；
    律之自述唯羯磨文一句「信樂檀越，常好布施供給眾僧」。故以律之自稱代我之加銜。
二・病：⑧一之括注把該段拉到 323 字（印面段落），於轉折處補真空行分兩拍。
"""
import os as _hp_os
import sys as _hp_sys

_ROOT = _hp_os.path.dirname(_hp_os.path.dirname(_hp_os.path.abspath(__file__)))
_hp_sys.path.insert(0, _ROOT)
_hp_sys.path.insert(1, _hp_os.path.join(_ROOT, "_work"))
import hulan_path as HP
import io
import os
import re
import sys
import hashlib
from corpslice import Q

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
GO = u"--go" in sys.argv
NL = u"\r\n"
BLK = NL + NL
XIN = Q(u"質多羅居士信樂檀越，常好布施供給眾僧")
raw = io.open(HP.SRC, "rb").read()
txt = raw.decode("utf-8-sig")
SP = u"  " + NL

CUTS = [
    (u"乙二・質多羅之加銜歸真",
     u"質多羅居士是已證聖果的在家大士，當場以極具智慧的「烏雞之喻」反唇相譏：",
     u"質多羅居士是律中自陳其施之主——羯磨文稱彼「**" + XIN + u"**」——聞此譏誚，"
     u"當場以「烏雞之喻」反問："),
    (u"乙二・段界（『質多羅居士』前生空行）",
     SP + u"  質多羅居士是律中自陳其施之主",
     NL + u"  質多羅居士是律中自陳其施之主"),
]
# 上一刀先改文，再以真空行分段（同段之兩刀須串行，故第二刀之錨取改後之文）
txt2 = txt
bad = 0
for tag, a, b in CUTS:
    n = txt2.count(a)
    if n != 1:
        bad += 1
    print(u"【%s】命中 %d" % (tag, n))
    txt2 = txt2.replace(a, b, 1)
print(u"判｜刀 %d 事・不中 %d" % (len(CUTS), bad))
assert bad == 0, u"有刀不中，未寫檔"
import _simpmap
import _simpdict
try:
    import pairsimp
    WATCH = set(pairsimp.WATCH)
except Exception:
    WATCH = set(u"后台干里面服沉")
SIMP = (set(_simpmap.MAP.keys()) | set(_simpdict.MAP.keys())) - WATCH
n_simp = 0
for tag, _a, b in CUTS:
    for ch in sorted({c for c in (tag + b) if c in SIMP} | {c for c in b if c in u"・"}):
        n_simp += 1
        print(u"✗【%s】禁形『%s』U+%04X" % (tag, ch, ord(ch)))
print(u"自查｜簡形與中黑 命中 %d" % n_simp)
assert n_simp == 0, u"新文有禁形，未寫檔"
if not GO:
    print(u"（試跑，未寫檔）")
    sys.exit(0)

bk = HP.bakpath(u"r182b2")
io.open(bk, "wb").write(raw)
L2 = txt2.split(NL)
assert txt2.count(u"\r") == len(L2) - 1 == txt2.count(u"\n"), u"CRLF 自證失敗"
body = txt2.encode("utf-8")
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
