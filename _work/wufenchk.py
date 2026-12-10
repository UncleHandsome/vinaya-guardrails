# -*- coding: utf-8 -*-
"""第 24 尺：化地部鏡像之引文核（《五分律》語料）。

管轄三目：
子・【化地部鏡像…】塊內之「」引文（折標點後 ≥10 字者）——每一段須為《五分律》三十卷之連寫子串
    （以「……」分段）；否則紅並點名。
丑・《十一線地圖》第十一線（兩典對照）之跨典行——第二欄所稱「卷X」須真為該案例鏡像引文之所在卷：
    取該案例之【化地部鏡像】塊、「」引文 ≥6 字者，逐一按卷核之；所稱之卷不在其中者紅，
    且該案例無鏡可核者亦紅（索引不得空指）。此目之縫：卷次非自成之宣稱，皆由引文之實位反查。
寅・鏡像塊內自稱卷次者（如「卷第八」）——其卷須為該塊某段引文（≥6 字，與丑同門檻）所在之卷；
    稱卷而不合者紅。此目與丑同法：稱卷之真偽，只以引文之實位判，不以印象判。
    第 106 輪起，二十二塊俱標卷，故此目之管轄即全部鏡像（原只七塊）。
卯・鏡像塊內「」短引（折標點後 4–9 字者）——須見於《五分律》或《四分律》之一；
    兩典俱無者紅（短引不得以自撰之語冒充引文）。本書自標之記法（「此形在此律 0 見」）入豁免，
    逐條記由並印出人數。口徑：≥10 字者歸子目（只認五分律），故本目不重複管之。
辰・鏡像塊內之專名（人名・城名・國名），須與塊內引文同段共見（第 129 輪立，名單・異形俱在
    共器 `propernames`，與 pentachk 之午目同帳，不兩抄）。立尺之由：《五分律》通篇作「調達」，
    全典 0 見「提婆達多」——敘事之異名須有帳，不然「各從其語」之凡例無從落地。
    塊內無可定位之引文者報「未置」，不判亦不混入綠。
巳・鏡像塊內以『』引《四分律》者（折標點後 ≥6 字）——須為四分律六十卷之連寫子串。
    立尺之由：子・卯二目只掃「」之形（彼形屬五分），pentachk 之管轄又只及多棱鏡塊；
    故鏡像塊中「以『』引本律」之文，向來無尺（第 131 輪通讀 22 塊時始查此縫，今有據 3 段）。
說明：此欄之引文不加粗體——粗體＋引號之形仍專屬《四分律》，由 hlchk 之戊・壬兩軸守之；
      本尺只守「五分律之文不得出五分律之外」，與四分律語料兩不相混。
用法：python -X utf8 _work/wufenchk.py [-v] [--book PATH]（--book 供負測，不寫檔）
"""
import io
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, "_work"))
import hulan_path as HP
import wufen
import _tk

VINA = _tk.VINAYA

ARGS = sys.argv[1:]
BOOK = HP.SRC
if u"--book" in ARGS:
    BOOK = ARGS[ARGS.index(u"--book") + 1]
VERBOSE = u"-v" in ARGS
L = io.open(BOOK, encoding="utf-8", newline="").read().split(u"\r\n")
S = u"零一二三四五六七八九"


def cn2int(s):
    s = s.strip()
    if s.isdigit():
        return int(s)
    tot, cur = 0, 0
    for ch in s:
        if ch == u"百":
            tot += (cur or 1) * 100
            cur = 0
        elif ch == u"十":
            tot += (cur or 1) * 10
            cur = 0
        elif ch in S:
            cur = S.index(ch)
    return tot + cur


# ── 卷別索引：以卷題行切三十卷（卷題之形如「五分律卷第二(彌沙塞)」，不作字面依賴）──
VRE = re.compile(u"(?m)^.{0,6}卷[第]?[一二三四五六七八九十]+.{0,12}$")
VOLS = []
for _f in sorted(os.listdir(os.path.join(ROOT, u"五分律"))):
    if not _f.endswith(u".txt"):
        continue
    _t = io.open(os.path.join(ROOT, u"五分律", _f), encoding="utf-8").read()
    _cuts = [0] + [m.start() for m in VRE.finditer(_t) if m.start() > 0]
    for _k in range(len(_cuts)):
        _j = _cuts[_k + 1] if _k + 1 < len(_cuts) else len(_t)
        VOLS.append(wufen.norm(_t[_cuts[_k]:_j]))
assert len(VOLS) >= 30, u"卷別索引 %d 卷（宜 30）" % len(VOLS)
VOLS = VOLS[:30]


def vols_of(q):
    n = wufen.norm(q)
    return {i + 1 for i, v in enumerate(VOLS) if n in v}


# ── 子：鏡像引文 ────────────────────────────────────────────────
blocks = []
cur = None
for i, l in enumerate(L):
    if l.startswith(u"> **【化地部鏡像"):
        cur = [i + 1, []]
        blocks.append(cur)
    elif cur is not None and not l.startswith(u">"):
        cur = None
    if cur is not None and l.startswith(u">"):
        cur[1].append(l)

