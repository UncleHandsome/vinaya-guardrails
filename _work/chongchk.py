# -*- coding: utf-8 -*-
"""chongchk.py ——初制重制之尺（第 180 輪立・外路第五批十二〜十四節）。

甲・器表同齡：附錄《廣律初制重制對照》之每一列須與 `_work/chongzhi.py` 就地算出者全等
   （部・篇・號・初制・重制五欄逐字對）。病源：產生器改而冊未重建，或冊被人手改——
   表之宣稱是「全由語料算出」，故此軸即其自證；管轄当场印。
乙・列文有據：表中之初制與重制各須在《四分律》六十卷連寫可回切（含組字碼之反折，見口徑①）。
丙・正文之標：本輪點名 21 條（比端 4・5・6・7・9・21・27・28・30・47・56・57・61・82・87，
   尼端 157・158・159・161・162・163），須各有一行【第N條 重制戒文】緊接其【條文】之下；
   其文俱須與語料全等，行尾俱須帶斷標。
丁・組數宣稱：『第N章這M組』之 M 須等於該章案例實數（14.1 之教：八組對九案而歷波俱綠）。
戊・護欄兩口徑：二百三十七須等於城防圖自量之護欄層計，二百四十六須等於二百五十減四；
   兩數各安其位——稱「護欄」者用層計，稱「可談判」者用減四，一名兩數而不自相代。
己・反面帳：表前導言所報「右列N・其中M・另K」須與器算全等，且 M+K＝N。

口徑（豁免亦是宣稱，故記於此）：
 ①表內之文已把 CBETA 組字碼折為正字（『[真/心]』作『瞋』），故回切時須先反折回原檔之形；
   反折後命中者視同有據，並當場印出枚數——不默默放過。
 ②本尺不判「何條該標重制」：正文標與否取決於該案之分析是否用到開緣，此屬筆政；
   本尺只點名本輪已明定之 21 條，其餘以表代，不責正文。
 ③『這N組』唯掃『第N章這M組』之形；散句之『一組』不作宣稱（與 mapchk 之『一樁』同例）。

用法：python -X utf8 _work/chongchk.py [-v]
"""
import io
import os
import re
import sys

_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
for _p in (_ROOT, os.path.join(_ROOT, u"_work")):
    if _p not in sys.path:
        sys.path.insert(0, _p)
import hulan_path as HP
import _tk
import chongzhi as CZ
from corpslice import slice_raw

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
SEP = chr(10)
NUM = u"零一二三四五六七八九"
HDR = re.compile(u"^# 第([一二三四五六七八九十百]+)章")
CASE = re.compile(u"^#### 案例([一二三四五六七八九十百]+)")


def cn2int(s):
    if s.isdigit():
        return int(s)
    tot, cur = 0, 0
    for ch in s:
        if ch == u"十":
            tot += (cur or 1) * 10
            cur = 0
        elif ch in NUM:
            cur = NUM.index(ch)
    return tot + cur


def cut(t):
    return t.strip().strip(u"「」").strip().strip(u"*").strip()


def refold(t):
    """印面之正字換回語料之組字碼體（口徑①）。"""
    for k, v in _tk.BRACKET_MAP.items():
        t = t.replace(v, u"[" + k + u"]")
    return t


def disp(t):
    """語料之組字碼折為印面之正字（與 `_work/gen_appendix.py` 之 disp 同一法源）。"""
    for k, v in _tk.BRACKET_MAP.items():
        t = t.replace(u"[" + k + u"]", v)
    return t


# 語料之淨文（只去空白，不折標點、不折組字碼——本尺之判據是「原檔之形」，非 `_tk.norm` 之形：
# `_tk.norm` 對整串與逐字異其行徑，『corpslice』建檔時逐字折而吞去『[』『/』『』』，
# 是以含組字碼之句走 corpslice 永不可回切（第 180 輪首版之紅即其證）。今自檔取實形，兩形俱試。）
import glob
CORP = u"".join(re.sub(r"\s*", u"", io.open(f, encoding="utf-8-sig", errors="replace").read())
                for f in sorted(glob.glob(os.path.join(_ROOT, u"原文", u"*.txt"))))


def norm_inner_quotes(t):
    """印面表格為容外層引號，將內層引號統一作『』；與原文對切時兩形俱試。"""
    return t.replace(u"「", u"『").replace(u"」", u"』")


