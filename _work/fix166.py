# -*- coding: utf-8 -*-
"""第 166 輪：①附錄題記登記之腳本路徑洩漏（外路報告②）——法源留在程式註解，不上印面
②附錄乙部補三篇 115 號（外路報告③）：比丘未別宣者留號、比丘尼未別宣者刪篇，是雙重體例。
   今依語料補八提舍尼 8・百眾學 100・七滅諍 7，乙部遂 348 號、兩部合 598 號，
   與正文既稱之『三百四十八』『五百九十八』通數全同，『列盡兩部戒本之每一條』一語乃真。
   三篇之文與名俱自語料取，不手打：尼提舍尼唯別宣乞酥一條，餘七合宣『如乞酥無異』；
   眾學則律自云『下眾學戒與大僧戒無異，故不出耳』。
用法：python -X utf8 _work/fix166.py [--go]
"""
import io
import os
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GO = u"--go" in sys.argv

# ── ① hlregister：印面不出腳本路徑 ────────────────────────────────
HR = os.path.join(ROOT, u"_work", u"hlregister.py")
h = io.open(HR, encoding="utf-8").read()
HA = u"本節由 `_work/gen_appendix.py`（算於 `_work/hlregister.py`）自正文實算："
HB = u"本節自正文實算："
assert h.count(HA) == 1, h.count(HA)
h2 = h.replace(HA, HB)
print(u"【①尺】hlregister：印面除腳本路徑二枚（法源改記於程式註解）")
HC = u"def section("
assert h2.count(HC) == 1
h2 = h2.replace(HC, u"# 第 166 輪：印面不出 `_work/…` 之徑（外路報告②）——法源即本檔與 gen_appendix，記此不上印面。\n" + HC)

# ── ② gen_appendix：乙部補三篇 ────────────────────────────────────
GA = os.path.join(ROOT, u"_work", u"gen_appendix.py")
g = io.open(GA, encoding="utf-8").read()

# (a) 語料抽取之助手，置於 mie_names 之後
ANCH_A = u"def _sum_line():\n"
assert g.count(ANCH_A) == 1
HELP = u'''def ni_extra():
    """尼端三篇之文與名，俱自語料取（第 166 輪）：
       八提舍尼唯別宣第一條，餘七合宣；百眾學與七滅諍律自云與大僧無異而不出其文。
       名與次第一律取語料之合宣句，不手打——手打必與律異次。"""
    s = corpus(u"22-30")
    K, E = u"欲說戒者當如是說：", u"是法名悔過法。"
    e = s.find(E)
    assert e > 0, u"尼悔過法之結句不可得"
    b = s.rfind(K, 0, e)
    assert b > 0, u"尼悔過法之宣說不可得"
    first = s[b + len(K):e + len(E)]
    m = re.search(u"(乞油[^\\n]*?如乞酥無異。)", s)
    assert m, u"尼悔過法之合宣句不可得"
    quote = m.group(1)
    names = [u"乞酥"] + [x.lstrip(u"若") for x in re.split(u"[，、]", quote.split(u"，如乞酥無異")[0])]
    assert len(names) == 8, names
    m2 = re.search(u"下眾學戒與大僧戒無異，故不出耳", s)
    assert m2, u"尼眾學之按語不可得"
    return first, names, quote, m2.group(0)


NI_FIRST, NI_NAMES, NI_QUOTE, NI_ZX = ni_extra()
NI_PLAN = [(u"八提舍尼（波羅提提舍尼）", 8), (u"百眾學法（式叉迦羅尼）", 100), (u"七滅諍法", 7)]


def ni_tail():
    """乙部之殿三篇（第 166 輪）：律於尼端無文可抄者，仍列其號以存戒本之全——
       甲部百眾學之未別宣者既留號，乙部自不得獨刪，否則一表兩制。"""
    out = [u"## 乙、比丘尼戒本：八提舍尼（波羅提提舍尼）（戒本 8 條，律文別宣 1 條｜其第2～8號律文合宣）", u"",
           u"律於尼端唯別宣第一條，餘七條合宣云：「%s」故第2～8號但列其名，不強造戒文。" % NI_QUOTE, u""]
    out.append(u"1. 「%s」　｜書中：－" % inner_q(disp(NI_FIRST)))
    out += [u"%d. %s（律文合見前條，未別宣）　｜書中：－" % (i, x)
            for i, x in enumerate(NI_NAMES[1:], 2)]
    out += [u"", u"## 乙、比丘尼戒本：百眾學法（式叉迦羅尼）（戒本 100 條，律文別宣 0 條｜律云與大僧戒無異）", u"",
            u"律於尼端不出其文，但云：「%s。」故本表仍列其 100 號以存戒本之全，"
            u"其文見甲部百眾學法同號；落點不另指（與前部共通之條，例同上）。" % NI_ZX, u"",
            u"1～100. （律云與大僧戒無異，故不出；其文見甲部同篇）　｜書中：－", u"",
            u"## 乙、比丘尼戒本：七滅諍法（戒本 7 條，律於尼端不出其文）", u"",
            u"七名與次第一依甲部（戒本宣告句之七番）；律於尼端既不出其文，落點亦不另指。", u""]
    out += [u"%d. %s　｜書中：－" % (i, x) for i, x in enumerate(滅諍, 1)]
    out.append(u"")
    return out


'''
g2 = g.replace(ANCH_A, HELP + ANCH_A)