n_q = n_bad = 0
bad = []
for ln, lines in blocks:
    for m in re.finditer(u"「([^」]+)」", u"".join(lines)):
        q = m.group(1)
        if len(wufen.norm(q)) < 10:
            continue
        n_q += 1
        if not wufen.has(q):
            n_bad += 1
            bad.append((ln, q[:44]))
print(u"子 化地部鏡像：%d 塊・引文 %d 段入閘（五分律無據 %d）" % (len(blocks), n_q, n_bad))


# ── 丑：第十一線之跨典行，卷次須合鏡像引文之實位 ────────────────────
def span(ch, case):
    a, cur = None, None
    for i, s in enumerate(L):
        mm = re.match(u"^# 第([一二三四五六七八九十]+)章", s)
        if mm:
            if a is not None:
                return a, i
            cur = mm.group(1)
            continue
        if a is None:
            if cur == ch and re.match(u"^#### 案例%s[：:]" % case, s):
                a = i
        elif re.match(u"^#{1,4} ", s):
            return a, i
    return a, len(L)


def quotes_in(ch, case):
    a, b = span(ch, case)
    if a is None:
        return None
    qs = []
    for s in L[a:b]:
        if s.startswith(u"> **【化地部鏡像"):
            qs += re.findall(u"「([^」]+)」", s)
    return qs


XROW = re.compile(u"^\\| 第([一二三四五六七八九十]+)章案例([一二三四五六七八九十]+) \\| 卷[第]?([一二三四五六七八九十]+)")
x_in = x_bad = 0
xbad = []
try:
    x0 = next(i for i, s in enumerate(L) if s.startswith(u"## 十一、"))
    x1 = next(i for i in range(x0 + 1, len(L)) if L[i].startswith(u"## ") or L[i].startswith(u"# "))
except StopIteration:
    x0 = x1 = None
if x0 is not None:
    for i in range(x0, x1):
        m = XROW.match(L[i])
        if not m:
            continue
        x_in += 1
        ch, case, vol = m.group(1), m.group(2), cn2int(m.group(3))
        qs = quotes_in(ch, case)
        if qs is None:
            x_bad += 1
            xbad.append((i + 1, u"案例查無：第%s章案例%s" % (ch, case)))
            continue
        hits = [q for q in qs if len(wufen.norm(q)) >= 6]
        if not hits:
            x_bad += 1
            xbad.append((i + 1, u"無鏡可核：第%s章案例%s" % (ch, case)))
            continue
        got = set()
        for q in hits:
            got |= vols_of(q)
        if vol not in got:
            x_bad += 1
            xbad.append((i + 1, u"卷次不合：稱卷%s｜引文實見卷%s" % (
                cn2int(m.group(3)), u"、".join(str(x) for x in sorted(got)) or u"無")))
print(u"丑 十一線跨典：%d 行入閘（卷次不符或無鏡可核 %d）" % (x_in, x_bad))


# ── 寅：鏡像塊內自稱卷次者，其卷須為該塊某段引文之實卷 ──────────────
b_in = b_bad = 0
bbad = []
for ln, lines in blocks:
    txt = u"".join(lines)
    # 第 211 輪：塊內《四分律》卷次不可冒充五分鏡像之自稱卷（治尺）。
    stated = {cn2int(x) for x in re.findall(
        u"(?:五分律|該典|彼律|此律)[^卷]{0,6}卷[第]?([一二三四五六七八九十]+)", txt)}
    if not stated:
        continue
    b_in += 1
    got = set()
    for q in re.findall(u"「([^」]+)」", txt):
        if len(wufen.norm(q)) >= 6:
            got |= vols_of(q)
    miss = stated - got
    if miss:
        b_bad += 1
        bbad.append((ln, u"稱卷 %s｜引文實見 %s" % (
            u"、".join(str(x) for x in sorted(miss)),
            u"、".join(str(x) for x in sorted(got)) or u"無")))
print(u"寅 鏡像稱卷：%d 塊入閘（稱卷不合 %d）" % (b_in, b_bad))


# ── 卯：短引（4–9 字）須見於兩典之一 ───────────────────────────
SHORT_EXEMPT = [
    (u"此形在此律 0 見", u"本書自標之記法（工具輸出），非兩典之文"),
    # 第 211 輪：以下皆本書自撰之概念名／現代概括／他典名相，非五分或四分逐字引文。
    (u"得已便瘥", u"書中撮述病情緩解，非兩典逐字（五分律作『得已便差』，括號內之自述）"),
    (u"草木頭不著酒入口", u"書中概括四分律嚴牆之語，非五分逐字"),
    (u"相互迴轉輸送", u"書中現代概括語，非兩典之文"),
    (u"身體機能條件", u"書中現代概括語，非兩典之文"),
    (u"來歷背景考察", u"書中現代概括語，非兩典之文"),
    (u"七百結集", u"史事名相，非兩典逐字引文"),
    (u"隨方毘尼", u"書中明標『後世所稱』，他典名相，非兩典逐字"),
    (u"原則守成", u"書中自撰之對比概念名，非兩典之文"),
    (u"方土應變", u"書中自撰之對比概念名，非兩典之文"),
]
s_in = s_bad = s_ex = 0
sbad = []
for ln, lines in blocks:
    for q in re.findall(u"「([^」]+)」", u"".join(lines)):
        nn = wufen.norm(q)
        if not (4 <= len(nn) < 10):
            continue
        s_in += 1
        if wufen.has(q) or nn in VINA:
            continue
        if any(x[0] in q for x in SHORT_EXEMPT):
            s_ex += 1
            continue
        s_bad += 1
        sbad.append((ln, q[:24]))