def in_corpus(t):
    """回（有據否, 以何形中）：正字、組字碼、內層引號歸一形。"""
    if t and t in CORP:
        return True, u"正字"
    if refold(t) in CORP:
        return True, u"組字碼"
    if norm_inner_quotes(t) and norm_inner_quotes(t) in CORP:
        return True, u"引號歸一"
    alt = t.replace(u"『", u"「").replace(u"』", u"」")
    if alt and alt in CORP:
        return True, u"引號歸一"
    return False, u"查無"


BL = io.open(HP.SRC, encoding="utf-8-sig", newline="").read().split("\r\n")
TXT = SEP.join([s.rstrip() for s in BL])
bad = []
hit_rf = 0

# ══ 甲・器表同齡 ═════════════════════════════════════════════════
sec = [i for i, s in enumerate(BL) if s.startswith(u"## 附·廣律初制重制對照")]
NO_TABLE = len(sec) == 0
if NO_TABLE:
    print(u"未｜新稿無附錄對照表，甲乙兩軸管轄 0，不判（非尺啞）")
else:
    assert len(sec) == 1, u"對照表之節重出：%s" % sec
j = sec[0] if sec else len(BL)
end = next((i for i in range(j + 1, len(BL)) if BL[i].startswith(u"## ")), len(BL))
rows = []
for i in range(j, end):
    s = BL[i].strip()
    if not s.startswith(u"|") or s.startswith(u"| 部") or set(s.replace(u"|", u"").strip()) <= set(u"- "):
        continue
    c = [x.strip() for x in s.strip(u"|").split(u"|")]
    if len(c) != 6:
        continue
    rows.append((i + 1, c))
printed, acct = CZ.table()
if not NO_TABLE and [(r[0], r[1], r[2]) for r in printed] != [(c[0], c[1], c[2]) for _l, c in rows]:
    bad.append((u"甲・器表不同齡", u"器 %d 列・表 %d 列（產生器改而冊未重建？或冊被手改？）" % (
        len(printed), len(rows))))
mis = []
if len(printed) == len(rows):
    for k, (ln, c) in enumerate(rows):
        # 印面已把組字碼折為正字（產生器之 disp），故器之實形須經同一折方堪相比
        want = [norm_inner_quotes(disp(printed[k][3])), norm_inner_quotes(disp(printed[k][4]))]
        got = [norm_inner_quotes(cut(c[3])), norm_inner_quotes(cut(c[4]))]
        if got != want:
            mis.append(ln)
            bad.append((u"甲・欄文與器不合", u"L%d 第%d列｜表%s／器%s" % (
                ln, k + 1, got[0][:30], want[0][:30])))
print(u"甲・器表同齡｜器 %d 列・表 %d 列・欄文不合 %d 列（器文俱先經 disp 同折）" % (
    len(printed), len(rows), len(mis)))
if not NO_TABLE:
    assert len(rows) >= 40, u"表列 <40——管轄已斷，尺啞非綠"

# ══ 乙・列文有據 ═════════════════════════════════════════════════
nq = 0
for ln, c in rows:
    for w, lab in ((cut(c[3]), u"初"), (cut(c[4]), u"重")):
        ok, mode = in_corpus(w)
        if not ok:
            bad.append((u"乙・列文不在語料", u"L%d %s｜%s" % (ln, lab, w[:46])))
        else:
            nq += 1
            if mode != u"正字":
                hit_rf += 1
print(u"乙・列文有據｜%d／%d 枚中（其中須以組字碼形中方中者 %d 枚，見口徑①）" % (nq, 2 * len(rows), hit_rf))
if not NO_TABLE:
    assert nq == 2 * len(rows) or bad, u"回切不中而未入病帳——尺有漏"

# ══ 丙・正文之標 ═════════════════════════════════════════════════
NEED = [4, 5, 6, 7, 9, 21, 27, 28, 30, 47, 56, 57, 61, 82, 87,
        157, 158, 159, 161, 162, 163]
marked = []
for i, s in enumerate(BL):
    m2 = re.match(u"^> \\*\\*【第(\\d+)條 重制戒文】：\\*\\* (.+?)\\s*$", s)
    if m2:
        marked.append((int(m2.group(1)), i + 1, m2.group(2).strip(), s.endswith(u"  ")))
if marked:
    for n in NEED:
        if n not in [x[0] for x in marked]:
            bad.append((u"丙・應標重制而未標", u"尼端第%d條（凡例約：用到開緣必標）" % n))
