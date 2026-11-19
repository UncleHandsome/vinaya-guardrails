# -*- coding: utf-8 -*-
"""第 184 輪・探針庚（唯讀）：外路五事所在六案之引文閘——凡「」『』之語逐枚回查語料。

既已查得 L3922「起殺心斷其命」語料 0 見（律實作「答言：殺心」），
依「查無≠無」之戒，須對同批諸案之引文全掃一次，方知此病是孤例還是常態。
管轄：六案自案題至次案題前之全文（含案發現場・靶點・剖析・鏡像・辨）。
判準：以 _tk.norm 折標點空白後於六十卷中找；命中者印檔名，查無者點名並印其形。
只量不改。用法：python -X utf8 _work/probe184g.py
"""
import os as _os
import sys as _sys

_ROOT = _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))
_sys.path.insert(0, _ROOT)
_sys.path.insert(1, _os.path.join(_ROOT, "_work"))
import hulan_path as HP
import corpslice as CS
import _tk
import io
import re
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
T = io.open(HP.SRC, encoding="utf-8-sig").read().replace(u"\r\n", u"\n")
L = T.split(u"\n")
NRM = [(f, nrm) for f, _txt, nrm, _mp in CS.FILES]
TARGET = [2205, 2532, 2813, 3926, 4918, 1453]


def case_range(i):
    a = i - 1
    while a > 0 and not L[a].startswith(u"#### "):
        a -= 1
    b = i
    while b < len(L) - 1 and not L[b + 1].startswith(u"#### "):
        b += 1
    return a, b


def found(q):
    nq = _tk.norm(q)
    if len(nq) < 4:
        return u"（短於四字・不判）", None
    for f, nrm in NRM:
        if nrm.find(nq) >= 0:
            return u"✓", f
    return u"查無", None


# 器之自證：初版作 nq.find(nq)（針自搜己，恆 0）故 143 枚全綠而 L3922 之病不現——啞尺。
# 負測須點名真答案：一真一偽，各判其位，非只「報錯」。
assert found(u"受已乃至衣時應畜")[0] == u"✓", u"正控失守：真律文竟判查無"
assert found(u"必不是一句真話之詞")[0] == u"查無", u"負測失守：偽語竟判命中"
assert found(u"起殺心斷其命")[0] == u"查無", u"負測失守：L3922 之已知病灶竟判命中"
print(u"器之自證：正控✓・負測二枚俱判查無（含 L3922 已知病灶）")


print(u"== 六案引文之逐枚回查 ==")
tot = ok = bad = short = other = 0
MISS = []
OTHER = u"化地部鏡像", u"五分律", u"五部多棱鏡", u"部派之鏡"
ELL = u"……", u"…", u"──"
# 粗體軸：本書以粗體表逐字律文（L2203「**彼比丘三月十六日…**」），plain「」多屬白話撮述。
# 兩形俱收：粗體包引號之外，或引號包粗體之內；粗體區內之『』亦屬逐字。
BOLDQ = {}
for _j, _l in enumerate(L):
    _s = set()
    for _m in re.finditer(u"\\*\\*(.+?)\\*\\*", _l):
        _s |= set(re.findall(u"[「『]([^「」『』]{4,120})[」』]", _m.group(1)))
    for _m in re.finditer(u"[「『]\\*\\*([^「」『』]{4,120})\\*\\*[」』]", _l):
        _s.add(_m.group(1))
    if _s:
        BOLDQ[_j] = _s
for t in TARGET:
    a, b = case_range(t - 1)
    print(u"\n-- 案題 L%d：%s" % (a + 1, L[a][5:].strip()[:76]))
    print(u"   管轄 L%d〜L%d（%d 行）" % (a + 1, b + 1, b - a + 1))
    for j in range(a, b + 1):
        # 他典之豁免：鏡像／多棱鏡引五分・十誦・僧祇・根有・巴利，非本語料所轄
        if any(k in L[j] for k in OTHER):
            other += len(re.findall(u"[「『]([^「」『』]{4,120})[」』]", L[j]))
            continue
        for q in re.findall(u"[「『]([^「」『』]{4,120})[」』]", L[j]):
            # 省略號合引：拆為各段分別判（合寫本非連文，不得以合寫之查無定罪）
            parts = [p for p in re.split(u"|".join(map(re.escape, ELL)), q) if _tk.norm(p)]
            bold = q in BOLDQ.get(j, ())
            for p in parts:
                tot += 1
                st, f = found(p)
                if st == u"✓":
                    ok += 1
                elif st == u"查無":
                    bad += 1
                    MISS.append((j + 1, p, bold, L[j].strip()[:40]))
                    print(u"   ✗ L%d〔%s〕: %s" % (
                        j + 1, u"粗體逐字" if bold else u"plain白話", p[:110]))
                else:
                    short += 1
print(u"\n== 總帳 ==")
print(u"本典管轄引文 %d 枚（省略號已拆）｜命中 %d｜查無 %d｜四字以下不判 %d｜他典豁免 %d 枚" % (
    tot, ok, bad, short, other))
print(u"查無者逐枚（行號・粗體與否・原形・該行首四十字）：")
for n, q, bold, ctx in MISS:
    print(u"  L%-5d〔%s〕%s" % (n, u"粗體逐字" if bold else u"plain白話", q))
    print(u"        行首：%s" % ctx)
print(u"\n== 粗體軸（本書以粗體表逐字律文之自制）==")
print(u"查無之中粗體者 %d 枚・plain 者 %d 枚" % (
    sum(1 for r in MISS if r[2]), sum(1 for r in MISS if not r[2])))