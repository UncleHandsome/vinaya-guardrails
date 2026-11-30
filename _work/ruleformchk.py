# -*- coding: utf-8 -*-
"""尺（ruleformchk）正文【條文】欄之初制重制一致性（第 200 輪立）。

凡例約【條文】一律取初制；重制另列。本尺逐粗體句比對：
  ①語料有據；②恰為附錄初制或重制表之形；③重制句必緊接【重制戒文】。
句法變體漏收時不 silently 放行，列「其他律文」紅，逼產生器補足。
用法：python -X utf8 _work/ruleformchk.py
"""
import contextlib
import io
import os
import re
import sys

_R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
for _p in (_R, os.path.join(_R, u"_work")):
    if _p not in sys.path:
        sys.path.insert(0, _p)
import hulan_path as HP
import chongzhi as CZ

class _Quiet(io.StringIO):
    def reconfigure(self, *args, **kwargs):
        pass


with contextlib.redirect_stdout(_Quiet()):
    import gen_appendix as G

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
NL = chr(13) + chr(10)
L = HP.text().split(NL)
CORP = u"".join(t for _v, t in CZ._vol_texts())


def flat(s):
    return re.sub(u"[，。、；：『』「」（）？！\\s*]", u"", s)


FC = flat(CORP)
INITIAL = {flat(t) for row in G.rows for _n, t in row[5] if t}
REVISED = {flat(r[4]) for r in CZ.table()[0]}


def scan(lines):
    rows, heading = [], u""
    for i, line in enumerate(lines):
        if line.startswith(u"# 第"):
            heading = line
        m = re.match(r"^> \*\*【第([^】]+)條 條文】：\*\* (.+)$", line)
        if not m:
            continue
        for s in re.findall(r"\*\*(.+?)\*\*", m.group(2)):
            f = flat(s)
            if len(f) < 8:
                continue
            kinds = []
            if f not in FC:
                kinds.append(u"語料無據")
            if f in INITIAL:
                kinds.append(u"初制")
            if f in REVISED:
                kinds.append(u"重制")
            if not kinds:
                kinds.append(u"其他律文")
            nxt = lines[i + 1] if i + 1 < len(lines) else u""
            if f in REVISED and f not in INITIAL and u"重制戒文" not in nxt:
                kinds.append(u"重制漏標")
            rows.append((i + 1, heading, m.group(1), s, u"／".join(kinds)))
    return rows


rows = scan(L)
bad = [r for r in rows if any(k in r[4] for k in (u"語料無據", u"重制漏標", u"其他律文"))]
print(u"正文條文粗體句 %d 枚｜初制 %d・重制 %d・病 %d" % (
    len(rows), sum(u"初制" in r[4] for r in rows), sum(u"重制" in r[4] for r in rows), len(bad)))
for ln, hd, nums, s, kind in bad:
    print(u"  ✗ L%d｜%s｜第%s條｜%s\n    %s" % (ln, hd, nums, kind, s))

neg1 = scan([u"> **【第4條 條文】：** **若比丘從比丘尼取衣者，波逸提。**"])
neg2 = scan([u"> **【第4條 條文】：** **若比丘從非親里比丘尼取衣者，尼薩耆波逸提。**", u""])
neg3 = scan([u"> **【第22條 條文】：** **若比丘畜鉢減五綴不漏，更求新鉢，為好故，尼薩耆波逸提。彼比丘應往僧中捨。**"])
print(u"負測｜語料無據 %s・重制漏標 %s・其他律文 %s" % (
    u"逮" if u"語料無據" in neg1[0][4] else u"失守",
    u"逮" if u"重制漏標" in neg2[0][4] else u"失守",
    u"逮" if u"其他律文" in neg3[0][4] else u"失守"))
if bad or not all((u"語料無據" in neg1[0][4], u"重制漏標" in neg2[0][4], u"其他律文" in neg3[0][4])):
    sys.exit(1)
print(u"判：條文俱有據・初制重制分明・重制不漏標")