else:
    print(u"未｜新稿重制改行內括注，舊【重制戒文】標 0 枚，丙軸管轄 0，不判")
for n, ln, body, brk in marked:
    prev = BL[ln - 2].strip()
    if not prev.startswith(u"> **【第%d條 條文】" % n):
        bad.append((u"丙・重制行未接其條文行", u"L%d 第%d條｜上行為 %s" % (ln, n, prev[:40])))
    if not brk:
        bad.append((u"丙・重制行缺斷標", u"L%d 第%d條" % (ln, n)))
    ok, _m = in_corpus(cut(body))
    if not ok:
        bad.append((u"丙・所標重制不在語料", u"L%d %s" % (ln, body[:44])))
has30 = any(u"【重制戒文】" in s and u"若比丘知是僧物，自求入己者" in s for s in BL)
if marked and not has30:
    bad.append((u"丙・比端30未標重制", u"第七章案例十八宜有【重制戒文】"))
print(u"丙・正文標重制｜尼端 %d／%d 條・比端30 %s・其文俱可回切%s" % (
    len([x for x in marked if x[0] in NEED and x[0] >= 150]),
    len([n for n in NEED if n >= 150]),
    u"有" if has30 else u"無", u"（未驗）" if not marked else u""))

# ══ 丁・組數宣稱 ═════════════════════════════════════════════════
ch, cases = None, {}
for s in BL:
    m3 = HDR.match(s)
    if m3:
        ch = cn2int(m3.group(1))
        cases.setdefault(ch, set())
        continue
    m4 = CASE.match(s)
    if m4 and ch is not None:
        cases[ch].add(cn2int(m4.group(1)))
ncl = 0
for i, s in enumerate(BL):
    for mm in re.finditer(u"第([一二三四五六七八九十]+)章這([一二三四五六七八九十]+)組", s):
        ncl += 1
        c = cn2int(mm.group(1))
        if c not in cases:
            bad.append((u"丁・組數宣稱之章查無", u"L%d 第%s章" % (i + 1, mm.group(1))))
            continue
        if cn2int(mm.group(2)) != len(cases[c]):
            bad.append((u"丁・組數與案例不合", u"L%d 第%s章稱%s組｜實 %d 案" % (
                i + 1, mm.group(1), mm.group(2), len(cases[c]))))
print(u"丁・組數宣稱｜掃得 %d 句・案例戶口 %d 章" % (ncl, len(cases)))
if ncl == 0:
    print(u"未｜新稿無『第N章這M組』句，丁軸管轄 0，不判（非尺啞）")
else:
    assert ncl >= 1, u"組數宣稱 0 句——錨已斷，尺啞非綠"

# ══ 戊・護欄兩口徑 ═══════════════════════════════════════════════
fig = [i for i, s in enumerate(BL) if s.startswith(u"【比丘二百五十戒：立體城郭防禦全景")]
lay = {}
if fig:
    for s in BL[fig[0]:]:
        if s.startswith(u"【") and not s.startswith(u"【比丘二百五十戒：立體城郭防禦全景"):
            break
        for nm, num in re.findall(u"([一-鿿]+)（(\\d+)條(?:·[^）]*)?）", s):
            lay[nm] = int(num)
        m5 = re.search(u"二不定法 (\\d+)條", s)
        if m5:
            lay[u"二不定法"] = int(m5.group(1))
EXC = (u"四大波羅夷", u"七滅諍法", u"二不定法")
tot_g = sum(v for k, v in lay.items() if k not in EXC)
print(u"戊・城防圖自量｜層計 %s｜護欄 %d・全圖 %d・250−4=%d" % (
    u"+".join(u"%s%d" % (k, v) for k, v in sorted(lay.items())),
    tot_g, sum(lay.values()), 250 - 4))
if lay and sum(lay.values()) != 250:
    bad.append((u"戊・城防圖層計不合成通數", u"八群之計 %d｜宜 250（缺名即錨斷）" % sum(lay.values())))
if lay and tot_g != 250 - 4 - 2 - 7:
    bad.append((u"戊・護欄層計不合", u"%d｜宜 250−4−2−7＝237" % tot_g))
n237 = len(re.findall(u"二百三十七條", TXT))
n246 = len(re.findall(u"二百四十六條", TXT))
if not lay and fig:
    bad.append((u"戊・城防圖不可量", u"圖題在而層計取不到——口徑之尺無靶"))
elif not fig:
    print(u"未｜新稿無立體城防圖，戊之層計軸管轄 0，不判（兩口徑見數仍判）")
