# -*- coding: utf-8 -*-
"""第 182 輪・修刀戊二：回補段中補回世尊之呵責（嫌怪一句）。

戊一之刀以「居士自封其門」收束，遂把原在書中之呵責句一併擠掉，verify182 ⑥ 之
    『著他婦瓔珞衣服在床上臥』因而未見——尺逮之，故補。律之次第本是：
    居士逐客 → 諸尼嫌責 → 世尊集僧呵責 → 結戒，今依其次第補足。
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
from corpslice import Q

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
GO = u"--go" in sys.argv
NL = u"\r\n"
BLK = NL + NL
raw = io.open(HP.SRC, "rb").read()
txt = raw.decode("utf-8-sig")

XG = Q(u"云何入居士家，著他婦瓔珞衣服在床上臥，使居士嫌怪耶")
ZK = Q(u"汝可速去！自今已去莫復更來入我家")
print(u"【法源】呵責句 %d 字・逐客句 %d 字（俱回切原檔）" % (len(XG), len(ZK)))


def q(s):
    return u"「**" + s + u"**」"


a_old = q(ZK) + u"。" + BLK + u"    律因此制"
a_new = (q(ZK) + u"。諸尼聞而嫌責，世尊以此因緣集僧，呵作" + q(XG) + u"。"
         + BLK + u"    律因此制")
TAG = u"戊二・補回世尊之呵責（律之次第：逐客→嫌責→呵責→結戒）"
n = txt.count(a_old)
print(u"【%s】命中 %d" % (TAG, n))
assert n == 1, u"刀不中，未寫檔"

import _simpmap
import _simpdict
try:
    import pairsimp
    WATCH = set(pairsimp.WATCH)
except Exception:
    WATCH = set(u"后台干里面服沉")
SIMP = (set(_simpmap.MAP.keys()) | set(_simpdict.MAP.keys())) - WATCH
ins = u"諸尼聞而嫌責，世尊以此因緣集僧，呵作"
for ch in sorted({c for c in (TAG + ins) if c in SIMP}):
    print(u"✗ 禁形『%s』U+%04X" % (ch, ord(ch)))
    assert False, u"新文有禁形"
assert a_new.count(u"**") % 2 == 0
assert u"「「" not in a_new and u"」」" not in a_new

import hlpara
L0 = txt.split(NL)
apx0 = hlpara.apx_of(L0)
_blk = [(a, b) for a, b in hlpara.blocks(L0, apx0)
        if any(u"覺其頭禿" in x for x in L0[a:b])]
print(u"刀前｜『覺其頭禿』所在之印面段落 %d 段・其長 %s" % (
    len(_blk), [hlpara.cn(u"".join(x.strip() for x in L0[a:b])) for a, b in _blk]))

if not GO:
    print(u"── 新文覆讀（插入之句）──")
    print(u"  " + ins + q(XG))
    print(u"（試跑，未寫檔）")
    sys.exit(0)

bk = HP.bakpath(u"r182e2")
io.open(bk, "wb").write(raw)
txt = txt.replace(a_old, a_new, 1)
L2 = txt.split(NL)
assert txt.count(u"\r") == len(L2) - 1 == txt.count(u"\n"), u"CRLF 自證失敗"
body = txt.encode("utf-8")
if raw.startswith(b"\xef\xbb\xbf"):
    body = b"\xef\xbb\xbf" + body
io.open(HP.SRC, "wb").write(body)
assert io.open(HP.SRC, "rb").read() == body, u"回讀不合"
print(u"【書】%d 行｜%d B｜sha %s｜備檔 %s" % (
    len(L2), len(body), hashlib.sha256(body).hexdigest()[:12], os.path.basename(bk)))
cen = hlpara.census(L2, hlpara.apx_of(L2))
ov = [(c, m) for c, m in cen if c > 320 and u"十一條如次" not in L2[m - 1]]
for c, m in ov:
    print(u"  長 L%-5d %d字｜%s" % (m, c, L2[m - 1][:44]))
assert not ov, u"段長不合，須再分段"
_blk = [(a, b) for a, b in hlpara.blocks(L2, hlpara.apx_of(L2))
        if any(u"覺其頭禿" in x for x in L2[a:b])]
print(u"刀後｜其長 %s｜印面段落 %d・逾 320 者 %d｜『著他婦瓔珞衣服在床上臥』見 %d 處" % (
    [hlpara.cn(u"".join(x.strip() for x in L2[a:b])) for a, b in _blk],
    len(cen), len(ov), txt.count(u"著他婦瓔珞衣服在床上臥")))