# -*- coding: utf-8 -*-
"""圍欄圖體檢：列出每段 ``` 圖之序號、所在章、源檔行範圍、格寬（寬字=2）、最長行。
用法：python -X utf8 _work/fence_audit.py [段序 ...]  → 不給段序只出清單，給段序則連內容一併吐出。
"""
import os as _hp_os, sys as _hp_sys; _hp_sys.path.insert(0, _hp_os.path.dirname(_hp_os.path.dirname(_hp_os.path.abspath(__file__)))); import hulan_path as HP  # hulan-path
import io
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "_print"))
from build_hulan import cw_units  # 格寬模型與印面同源，勿另立口徑  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
BOOK = HP.SRC
t = io.open(BOOK, encoding="utf-8", newline="").read()
lines = t.split("\r\n")
cw = cw_units


blocks, i, cur, chapter, sect = [], 0, None, "", ""
for ln, s in enumerate(lines, 1):
    if s.startswith("# ") and not s.startswith("##"):
        chapter = s[2:24]
    if s.startswith("### "):
        sect = s[4:].strip()
    if s.strip().startswith("```"):
        if cur is None:
            cur = [ln, None, [], chapter, sect]
        else:
            cur[1] = ln
            blocks.append(cur)
            cur = None
    elif cur is not None:
        cur[2].append(s)

want = [a for a in sys.argv[1:] if a.isdigit()]
print("源檔行數：%d｜圍欄段：%d" % (len(lines), len(blocks)))
print("%-4s %-6s %-6s %-42s %s" % ("序", "行", "格寬", "章", "最長行首字"))
for k, (a, b, body, chp, _sec0) in enumerate(blocks, 1):
    w = max(cw(x) for x in body) if body else 0
    wl = [x for x in body if cw(x) == w]
    flag = "★過寬" if w > 95 else ""
    print("%-4d %-6s %-6d %-42s %s %s" % (k, "%d-%d" % (a, b), w, chp, (wl[0][:34] if wl else ""), flag))
    if want and str(k) in want:
        for j, s in enumerate(body):
            print("        | %3d %s（%d）" % (a + 1 + j, s, cw(s)))
        print("        +------------------------")

# 號段無缺（第 83 輪立・外路第三十二報之線索）：圍欄之題若自宣「第A～B條」，則圖內諸號須覆 A..B。
# 病源：第九章後半部矩陣宣「第46～90條」而漏第54條——摘要圖與案例之戶（案例七正是第54條）不一致。
import re                                                      # noqa: E402
miss_bad = []
for k, (_a, _b, body, _chp, _sec) in enumerate(blocks, 1):
    if not body:
        continue
    m = re.search(u"第(\\d{1,3})[～~\\-](\\d{1,3})條", body[0])
    if not m:
        continue
    lo, hi = int(m.group(1)), int(m.group(2))
    nums = set()
    for s in body[1:]:
        for r in re.finditer(u"(?<!\\d)(\\d{1,3})\\s*[～~\\-]\\s*(\\d{1,3})(?!\\d)", s):
            nums.update(range(int(r.group(1)), int(r.group(2)) + 1))
        for x in re.findall(u"(?<!\\d)(\\d{1,3})(?!\\d)", s):
            nums.add(int(x))
    gap = [n for n in range(lo, hi + 1) if n not in nums]
    if gap:
        miss_bad.append((k, lo, hi, gap))
print("號段自宣而圖內缺號：%d 段" % len(miss_bad))
for k, lo, hi, gap in miss_bad:
    print("  ✗ 段%d｜宣第%d～%d條，缺 %s" % (k, lo, hi, u"、".join(str(x) for x in gap)))
_pl = [u"【第1～5條之圖】", u"│  1 甲  2 乙  3 丙  5 戊"]
_m = re.search(u"第(\\d{1,3})[～~\\-](\\d{1,3})條", _pl[0])
_ns = set()
for s in _pl[1:]:
    for r in re.finditer(u"(?<!\\d)(\\d{1,3})\\s*[～~\\-]\\s*(\\d{1,3})(?!\\d)", s):
        _ns.update(range(int(r.group(1)), int(r.group(2)) + 1))
    for x in re.findall(u"(?<!\\d)(\\d{1,3})(?!\\d)", s):
        _ns.add(int(x))
_gap = [n for n in range(int(_m.group(1)), int(_m.group(2)) + 1) if n not in _ns]
print("  號段之負測｜植缺 4 逮 %d（宜 1）" % len(_gap))

# 矩陣之案例戶口（第 167 輪立・外路報告①）：章首矩陣所列之案例，須與該章實有之案例全等。
# 病源：161 輪於十五・十六章各補案例九，兩章章首矩陣忘補，遂成「圖八案・文九案」——
# 舊軸只校條號之缺，不校案例之缺，故三十尺俱綠而圖文脫節。管轄：節題含「矩陣」之圍欄。
CN = u"零一二三四五六七八九"


def _cn2i(s):
    if s == u"十":
        return 10
    if s.startswith(u"十"):
        return 10 + CN.index(s[1])
    if u"十" in s:
        a, b = s.split(u"十", 1)
        return CN.index(a) * 10 + (CN.index(b) if b else 0)
    return CN.index(s)


_chcases, _cur = {}, None
for _l in lines:
    _m = re.match(u"^# 第([一二三四五六七八九十百]+)章", _l)
    if _m:
        _cur = _m.group(1)
        _chcases.setdefault(_cur, set())
    # 第 211 輪：新稿案例題分布於 H3/H4/H5，舊尺只認 H4，遂第十五章「圖九案、
    # 文零案」假紅；與 toccensus 同口徑，三級俱認（治尺）。
    _m = re.match(u"^#{3,5} 案例([一二三四五六七八九十百]+)", _l)
    if _m and _cur:
        _chcases[_cur].add(_cn2i(_m.group(1)))