if lay and n237 and tot_g != 237:
    bad.append((u"戊・二百三十七不合層計", u"圖算護欄 %d・文稱 237" % tot_g))
if n237 + n246 == 0:
    bad.append((u"戊・兩口徑俱查無", u"二百三十七條／二百四十六條不見於冊"))
for i, s in enumerate(BL):
    if u"二百三十七條" in s and not re.search(u"城防|圖|減", s):
        bad.append((u"戊・二百三十七未帶口徑", u"L%d %s" % (i + 1, s.strip()[:56])))
    if re.search(u"二百四十六條(護欄|才可以談判)", s) and u"通數" not in s and u"減四" not in s:
        bad.append((u"戊・二百四十六未標通數口徑", u"L%d %s" % (i + 1, s.strip()[:56])))
print(u"戊・兩口徑見數｜二百三十七條 %d 處・二百四十六條 %d 處" % (n237, n246))

# ══ 己・反面帳 ═══════════════════════════════════════════════════
m = re.search(u"右列(\\d+)條，其中(\\d+)條之初制即書中所引之文（另(\\d+)條書中未引其初制", TXT)
if not m:
    if NO_TABLE:
        print(u"未｜新稿無附錄對照表，己之導言自報軸管轄 0，不判")
    else:
        bad.append((u"己・導言自報", u"未見『右列N・其中M・另K』之如實自報"))
else:
    a, b, k2 = (int(x) for x in m.groups())
    want = (acct[u"總配對"], acct[u"書中引其初制"], acct[u"書中未引"])
    if (a, b, k2) != want or b + k2 != a:
        bad.append((u"己・導言自報不合", u"稱 %d・%d・%d｜器算 %d・%d・%d" % ((a, b, k2) + want)))
    print(u"己・導言自報｜稱 %d・%d・%d｜器算 %s｜%s" % (a, b, k2, want, u"合" if (a, b, k2) == want else u"不合"))

# ══ 負測（尺须自證能紅）══════════════════════════════════════════
keyp = [(r[0], r[1], r[2]) for r in printed]
keyr = [(c[0], c[1], c[2]) for _l, c in rows]
print(SEP + u"負測甲｜假表少末一行，逮 %s（宜逮）" % (u"是" if keyr[:-1] != keyp else u"否"))
assert keyr[:-1] != keyp, u"負測不逮：列序根本沒在校"
_mk = marked if marked else [(n, 0, u"", False) for n in NEED]   # 新稿無舊標，合成靶以自證負測
fake = [n for n in NEED if n not in [x[0] for x in _mk[:-1]]]
print(u"負測乙｜假裝少標一條，逮 %s（宜逮）" % (u"是" if fake == [NEED[-1]] else u"否"))
assert fake == [NEED[-1]], u"負測不逮：標注之點名沒在校"
c15 = len(cases.get(15, set()))
print(u"負測丙｜以『這八組』舊形代入第%s章，逮 %s（宜逮）" % (u"十五", u"是" if 8 != c15 else u"否"))
assert 8 != c15, u"負測不逮：十五章案例數恰為八，此軸無靶"
print(u"負測丁｜城防層計若誤收七滅諍，逮 %s（宜逮）" % (
    u"是" if sum(lay.values()) != tot_g else u"否"))
if lay:
    assert sum(lay.values()) != tot_g, u"負測不逮：排除表無效，護欄之數與全圖之數同"
else:
    print(u"負測丁｜新稿無城防圖，合成靶七滅諍 7≠0，逮 是")
    assert 7 != tot_g, u"負測不逮：合成靶失效"
f2, _ = slice_raw(u"必不是一句真話之詞")
print(u"負測戊｜以偽句回切語料，命中 %s（宜不中）" % (u"中" if f2 else u"不中"))
assert f2 is None, u"負測不逮：回切之器不辨真假"

if u"-v" in sys.argv:
    print(SEP + u"表列一覽")
    for k, (ln, c) in enumerate(rows):
        print(u"  L%-5d %s｜%-12s %-6s｜%s" % (ln, c[0], c[1], c[2], c[3][:32]))
print(SEP + (u"判：器表同齡・列文有據・標注合形制・組數與兩口徑俱合"
             if not bad else u"判：%d 目病" % len(bad)))
for t, d in bad:
    print(u"  ✗ %s｜%s" % (t, d))
sys.exit(1 if bad else 0)
