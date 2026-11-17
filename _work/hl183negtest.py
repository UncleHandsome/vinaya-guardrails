# -*- coding: utf-8 -*-
"""第 183 輪・負測（正本全程唯讀）：以 HULAN_SRC 指副本，植五病證 negchk 丙軸新舊諸閘有牙。

丙・不植之副本 → 須綠（證諸紅由植而來，非副本之形制自帶；副本與正本位元組相同）。
甲・回植舊『全段隻字未及蒜之藥性或情欲』→ 須紅（丙・帳目陳舊），且受檢句數 54→53：
    此降一即本輪所見之縫——舊句中無律域詞，偵測器根本不取它，故『未入帳』一軸無從報起。
    負測如實記此盲側，不強責其報（器之所未測，須以冊點名，非以喊報）。
乙・改『藥性之開唯在病緣』為『…病者』（二處俱改）→ 須紅（丙・帳目陳舊）。
丁・除句網冊中『藥性之開唯在病緣』一登 → 須紅（丙・句網之外未點名）：證新冊非空文。
戊・植一不在帳之冊鍵 → 須紅（丙・句網冊之鍵已不在帳）：證白名單自身亦受守。

分工之界（記之以戒，勿以此尺責彼職）：negchk 之『有』式只校其形於語料有見，
    不校書中引文之逐字——書中引文若改一字，由此尺不報，乃 verify183 ③ 與逐字諸尺之職。
用法：python -X utf8 _work/hl183negtest.py
名從 hl 前綴（護欄系）：`r18Nnegtest.py` 乃 ver38 框架系之號，兩條平行工作流勿相混。
"""
import os as _hp_os
import sys as _hp_sys

_ROOT = _hp_os.path.dirname(_hp_os.path.dirname(_hp_os.path.abspath(__file__)))
_hp_sys.path.insert(0, _ROOT)
import hulan_path as HP
import hashlib
import io
import re
import subprocess
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
COP = _hp_os.path.join(_ROOT, u"_work", u"_hl183neg.txt")
RUL = _hp_os.path.join(_ROOT, u"_work", u"_hl183negchk.py")
NEG = _hp_os.path.join(_ROOT, u"_work", u"negchk.py")
raw = io.open(HP.SRC, "rb").read()
h0 = hashlib.sha256(raw).hexdigest()
t = raw.decode(u"utf-8")
src = io.open(NEG, encoding=u"utf-8").read()
env = dict(_hp_os.environ)
env[u"PYTHONIOENCODING"] = u"utf-8"
env[u"HULAN_SRC"] = COP

A_OLD = u"律於因緣與呵責隻字未及蒜之藥性或情欲"
A_NEW = u"全段隻字未及蒜之藥性或情欲"
B_OLD = u"藥性之開唯在病緣"
B_NEW = u"藥性之開唯在病者"
assert t.count(A_OLD) == 1 and t.count(A_NEW) == 0, u"甲錨不合"
assert t.count(B_OLD) == 2 and t.count(B_NEW) == 0, u"乙錨不合（宜二處）：%d" % t.count(B_OLD)
assert src.count(u"UNCOVERED3 = {") == 1 and src.count(u'    u"藥性之開唯在病緣":') == 1


def run(txt, ruler=None):
    io.open(COP, "wb").write(txt.encode(u"utf-8"))
    io.open(RUL, "wb").write((ruler or src).encode(u"utf-8"))
    p = subprocess.run([sys.executable, u"-X", u"utf8", RUL],
                       capture_output=True, text=True, encoding=u"utf-8", env=env, cwd=_ROOT)
    return p.returncode, p.stdout + p.stderr


def hits(out, label, key=u""):
    return [x.strip() for x in out.split(u"\n") if label in x and key in x]


def nsent(out):
    m = re.search(u"散文缺文宣稱 (\\d+) 句", out)
    return int(m.group(1)) if m else -1


# 丁・除冊之一登（其鍵仍在帳，故只應報『句網之外未點名』）
_i = src.index(u'    u"藥性之開唯在病緣":')
_j = src.index(u"\n}", _i)
R_D = src[:_i] + src[_j + 1:]
# 戊・植一死鍵（不在帳中）
R_E = src.replace(u"UNCOVERED3 = {",
                  u'UNCOVERED3 = {\n    u"負測・冊中之死鍵": u"植一不在帳之鍵，須紅",', 1)
try:
    rc0, out0 = run(t)
    rcA, outA = run(t.replace(A_OLD, A_NEW, 1))
    rcB, outB = run(t.replace(B_OLD, B_NEW))
    rcD, outD = run(t, R_D)
    rcE, outE = run(t, R_E)
finally:
    for _p in (COP, RUL):
        if _hp_os.path.isfile(_p):
            _hp_os.remove(_p)
h1 = hashlib.sha256(io.open(HP.SRC, "rb").read()).hexdigest()

a1 = hits(outA, u"丙・帳目陳舊", A_OLD)
a2 = hits(outA, u"丙・散文缺文未入帳")
b1 = hits(outB, u"丙・帳目陳舊", B_OLD)
d1 = hits(outD, u"丙・句網之外未點名", B_OLD)
e1 = hits(outE, u"丙・句網冊之鍵已不在帳", u"負測・冊中之死鍵")
for tag, rc, out in ((u"丙・不植", rc0, out0), (u"甲・回植舊全段", rcA, outA),
                     (u"乙・改有式之鍵", rcB, outB), (u"丁・除句網冊一登", rcD, outD),
                     (u"戊・植冊中死鍵", rcE, outE)):
    ln = [x for x in out.split(u"\n") if x.startswith(u"丙｜")]
    print(u"%s：rc=%d｜受檢句 %d｜%s" % (tag, rc, nsent(out), ln[0][:60] if ln else u"（無丙行）"))
print(u"甲・逮『帳目陳舊』%d（宜≥1）：%s" % (len(a1), a1[:1]))
print(u"甲・『未入帳』%d（宜 0——舊句無律域詞，本不入句網，此其盲側之如實）" % len(a2))
print(u"甲・受檢句數 %d → %d（宜降一，證舊宣稱確在句網之外）" % (nsent(out0), nsent(outA)))
print(u"乙・逮『帳目陳舊』%d（宜≥1）：%s" % (len(b1), b1[:1]))
print(u"丁・逮『句網之外未點名』%d（宜≥1）：%s" % (len(d1), d1[:1]))
print(u"戊・逮『冊鍵已不在帳』%d（宜≥1）：%s" % (len(e1), e1[:1]))
print(u"副本俱除：%s｜正本雜湊%s（須同）"
      % (u"是" if not (_hp_os.path.isfile(COP) or _hp_os.path.isfile(RUL)) else u"否！",
         u"相同" if h0 == h1 else u"不同！"))
ok = (rc0 == 0 and rcA == 1 and rcB == 1 and rcD == 1 and rcE == 1
      and a1 and not a2 and b1 and d1 and e1
      and nsent(out0) == nsent(outA) + 1 and h0 == h1
      and not _hp_os.path.isfile(COP) and not _hp_os.path.isfile(RUL))
print(u"結果斷：%s" % (u"五測俱中：不植則綠、回植舊宣稱則紅且句數降一（盲側如實）、"
                       u"動有式之鍵則紅、除冊一登則紅、植冊中死鍵則紅，正本無損"
                       if ok else u"負測不合"))
sys.exit(0 if ok else 1)