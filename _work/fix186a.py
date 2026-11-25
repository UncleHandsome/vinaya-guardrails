# -*- coding: utf-8 -*-
"""第 186 輪・全書逐字引文普查之六刀（--go 閘）。

管轄：L1158／2239／3827／3919／4042 五段律文＋L3140 一處粗體邊界。
律形一律自 corpslice 回切或原檔跨度切出，不從記憶重打；行數不得增損，CRLF 不得改易。
用法：python -X utf8 _work/fix186a.py [--go]
"""
import ast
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
import _tk

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
GO = u"--go" in sys.argv
NL = chr(13) + chr(10)


def span_between(start, end, near=None):
    """從 start 切至 end 之後；有 near 時取 near 前最近之 start，避免通式錯樁。"""
    aq, bq = _tk.norm(start), _tk.norm(end)
    nq = _tk.norm(near) if near else None
    assert aq and bq
    for f, txt, nrm, mp in CS.FILES:
        ni = nrm.find(nq) if nq else 0
        if ni < 0:
            continue
        i = nrm.rfind(aq, 0, ni + len(nq)) if nq else nrm.find(aq)
        if i < 0:
            continue
        j = nrm.find(bq, ni + len(nq) if nq else i + len(aq))
        if j < 0:
            continue
        a, b = mp[i], mp[j + len(bq) - 1] + 1
        if b < len(txt) and txt[b] in (u"：", u":"):
            b += 1
        return f, txt[a:b]
    raise AssertionError(u"跨度查無：%s…%s" % (start, end))


raw = io.open(HP.SRC, "rb").read()
T = raw.decode("utf-8")
L = T.split(NL)
assert len(L) == 6848 and T.count(chr(13)) == T.count(chr(10)) == len(L) - 1
OLD = list(L)
changes = []

# ① L1158：換去從他處拼來之通式開頭，回切須提那本樁真正之前句。
f, q1158 = span_between(u"爾時世尊無數方便呵責已", u"欲說戒者當如是說", u"須提那癡人")
q1158 = q1158.replace(u"「", u"『", 1) + u"』"
assert u"集十句義" in q1158 and u"世尊爾時" not in q1158
assert q1158.startswith(u"爾時世尊") and u"告諸比丘：『須提那癡人" in q1158
new1158 = u"> **「" + q1158 + u"」**  "
assert L[1157].startswith(u"> **「") and L[1157].endswith(u"」**  ")
changes.append((1158, u"假相連通式開頭", new1158, u"%s｜%s…%s" % (f, q1158[:36], q1158[-36:])))

# ② L2239：8.7 萬字缺口把第一戒通式接至斷僧物戒；本欄只留本條戒文。
q2239 = CS.Q(u"若比丘斷僧物而自入己者，尼薩耆波逸提", True)
assert L[2238].startswith(u"  > **「") and L[2238].endswith(u"」**")
changes.append((2239, u"跨 87771 字假相連", u"  > **「" + q2239 + u"」**", q2239))

# ③ L3827：補「聽」字並刪去另一樁禁革屣之「是我所遮」。
q3827 = CS.Q(u"聽為護身、護衣、護臥具故，僧伽藍內聽著一重革屣", True)
assert L[3826].startswith(u"> **【律制】：** **「") and L[3826].endswith(u"」**")
changes.append((3827, u"漏聽＋跨樁拼接", u"> **【律制】：** **「" + q3827 + u"」**", q3827))

# ④ L3919：厭患樁實作「與非藥令命過」，不得與貪利樁之「非所應食」混拼。
q3919a = CS.Q(u"若有欲供養我者，當供養病人", True)
q3919b = CS.Q(u"瞻病者厭患，即與非藥令命過。疑，佛問言：汝以何心？答言：殺心。佛言：波羅夷", True)
q3919b = q3919b.replace(u"「", u"『").replace(u"」", u"』")
q3919 = q3919a + u"……" + q3919b
assert L[3918].startswith(u"> **【律制】：** **「") and L[3918].endswith(u"」**")
changes.append((3919, u"厭患／貪利兩樁混拼", u"> **【律制】：** **「" + q3919 + u"」**", q3919))

# ⑤ L4042：前兩段依序；末段補足原句，不以半句冒充整句。
q4042a = CS.Q(u"不應久忍大小便")
q4042b = CS.Q(u"彼至廁外應彈指若謦咳，若有人非人令知", True)
q4042c = CS.Q(u"自今已去，為舊比丘制法，舊比丘應隨順，應作如是隨順", True)
q4042 = q4042a + u"……" + q4042b + u"……" + q4042c
assert L[4041].startswith(u"> **【律制】：** **「") and L[4041].endswith(u"」**")
changes.append((4042, u"末句截半", u"> **【律制】：** **「" + q4042 + u"」**", q4042))

# ⑥ L3140：真引文之粗體邊界錯位，閉合引號須入粗體。
old3140 = u"佛答：**「聽。**」"
new3140 = u"佛答：**「聽。」**"
assert L[3139].count(old3140) == 1 and T.count(old3140) == 1
changes.append((3140, u"粗體邊界錯位", L[3139].replace(old3140, new3140, 1), new3140))

print(u"== 六刀乾跑 ==")
for n, why, new, ev in changes:
    print(u"L%d｜%s｜%d→%d 字" % (n, why, len(L[n - 1]), len(new)))
    print(u"  新：%s" % new[:180])
    print(u"  據：%s" % ev[:180])
    L[n - 1] = new

T2 = NL.join(L)
assert len(L) == len(OLD) == 6848
assert T2.count(chr(13)) == T2.count(chr(10)) == len(L) - 1
assert T2.replace(NL, u"") == T.replace(NL, u"").replace(
    OLD[1157], changes[0][2]).replace(OLD[2238], changes[1][2]).replace(
    OLD[3826], changes[2][2]).replace(OLD[3918], changes[3][2]).replace(
    OLD[4041], changes[4][2]).replace(old3140, new3140), u"除定點替換外內容有變"

apx = hlpara.apx_of(L)
cen = hlpara.census(L, apx)
ov = [(c, n) for c, n in cen if c > 320 and u"十一條如次" not in L[n - 1]]
print(u"行數 %d｜CRLF %d｜印面段落 %d｜逾 320（除連綴豁免）%d"
      % (len(L), T2.count(NL), len(cen), len(ov)))
assert len(cen) == 2644 and not ov

if not GO:
    print(u"\n[乾跑] 未寫檔。加 --go 落刀。")
    sys.exit(0)

bak = HP.bakpath(u"r186a")
io.open(bak, "wb").write(raw)
io.open(HP.SRC, "wb").write(T2.encode("utf-8"))
rb = io.open(HP.SRC, "rb").read()
assert rb == T2.encode("utf-8"), u"回讀不合"
r = rb.decode("utf-8")
assert r.count(chr(13)) == r.count(chr(10)) == 6847
print(u"\n落刀成｜%d→%d B・sha %s→%s" % (
    len(raw), len(rb), hashlib.sha256(raw).hexdigest()[:12], hashlib.sha256(rb).hexdigest()[:12]))
print(u"備份 %s" % bak)