print(u"卯 短引：%d 段入閘（兩典俱無 %d・豁免 %d）" % (s_in, s_bad, s_ex))

# ── 辰・鏡像塊內之專名，須與塊內引文同段共見（第 129 輪立，名單在共器 propernames）──
import propernames as PN
c_in = c_bad = c_un = 0
cbad = []
for ln, lines in blocks:
    txt = u"".join(lines)
    qs = [q for q in re.findall(u"「([^」]+)」", txt) if len(wufen.norm(q)) >= 6]
    n, miss, un = PN.cooccur(u"五分", txt, qs)
    c_in += n
    c_un += un
    if miss:
        c_bad += 1
        cbad.append((ln, u"窗內不見：%s｜引文可定位 %d 段" % (u"、".join(miss), len(qs))))
    elif un:
        cbad.append((ln, u"未置（塊內無可定位之引文）・名 %d 枚" % n))
print(u"辰 鏡像專名：%d 枚入閘（同段無據 %d・未置 %d）" % (c_in, c_bad, c_un))

# ── 巳・鏡像塊內以『』引《四分律》者（第 131 輪立：此向之久無尺——子卯只認「」，pentachk 只管面）──
e_in = e_bad = 0
ebad = []
for ln, lines in blocks:
    for q in re.findall(u"『([^』]+)』", u"".join(lines)):
        nq = _tk.norm(q)
        if len(nq) < 6:
            continue
        e_in += 1
        if nq not in VINA:
            e_bad += 1
            ebad.append((ln, q[:34]))
print(u"巳 鏡像引四分：%d 段入閘（四分無據 %d）" % (e_in, e_bad))
if VERBOSE:
    for ln, q in bad:
        print(u"    × L%d｜%s" % (ln, q))
    for ln, q in xbad:
        print(u"    × L%d｜%s" % (ln, q))
    for ln, q in bbad:
        print(u"    × L%d｜%s" % (ln, q))
    for ln, q in sbad:
        print(u"    × L%d｜%s" % (ln, q))
    for ln, w in cbad:
        print(u"    × L%d｜辰｜%s" % (ln, w))
    for ln, q in ebad:
        print(u"    × L%d｜巳｜四分無據：%s" % (ln, q))
    for _k, _w in SHORT_EXEMPT:
        print(u"    豁免｜%s｜%s" % (_k, _w))
# ── 未・鏡像索引之覆蓋（第 169 輪立）────────────────────────────
# 病源：附錄對勘專題之索引原為手抄十列，其後新立之鏡不入表，正文 23 面而表只 10。
# 諸尺只管引文之真偽，無一管「索引是否收全」——今立此軸：面數與列數須等，題名須逐一對合。
_ap = next((i for i, x in enumerate(L) if x.startswith(u"# 附錄")), len(L))
_no_apx = (_ap == len(L))   # 新稿無附錄對勘索引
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
if not _no_apx and len(_faces) != len(_rows):
    u_bad.append(u"索引列數 %d ≠ 正文面數 %d" % (len(_rows), len(_faces)))
_miss = [] if _no_apx else [t for _l, t in _faces if t not in _rows]
_ghost = [] if _no_apx else [t for t in _rows if t not in [t2 for _l, t2 in _faces]]
if _miss:
    u_bad.append(u"索引漏面：%s" % u"、".join(_miss))
if _ghost:
    u_bad.append(u"索引幽靈：%s" % u"、".join(_ghost))
print(u"未 鏡像索引｜正文 %d 面・索引 %d 列｜漏 %d・幽靈 %d"
      % (len(_faces), len(_rows), len(_miss), len(_ghost)))
if _no_apx:
    print(u"未｜新稿無附錄對勘索引，管轄 0，此軸不判（非尺啞）")
else:
    assert len(_faces) > 0 and len(_rows) > 0, u"未軸管轄一側為 0，尺啞非綠"
for x in u_bad:
    print(u"    × 未｜%s" % x)
if not _no_apx and u"--negtest" in sys.argv:
    _fake_rows = _rows[:-1]
    _hit = len(_fake_rows) != len(_faces)
    print(u"負測・未｜削去索引末列，逮 %s（宜逮）" % (u"是" if _hit else u"否"))
    assert _hit, u"未軸負測未逮"

sys.exit(1 if (n_bad or x_bad or b_bad or s_bad or c_bad or e_bad or u_bad) else 0)
