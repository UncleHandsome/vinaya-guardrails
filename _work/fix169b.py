# -*- coding: utf-8 -*-
"""第 169 輪補：wufenchk 增未軸——【化地部鏡像】索引之覆蓋（正文面數 == 索引列數，且題名逐一對合）。
舊無此尺，故手抄十列之表漏十三面而諸尺俱綠。
用法：python -X utf8 _work/fix169b.py [--go]
"""
import io
import os
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GO = u"--go" in sys.argv
P = os.path.join(ROOT, u"_work", u"wufenchk.py")
s = io.open(P, encoding="utf-8").read()

A = u"sys.exit(1 if (n_bad or x_bad or b_bad or s_bad or c_bad or e_bad) else 0)"
assert s.count(A) == 1
ADD = u'''# ── 未・鏡像索引之覆蓋（第 169 輪立）────────────────────────────
# 病源：附錄對勘專題之索引原為手抄十列，其後新立之鏡不入表，正文 23 面而表只 10。
# 諸尺只管引文之真偽，無一管「索引是否收全」——今立此軸：面數與列數須等，題名須逐一對合。
_ap = next(i for i, x in enumerate(L) if x.startswith(u"# 附錄"))
_faces = []
for i, x in enumerate(L[:_ap]):
    m = re.search(u"【化地部鏡像·([^】]+)】", x)
    if m:
        _faces.append((i + 1, m.group(1)))
_rows = []
for x in L[_ap:]:
    c = [y.strip() for y in x.strip().strip(u"|").split(u"|")]
    if len(c) == 3 and u"·" in c[1] and c[0].startswith(u"第"):
        _rows.append(c[1].split(u"·")[-1])
u_bad = []
if len(_faces) != len(_rows):
    u_bad.append(u"索引列數 %d ≠ 正文面數 %d" % (len(_rows), len(_faces)))
_miss = [t for _l, t in _faces if t not in _rows]
_ghost = [t for t in _rows if t not in [t2 for _l, t2 in _faces]]
if _miss:
    u_bad.append(u"索引漏面：%s" % u"、".join(_miss))
if _ghost:
    u_bad.append(u"索引幽靈：%s" % u"、".join(_ghost))
print(u"未 鏡像索引｜正文 %d 面・索引 %d 列｜漏 %d・幽靈 %d"
      % (len(_faces), len(_rows), len(_miss), len(_ghost)))
assert len(_faces) > 0 and len(_rows) > 0, u"未軸管轄一側為 0，尺啞非綠"
for x in u_bad:
    print(u"    × 未｜%s" % x)
if u"--negtest" in sys.argv:
    _fake_rows = _rows[:-1]
    _hit = len(_fake_rows) != len(_faces)
    print(u"負測・未｜削去索引末列，逮 %s（宜逮）" % (u"是" if _hit else u"否"))
    assert _hit, u"未軸負測未逮"
'''
s2 = s.replace(A, ADD + u"\nsys.exit(1 if (n_bad or x_bad or b_bad or s_bad or c_bad or e_bad or u_bad) else 0)")
print(u"【尺】wufenchk 增未軸：鏡像索引之覆蓋（面數・題名對合）＋負測")
if GO:
    io.open(P, "w", encoding="utf-8", newline=u"").write(s2)
    print(u"已寫入")