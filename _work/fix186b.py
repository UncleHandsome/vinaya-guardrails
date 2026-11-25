# -*- coding: utf-8 -*-
"""第 186 輪・兩枚省略號之來源／次序補治（--go 閘）。

L3919：瞻病供養語在 38-49 檔，殺心判在 50-60 檔；跨卷不得隱於一條省略號。
L4042：舊比丘法在原檔先於便廁法，書中卻倒序拼接；拆兩引各冠其題。
律形仍自 corpslice 回切；行數與 CRLF 不變。
用法：python -X utf8 _work/fix186b.py [--go]
"""
import hashlib
import io
import os
import sys

_R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
for _p in (_R, os.path.join(_R, "_work")):
    if _p not in sys.path:
        sys.path.insert(0, _p)
import hulan_path as HP
import hlpara
import corpslice as CS

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
GO = u"--go" in sys.argv
NL = chr(13) + chr(10)
raw = io.open(HP.SRC, "rb").read()
T = raw.decode("utf-8")
L = T.split(NL)
assert len(L) == 6848 and T.count(chr(13)) == T.count(chr(10)) == 6847

q3919a = CS.Q(u"若有欲供養我者，當供養病人", True)
q3919b = CS.Q(u"瞻病者厭患，即與非藥令命過。疑，佛問言：汝以何心？答言：殺心。佛言：波羅夷", True)
q3919b = q3919b.replace(u"「", u"『").replace(u"」", u"』")
new3919 = (u"> **【律制】：** **「" + q3919a + u"」**（雜犍度）……**「"
           + q3919b + u"」**（受戒犍度）")
assert L[3918].startswith(u"> **【律制】：** **「") and L[3918].endswith(u"」**")
assert u"瞻病者厭患，即與非藥令命過" in L[3918]

q4042a = CS.Q(u"不應久忍大小便")
q4042b = CS.Q(u"彼至廁外應彈指若謦咳，若有人非人令知", True)
q4042c = CS.Q(u"自今已去，為舊比丘制法，舊比丘應隨順，應作如是隨順", True)
new4042 = (u"> **【律制】：** **「" + q4042a + u"……" + q4042b
           + u"」**（便廁法）……**「" + q4042c + u"」**（客僧／舊比丘法）")
assert L[4041].startswith(u"> **【律制】：** **「") and L[4041].endswith(u"」**")
assert u"自今已去，為舊比丘制法" in L[4041]

changes = [(3919, new3919), (4042, new4042)]
print(u"== 兩引拆冠乾跑 ==")
for n, new in changes:
    print(u"L%d｜%d→%d 字" % (n, len(L[n - 1]), len(new)))
    print(u"  新：%s" % new)
    L[n - 1] = new

T2 = NL.join(L)
assert len(L) == 6848 and T2.count(chr(13)) == T2.count(chr(10)) == 6847
apx = hlpara.apx_of(L)
cen = hlpara.census(L, apx)
ov = [(c, n) for c, n in cen if c > 320 and u"十一條如次" not in L[n - 1]]
assert len(cen) == 2644 and not ov
print(u"行數 %d｜CRLF %d｜印面段落 %d｜逾 320 0" % (len(L), T2.count(NL), len(cen)))

if not GO:
    print(u"\n[乾跑] 未寫檔。加 --go 落刀。")
    sys.exit(0)

bak = HP.bakpath(u"r186b")
io.open(bak, "wb").write(raw)
io.open(HP.SRC, "wb").write(T2.encode("utf-8"))
rb = io.open(HP.SRC, "rb").read()
assert rb == T2.encode("utf-8")
print(u"\n落刀成｜%d→%d B・sha %s→%s" % (
    len(raw), len(rb), hashlib.sha256(raw).hexdigest()[:12], hashlib.sha256(rb).hexdigest()[:12]))
print(u"備份 %s" % bak)