# (b) _sum_line 计入三篇
A_B = u'''    tot = sum(p[4] for p in PLAN) + len(滅諍)
    out = []
    for bu, nm in ((u"甲、比丘戒本", u"比丘"), (u"乙、比丘尼戒本", u"比丘尼")):
        ns = [p[4] for p in PLAN if p[0] == bu]
        if bu.startswith(u"甲"):
            ns.append(len(滅諍))
        out.append(u"%s %s＝%d 條" % (nm, u"＋".join(str(x) for x in ns), sum(ns)))
    return (u"%s，共 %d 號；比戒之數恰合『比丘二百五十戒』之通數（含二不定法）"
            % (u"、".join(out), tot), tot)'''
N_B = u'''    tot = sum(p[4] for p in PLAN) + len(滅諍) + sum(v for _k, v in NI_PLAN)
    out = []
    for bu, nm in ((u"甲、比丘戒本", u"比丘"), (u"乙、比丘尼戒本", u"比丘尼")):
        ns = [p[4] for p in PLAN if p[0] == bu]
        if bu.startswith(u"甲"):
            ns.append(len(滅諍))
        else:
            ns += [v for _k, v in NI_PLAN]
        out.append(u"%s %s＝%d 條" % (nm, u"＋".join(str(x) for x in ns), sum(ns)))
    return (u"%s，共 %d 號；兩部之數各合『比丘二百五十戒』（含二不定法）與『比丘尼三百四十八戒』之通數"
            % (u"、".join(out), tot), tot)'''
assert g2.count(A_B) == 1
g2 = g2.replace(A_B, N_B)

# (c) NITONG 之說明改寫（三篇今已入表）
A_C = u'''# 誦本之通數（非本表之法源）：比丘尼戒舊稱三百四十八條，其超出本表乙部之數者，
# 乃尼部之八悔過・百眾學・七滅諍——律於尼犍度但云如前而未別宣，本表故不另立號。
NITONG = [(u"八悔過（提舍尼）", 8), (u"百眾學法", 100), (u"七滅諍法", 7)]
_sum, _TOT = _sum_line()
_ni = sum(p[4] for p in PLAN if p[0].startswith(u"乙"))
_ja = sum(p[4] for p in PLAN if p[0].startswith(u"甲")) + len(滅諍)   # PLAN 之外別有一篇，與 _sum_line 同一口徑
_ni_extra = sum(v for _k, v in NITONG)
NI_TONG = _ni + _ni_extra
_TONG = (u"至通數之別：比丘二百五十，本表恰合（含二不定法）；比丘尼舊稱三百四十八，"
         u"本表乙部列 %d 號，其餘 %d 條即%s（＝%d＋%d＝%d），"
         u"此三者律於尼端之文多但云如前、不逐條別宣（尼端自結之悔過法，律別宣者唯『乞酥』一類），誦本方列其號——本表不另立號，非刪削，乃此文無句可抄。") % (
    _ni, _ni_extra, u"＋".join(u"%s%d" % (k, v) for k, v in NITONG), _ni, _ni_extra, NI_TONG)'''
N_C = u'''# 第 166 輪：尼端三篇（八提舍尼・百眾學・七滅諍）舊以「無句可抄」而不立號，
# 然甲部百眾學之未別宣者既留號，乙部獨刪即一表兩制（外路報告③，屬實）。今補其 115 號，
# 乙部遂 348、兩部合 598，與正文既稱之通數全同；無文者仍不強造戒文，但列號與其所依。
_sum, _TOT = _sum_line()
_ni = sum(p[4] for p in PLAN if p[0].startswith(u"乙")) + sum(v for _k, v in NI_PLAN)
_ja = sum(p[4] for p in PLAN if p[0].startswith(u"甲")) + len(滅諍)   # PLAN 之外別有一篇，與 _sum_line 同一口徑
_TONG = (u"至通數之合：比丘二百五十，本表恰合（含二不定法）；比丘尼三百四十八，本表亦恰合"
         u"（8＋17＋30＋178＋8＋100＋7＝%d）。兩部合 %d 號，與《四分律》戒本之通數全同。"
         u"惟須辨明：尼端之八提舍尼律唯別宣第一條，餘七合宣；百眾學與七滅諍則律自云與大僧無異而不出其文——"
         u"本表仍列其號以存戒本之全，非強造戒文，亦不以無文而刪號。凡無別宣者，其欄但記所依，"
         u"讀者按號求文，請回甲部同篇或該篇之首條。") % (_ni, _TOT)'''
assert g2.count(A_C) == 1
g2 = g2.replace(A_C, N_C)

# (d) 扉頁副題：兩部俱恰合，不復須「通稱…其考釋見次頁」
A_D = u'u"<p class=\\"ac2\\">甲、比丘戒本 %d 號　乙、比丘尼戒本 %d 號（通稱 348 條者，其考釋見次頁）　合 %d 號</p>"'
N_D = u'u"<p class=\\"ac2\\">甲、比丘戒本 %d 號　乙、比丘尼戒本 %d 號　合 %d 號</p>"'
assert g2.count(A_D) == 1, g2.count(A_D)
g2 = g2.replace(A_D, N_D)

# (e) 於乙部單提之後 emit 三篇
A_E = u'''        md += [u"%d. %s　｜書中：%s" % (mi, x, mie_ptr(x) or u"－") for mi, x in enumerate(滅諍, 1)]
        md.append(u"")'''
N_E = A_E + u'''
    if bu.startswith(u"乙") and u"一百七十八單提" in title:
        md += ni_tail()          # 乙部之殿三篇（第 166 輪補，體例與甲部齊）'''
assert g2.count(A_E) == 1
g2 = g2.replace(A_E, N_E)
print(u"【②產生器】gen_appendix：乙部補八提舍尼 8・百眾學 100・七滅諍 7（文與名俱自語料取）")

if GO:
    io.open(HR, "w", encoding="utf-8", newline=u"").write(h2)
    io.open(GA, "w", encoding="utf-8", newline=u"").write(g2)
    print(u"已寫入")