mx_bad, mx_n = [], 0
for k, (_a, _b, body, _chp, _sec) in enumerate(blocks, 1):
    # 管轄以內容純度判，不以節題之名：條號矩陣（第八・九章）本不列案例，非缺。
    # 唯「列案例之矩陣」入閘——其簽名即案例N 或 案N｜第…條 之逐案行。
    # 第 229 輪：hf1 全量清「矩陣」為「分類表」、「板塊」為「類別」，
    # 舊管轄詞全數消失而尺啞（非書病）。兩形俱認，舊稿仍得核。
    if not (u"矩陣" in _sec or u"分類表" in _sec) or not body:
        continue
    _joined = u"\n".join(body)
    if not (re.search(u"案例[一二三四五六七八九十]+", _joined)
            or re.search(u"案[一二三四五六七八九十]+｜", _joined)):
        continue
    _cm = re.match(u"^第([一二三四五六七八九十百]+)章", _chp)
    if not _cm or _cm.group(1) not in _chcases:
        continue
    mx_n += 1
    listed = {_cn2i(x) for x in re.findall(u"案例([一二三四五六七八九十]+)", _joined)}
    real = _chcases[_cm.group(1)]
    if listed != real:
        mx_bad.append((k, _cm.group(1), sorted(real - listed), sorted(listed - real)))
print(u"矩陣案例戶口｜管轄 %d 段（節題含矩陣・圖內列案例・其章有案例）｜不合 %d 段" % (mx_n, len(mx_bad)))
for k, c, miss, extra in mx_bad:
    print(u"  ✗ 段%d｜第%s章：圖缺案例 %s／圖多案例 %s" % (k, c, miss, extra))
assert mx_n >= 2, u"矩陣軸管轄 <2，尺啞非綠"
_mx_fake = {_cn2i(x) for x in re.findall(u"案例([一二三四五六七八九十]+)", u"案例一、案例二、案例三")}
print(u"  矩陣之負測｜章實九案而圖列三案，逮 %s（宜逮）"
      % (u"是" if _mx_fake != set(range(1, 10)) else u"否"))


# 矩陣板塊數之稱（第 175 輪立）：167 輪改「四大」為「五大」，節題與目錄隨改，
# 而卷首導讀之散文仍作「四大防護」——同一宣稱三處載體，改其二而遺其一，無尺守之。
# 今判：①節題自稱之數 == 圖內【板塊N】／【防線N】之實數；
#       ②全書凡「N大防護板塊／N大核心防線／各立N大防護」之稱，其 N 須等於諸章之實數。
CN2 = u"零一二三四五六七八九"


def _cn2i2(x):
    if x == u"十":
        return 10
    if x.startswith(u"十"):
        return 10 + CN2.index(x[1])
    if u"十" in x:
        a, b = x.split(u"十", 1)
        return CN2.index(a) * 10 + (CN2.index(b) if b else 0)
    return CN2.index(x)


cnt_bad, cnt_n, real_counts = [], 0, set()
for k, (_a, _b, body, _chp, _sec) in enumerate(blocks, 1):
    # 第 229 輪：hf1 全量清「矩陣」為「分類表」、「板塊」為「類別」，
    # 舊管轄詞全數消失而尺啞（非書病）。兩形俱認，舊稿仍得核。
    if not (u"矩陣" in _sec or u"分類表" in _sec) or not body:
        continue
    j2 = u"\n".join(body)
    marks = re.findall(u"【(?:板塊|防線|類別)([一二三四五六七八九十]+)", j2)
    if not marks:
        continue                      # 條號矩陣不列板塊標，非此軸管轄
    cnt_n += 1
    n_real = len(set(marks))
    real_counts.add(n_real)
    mc = re.search(u"([一二三四五六七八九十]+)大(?:防護|核心防線)", _sec)
    if mc and _cn2i2(mc.group(1)) != n_real:
        cnt_bad.append((k, u"節題稱%s而圖實%d" % (mc.group(1), n_real), _sec[:40]))
# 散文與目錄之稱（不分章，故須與諸章實數之一相合；諸章實數若不一，則此式不判而印其數）
CLAIMN = re.compile(u"([一二三四五六七八九十]+)大(?:防護板塊|核心防線|防護)")
n_prose = 0
for ln, t in enumerate(lines, 1):
    for mm in CLAIMN.finditer(t):
        n_prose += 1
        v = _cn2i2(mm.group(1))
        if real_counts and v not in real_counts:
            cnt_bad.append((ln, u"稱%s大而諸章實%s" % (mm.group(1), sorted(real_counts)), t.strip()[:44]))
print(u"矩陣板塊數｜管轄 圖 %d 段（實數 %s）・稱數之文 %d 處｜不合 %d"
      % (cnt_n, sorted(real_counts), n_prose, len(cnt_bad)))
for k, why, txt in cnt_bad:
    print(u"  ✗ L%d｜%s｜%s" % (k, why, txt))
assert cnt_n >= 2 and n_prose >= 3, u"板塊數軸管轄不足，尺啞非綠"
_fake = u"兩章第二節各立四大防護之矩陣表"
_fv = _cn2i2(CLAIMN.search(_fake).group(1))
print(u"  負測｜植『四大防護』而諸章實五，逮 %s（宜逮）"
      % (u"是" if _fv not in real_counts else u"否"))

sys.exit(1 if (miss_bad or mx_bad or cnt_bad or len(_gap) != 1) else 0)
