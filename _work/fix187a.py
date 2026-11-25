# -*- coding: utf-8 -*-
"""第 187 輪・提舍尼總表四行收歸初制戒文（--go 閘）。

L6404–6407 現引文含初制後故事、重制與犯相，違 L6242「只錄初制原句」之表約；
    本刀自原檔「欲說戒者當如是說」所屬外引號切出初制全形，編號與書中指標不動。
用法：python -X utf8 _work/fix187a.py [--go]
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
import corpslice as CS
import _tk

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
GO = u"--go" in sys.argv
NL = chr(13) + chr(10)
ANCHORS = {
    6404: u"若比丘，入村中自受比丘尼食食者",
    6405: u"若比丘至白衣家內食",
    6406: u"若比丘知是學家",
    6407: u"若比丘在阿蘭若",
}


def initial(anchor):
    nq = _tk.norm(anchor)
    for f, txt, nrm, mp in CS.FILES:
        i = nrm.find(nq)
        if i < 0:
            continue
        a = mp[i]
        lead = txt.rfind(u"欲說戒者當如是說", 0, a)
        assert lead >= 0
        op = txt.rfind(u"「", 0, lead)
        cl = txt.find(u"」", lead)
        colon = txt.find(u"：", lead, cl)
        assert op >= 0 and cl >= 0 and colon >= 0
        return f, txt[colon + 1:cl]
    raise AssertionError(u"anchor 查無：%s" % anchor)


raw = io.open(HP.SRC, "rb").read()
T = raw.decode("utf-8")
L = T.split(NL)
assert len(L) == 6848 and T.count(chr(13)) == T.count(chr(10)) == 6847
print(u"== 四行收初制乾跑 ==")
for n, anchor in ANCHORS.items():
    f, q = initial(anchor)
    line = L[n - 1]
    op = line.find(u"「")
    ptr = line.find(u"｜書中：")
    cl = line.rfind(u"」", op, ptr)
    assert op >= 0 and cl > op and ptr > cl
    oldq = line[op + 1:cl]
    assert oldq.startswith(q), u"現引文不含初制全形"
    assert u"比丘義如上" in oldq and u"咽咽波羅提提舍尼" in oldq
    new = line[:op + 1] + q + line[cl:]
    L[n - 1] = new
    print(u"L%d｜%d→%d 字｜%s" % (n, len(line), len(new), f))
    print(u"  初制：%s" % q)
T2 = NL.join(L)
assert len(L) == 6848 and T2.count(chr(13)) == T2.count(chr(10)) == 6847
for n in ANCHORS:
    assert u"比丘義如上" not in L[n - 1] and u"咽咽波羅提提舍尼" not in L[n - 1]
if not GO:
    print(u"\n[乾跑] 未寫檔。加 --go 落刀。")
    sys.exit(0)
bak = HP.bakpath(u"r187a")
io.open(bak, "wb").write(raw)
io.open(HP.SRC, "wb").write(T2.encode("utf-8"))
rb = io.open(HP.SRC, "rb").read()
assert rb == T2.encode("utf-8")
print(u"\n落刀成｜%d→%d B・sha %s→%s" % (
    len(raw), len(rb), hashlib.sha256(raw).hexdigest()[:12], hashlib.sha256(rb).hexdigest()[:12]))
print(u"備份 %s" % bak)
