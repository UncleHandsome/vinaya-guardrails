# -*- coding: utf-8 -*-
"""第 192 輪・三盲側驗收（唯讀，可脫 scratch 復跑）。

甲・全書源表：20 表／207 列，欄數、空表頭、合計與非正當重列。
乙・T 冊號：16 枚／8 種，一號一名、一名一號、冊名與總卷數。
丙・canon 矩陣：四波羅夷、十三僧殘、三十捨墮、九十單提聯集、十七僧殘、
    尼三十捨墮、109 不共單提聯集；分表只驗成員，完整表驗全集。
負測皆在記憶體副本，不寫正本。
用法：python -X utf8 _work/verify192.py
"""
import csv
import io
import os
import re
import sys

_R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
for _p in (_R, os.path.join(_R, "_work")):
    if _p not in sys.path:
        sys.path.insert(0, _p)
import hulan_path as HP
import hulan_shape as HS

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
NL = chr(13) + chr(10)
L = io.open(HP.SRC, encoding="utf-8-sig", newline="").read().split(NL)
OK, BAD = [], []


def chk(tag, cond, detail=u""):
    (OK if cond else BAD).append(tag)
    print(u"  %s %s｜%s" % (u"✓" if cond else u"✗", tag, detail))


# ── 甲・源表 ───────────────────────────────────────────────────
def split_cells(line):
    s = line.strip()
    if s.startswith(u"|"):
        s = s[1:]
    if s.endswith(u"|") and not s.endswith(u"\\|"):
        s = s[:-1]
    cells, cur, code, esc = [], [], False, False
    for ch in s:
        if esc:
            cur.append(ch)
            esc = False
            continue
        if ch == u"\\":
            cur.append(ch)
            esc = True
            continue
        if ch == u"`":
            code = not code
            cur.append(ch)
            continue
        if ch == u"|" and not code:
            cells.append(u"".join(cur).strip())
            cur = []
        else:
            cur.append(ch)
    cells.append(u"".join(cur).strip())
    return cells


def is_sep(line):
    cells = split_cells(line)
    return len(cells) >= 2 and all(re.fullmatch(r":?-{3,}:?", x.replace(u" ", u"")) for x in cells)


def is_table_line(line):
    return u"|" in line and not line.startswith(u">")


def integer(s):
    x = re.sub(r"[*,\s]", "", s)
    return int(x) if re.fullmatch(r"\d+", x) else None


def table_blocks(lines):
    out, inf, i = [], False, 0
    while i < len(lines):
        line = lines[i]
        if line.startswith(u"```"):
            inf = not inf
            i += 1
            continue
        if inf or i == 0 or not is_sep(line) or not is_table_line(lines[i - 1]):
            i += 1
            continue
        start = i - 1
        header = split_cells(lines[start])
        rows, j = [], i + 1
        while j < len(lines) and is_table_line(lines[j]):
            rows.append((j, split_cells(lines[j])))
            j += 1
        out.append((start, header, rows))
        i = j
    return out


def table_issues(lines):
    issues = []
    for start, header, rows in table_blocks(lines):
        ncols = len(header)
        for k, h in enumerate(header, 1):
            if not re.sub(r"[*\\s]", "", h):
                issues.append((start + 1, u"空表頭", u"第%d欄" % k))
        for ln, cells in rows:
            if len(cells) != ncols:
                issues.append((ln + 1, u"欄數不齊", u"%d≠%d" % (len(cells), ncols)))
        seen = {}
        for ln, cells in rows:
            key = re.sub(r"\s+", "", u"｜".join(cells))
            if key in seen:
                first = cells[0] if cells else u""
                mt = re.search(u"《([^》]+)》", first)
                source_hits = sum(mt.group(1) in x for x in lines if not x.lstrip().startswith(u"|")) if mt else 0
                if source_hits < 2:
                    issues.append((ln + 1, u"完全重列", u"同 L%d" % (seen[key] + 1)))
            seen[key] = ln
            first = re.sub(r"[*\\s]", "", cells[0]) if cells else u""
            if re.search(u"合計|總計", first):
                for col in range(1, min(ncols, len(cells))):
                    total = integer(cells[col])
                    if total is None:
                        continue
                    vals = []
                    for prev_ln, prev in rows:
                        if prev_ln >= ln:
                            break
                        if col >= len(prev):
                            vals = []
                            break
                        v = integer(prev[col])
                        if v is None:
                            vals = []
                            break
                        vals.append(v)
                    if vals and sum(vals) != total:
                        issues.append((ln + 1, u"合計不符", u"第%d欄 宣%d 實%d" % (col + 1, total, sum(vals))))
    return issues


# ── 乙・T 冊號 ─────────────────────────────────────────────────
SIG = re.compile(r"T(\d{2})n(\d{3,4})")
TITLE = re.compile(u"《([^》]+)》")
CN = u"〇零一二三四五六七八九十百廿兩"


def cn(s):
    if s.isdigit():
        return int(s)
    if u"百" in s:
        a, b = s.split(u"百", 1)
        return (cn(a) if a else 1) * 100 + (cn(b) if b else 0)
    if s.startswith(u"廿"):
        return 20 + (cn(s[1:]) if len(s) > 1 else 0)
    if s == u"十":
        return 10
    if s.startswith(u"十"):
        return 10 + cn(s[1:])
    if u"十" in s:
        a, b = s.split(u"十", 1)
        return cn(a) * 10 + (cn(b) if b else 0)
    return {u"一": 1, u"二": 2, u"兩": 2, u"三": 3, u"四": 4, u"五": 5,
            u"六": 6, u"七": 7, u"八": 8, u"九": 9}.get(s, 0)


def norm_title(t):
    t = re.sub(r"\s+", "", t)
    t = re.split(u"·|〈|卷|篇|序", t)[0]
    aliases = {
        u"五分律": u"五分律", u"彌沙塞部和合律": u"五分律",
        u"四分律": u"四分律", u"四分比丘戒本": u"四分比丘戒本",
        u"四分僧戒本": u"四分僧戒本", u"四分尼戒本": u"四分比丘尼戒本",
        u"四分比丘尼戒本": u"四分比丘尼戒本", u"摩訶僧祇律": u"摩訶僧祇律",
        u"僧祇律": u"摩訶僧祇律", u"十誦律": u"十誦律",
        u"根本說一切有部毘奈耶": u"根本說一切有部毘奈耶",
        u"根本說一切有部律": u"根本說一切有部毘奈耶", u"毘奈耶": u"根本說一切有部毘奈耶",
        u"根本說一切有部苾芻尼毘奈耶": u"根本說一切有部苾芻尼毘奈耶",
        u"苾芻尼毘奈耶": u"根本說一切有部苾芻尼毘奈耶",
        u"中阿含經": u"中阿含經", u"城喻經": u"中阿含經", u"長部大般涅槃經": u"長部大般涅槃經",
        u"四分律刪繁補闕行事鈔": u"行事鈔", u"行事鈔": u"行事鈔",
        u"四分律行事鈔資持記": u"資持記", u"資持記": u"資持記",
        u"四分比丘尼鈔": u"四分比丘尼鈔", u"善見律毘婆沙": u"善見律毘婆沙",
        u"阿毘達磨大毘婆沙論": u"大毘婆沙論", u"大毘婆沙論": u"大毘婆沙論",
        u"阿毘達磨俱舍論": u"俱舍論", u"俱舍論": u"俱舍論",
        u"薩婆多毘尼毘婆沙": u"薩婆多毘尼毘婆沙",
    }
    return aliases.get(t, t)


REG = {
    u"T01n0026": (u"中阿含經", 60), u"T22n1421": (u"五分律", 30),
    u"T22n1425": (u"摩訶僧祇律", 40), u"T22n1428": (u"四分律", 60),
    u"T22n1429": (u"四分比丘戒本", 1), u"T22n1430": (u"四分僧戒本", 1),
    u"T22n1431": (u"四分比丘尼戒本", 1), u"T23n1435": (u"十誦律", 61),
    u"T23n1440": (u"薩婆多毘尼毘婆沙", 5),
    u"T23n1442": (u"根本說一切有部毘奈耶", 50),
    u"T23n1443": (u"根本說一切有部苾芻尼毘奈耶", 20),
    u"T24n1462": (u"善見律毘婆沙", 18), u"T27n1545": (u"大毘婆沙論", 200),
    u"T29n1558": (u"俱舍論", 30), u"T40n1803": (u"四分比丘尼鈔", 3),
    u"T40n1804": (u"行事鈔", 3), u"T40n1805": (u"資持記", 4),
}


def sigla_records(lines):
    records = []
    for i, line in enumerate(lines, 1):
        sm, tm = list(SIG.finditer(line)), list(TITLE.finditer(line))
        before_last = [x for x in tm if x.start() < sm[-1].start()] if sm else []
        paired = len(sm) > 1 and len(before_last) == len(sm)
        for si, m in enumerate(sm):
            sig = u"T%s n%s".replace(u" ", u"") % (m.group(1), m.group(2))
            titles = [(mm.start(), norm_title(mm.group(1)), mm.group(1)) for mm in TITLE.finditer(line)]
            if paired:
                pick = titles[si]
            else:
                before = [x for x in titles if x[0] < m.start()]
                after = [x for x in titles if x[0] > m.end()]
                pick = max(before, key=lambda x: x[0]) if before else min(after, key=lambda x: x[0]) if after else (0, u"", u"")
            lp, rp = line.rfind(u"（", 0, m.start()), line.find(u"）", m.end())
            paren = line[lp + 1:rp] if lp >= 0 and rp >= 0 else line[max(0, m.start() - 30):m.end() + 40]
            vols = [cn(x) for x in re.findall(u"([0-9%s]{1,4})卷" % CN, paren)]
            records.append((i, sig, pick[1], vols, paren, len(SIG.findall(paren)), line))
    return records


def sigla_issues(lines):
    recs = sigla_records(lines)
    by_sig, by_title, issues = {}, {}, []
    for r in recs:
        by_sig.setdefault(r[1], []).append(r)
        if r[2]:
            by_title.setdefault(r[2], []).append(r)
    for sig, rs in sorted(by_sig.items()):
        names = sorted({r[2] for r in rs if r[2]})
        if len(names) > 1:
            issues.append((rs[0][0], u"一號多名", sig))
        if sig not in REG:
            issues.append((rs[0][0], u"未知冊號", sig))
        else:
            want, total = REG[sig]
            if names and any(n != want for n in names):
                issues.append((rs[0][0], u"冊名不符", sig))
            for r in rs:
                if r[5] > 1:
                    if len(r[3]) == 1:
                        sigs = [u"T%s n%s".replace(u" ", u"") % (a, b) for a, b in SIG.findall(r[4])]
                        known = [REG[x][1] for x in sigs if x in REG]
                        if len(known) == len(sigs) and r[3][0] != sum(known):
                            issues.append((r[0], u"合計卷數不符", sig))
                    continue
                for v in r[3]:
                    if v != total:
                        issues.append((r[0], u"總卷數不符", sig))
    for title, rs in sorted(by_title.items()):
        if len({r[1] for r in rs}) > 1:
            issues.append((rs[0][0], u"一名多號", title))
    return recs, issues


# ── 丙・canon 矩陣 ─────────────────────────────────────────────
SPECS = [
    (u"比丘四波羅夷", u"【四波羅夷】——修道城郭", 1, 4),
    (u"比丘十三僧殘", u"【十三僧殘法：結構矩陣】", 1, 13),
    (u"比丘三十捨墮", u"五大循序漸進的防禦陣地", 1, 30),
    (u"比丘九十單提·前", u"【九十單提法·板塊一〜三】", 1, 90),
    (u"比丘九十單提·後", u"【九十單提法·板塊四〜五】", 1, 90),
    (u"尼十七僧殘", u"【比丘尼十七僧殘之結構解剖】", 1, 17),
    (u"尼三十捨墮", u"【比丘尼三十捨墮法（30條）之三重閘門】", 1, 30),
    (u"尼109不共單提·身軀空間", u"### 二、 新版五大防護板塊矩陣", 70, 178),
    (u"尼109不共單提·生計風控", u"### 二、 新版五大核心防線矩陣", 70, 178),
]
PARTIAL = {u"比丘九十單提·前", u"比丘九十單提·後", u"尼109不共單提·身軀空間", u"尼109不共單提·生計風控"}


def block_after(lines, i):
    fence = chr(96) * 3
    inf = sum(1 for s in lines[:i] if s.startswith(fence)) % 2
    if inf:
        end = next((k for k in range(i + 1, min(len(lines), i + 400)) if lines[k].startswith(fence)), i)
        return NL.join(lines[i + 1:end])
    for j in range(i + 1, min(len(lines), i + 30)):
        if lines[j].startswith(fence):
            end = next((k for k in range(j + 1, min(len(lines), j + 400)) if lines[k].startswith(fence)), j)
            return NL.join(lines[j + 1:end])
        if lines[j].lstrip().startswith(u"|"):
            k = j
            while k < len(lines) and lines[k].lstrip().startswith(u"|"):
                k += 1
            return NL.join(lines[j:k])
    return u""


def numbers(text):
    text = re.sub(r"[（(]\d+條[）)]", u" ", text)
    vals = []
    for a, b in re.findall(r"(?<!\d)(\d+)\s*[～〜-]\s*(\d+)(?!\d)", text):
        vals.extend(range(int(a), int(b) + 1))
    masked = re.sub(r"(?<!\d)\d+\s*[～〜-]\s*\d+(?!\d)", u" ", text)
    vals.extend(int(x) for x in re.findall(r"(?<!\d)(\d+)(?!\d)", masked))
    return vals


def matrix_rows(lines):
    rows, blocks, texts = [], {}, {}
    for name, anchor, lo, hi in SPECS:
        hit = next((i for i, s in enumerate(lines) if anchor in s), None)
        if hit is None:
            rows.append((name, u"無錨", u"", u""))
            continue
        text = block_after(lines, hit)
        texts[name], vals = text, numbers(text)
        blocks[name] = vals
        if name == u"比丘四波羅夷":
            miss = [x for x in (u"婬戒", u"盜戒", u"殺戒", u"大妄語戒") if x not in text]
            rows.append((name, u"", u",".join(miss), u"", u""))
        elif name in PARTIAL:
            rows.append((name, u"", u"", u"", u""))
        else:
            want, got = set(range(lo, hi + 1)), set(vals)
            rows.append((name, u"", u",".join(map(str, sorted(want - got))), u",".join(map(str, sorted(got - want))), u""))
    a, b = blocks.get(u"比丘九十單提·前", []), blocks.get(u"比丘九十單提·後", [])
    union = set(a) | set(b)
    rows.append((u"比丘九十單提·聯集", u"", u",".join(map(str, sorted(set(range(1, 91)) - union))),
                 u",".join(map(str, sorted(union - set(range(1, 91))))), u",".join(map(str, sorted(set(a) & set(b))))))
    a, b = blocks.get(u"尼109不共單提·身軀空間", []), blocks.get(u"尼109不共單提·生計風控", [])
    union = set(a) | set(b)
    rows.append((u"尼109不共單提·聯集", u"", u",".join(map(str, sorted(set(range(70, 179)) - union))),
                 u",".join(map(str, sorted(union - set(range(70, 179))))), u",".join(map(str, sorted(set(a) & set(b))))))
    return rows


print(u"== 甲・全書源表 ==")
tables = table_blocks(L)
tissues = table_issues(L)
chk(u"形制", len(L) == HS.EXPECTED_LINES and len(tables) == 20 and sum(len(x[2]) for x in tables) == 217,
    u"%d 行・%d 表・%d 資料列" % (len(L), len(tables), sum(len(x[2]) for x in tables)))
chk(u"結構與算術零病", not tissues, u"%s" % tissues[:8])
chk(u"正當同源重列", sum(1 for s in L if u"《四分律》卷第五十四·五百集法毘尼" in s and not s.startswith(u"|")) == 2,
    u"兩個題詞同源，附表兩行")

print(u"\n== 乙・T 冊號 ==")
recs, sissues = sigla_issues(L)
chk(u"16 枚 8 種", len(recs) == 16 and len({r[1] for r in recs}) == 8, u"%d 枚・%d 種" % (len(recs), len({r[1] for r in recs})))
chk(u"冊名卷數零病", not sissues, u"%s" % sissues[:8])

print(u"\n== 丙・canon 矩陣成員集 ==")
mrows = matrix_rows(L)
mbad = [r for r in mrows if r[1] == u"無錨" or r[2] or r[3] or r[4]]
chk(u"11 組全合", len(mrows) == 11 and not mbad, u"%d 組・病 %s" % (len(mrows), mbad))
for r in mrows:
    print(u"  %s｜缺 %s｜越界 %s｜交疊 %s" % (r[0], r[2] or u"0", r[3] or u"0", r[4] or u"0"))

print(u"\n== 負測（記憶體副本） ==")
bad = list(L)
start, header, rows = table_blocks(bad)[0]
ln, cells = rows[0]
bad[ln] = bad[ln] + u" | 多"
chk(u"多一欄紅", any(x[1] == u"欄數不齊" for x in table_issues(bad)), u"首表資料列加一欄")
bad = list(L)
i = next(i for i, x in enumerate(bad) if u"| **合計** | **227**" in x)
bad[i] = bad[i].replace(u"**227**", u"**228**")
chk(u"合計錯紅", any(x[0] == i + 1 and x[1] == u"合計不符" for x in table_issues(bad)), u"L%d 227→228" % (i + 1))
bad = list(L)
start, header, rows = table_blocks(bad)[0]
ln, cells = rows[0]
bad.insert(ln + 1, bad[ln])
chk(u"普通重列紅", any(x[1] == u"完全重列" for x in table_issues(bad)), u"首表資料列複製")
syn = [u"| 甲 | 乙 |", u"| --- | --- |", u"| A\\|B | C |"]
chk(u"逸管放行", not table_issues(syn), u"A\\|B 不拆欄")

bad = list(L)
i = next(i for i, x in enumerate(bad) if u"T22n1421" in x and u"T22n1425" in x)
bad[i] = bad[i].replace(u"T22n1421", u"TMP1").replace(u"T22n1425", u"T22n1421").replace(u"TMP1", u"T22n1425")
chk(u"T 號互換紅", any(x[1] in (u"冊名不符", u"一號多名") for x in sigla_issues(bad)[1]), u"1421／1425 互換")
bad = list(L)
i = next(i for i, x in enumerate(bad) if u"T22n1421" in x and u"三十卷" in x)
bad[i] = bad[i].replace(u"三十卷", u"三十一卷")
chk(u"總卷錯紅", any(x[1] == u"總卷數不符" for x in sigla_issues(bad)[1]), u"五分 30→31")
bad = list(L) + [u"《幽靈經》（T99n9999，一卷）"]
chk(u"幽靈 T 號紅", any(x[1] == u"未知冊號" for x in sigla_issues(bad)[1]), u"T99n9999")

bad = list(L)
for i, s in enumerate(bad):
    if u"13 惡性不受人語" in s:
        bad[i] = s.replace(u"13 惡性不受人語", u"14 惡性不受人語")
        break
chk(u"缺條號紅", any(r[0] == u"比丘十三僧殘" and (r[2] or r[3]) for r in matrix_rows(bad)), u"13→14")
bad = list(L)
for i, s in enumerate(bad):
    if u"10 11 19 20 57 61 62" in s:
        bad[i] = s.replace(u"10 11 19", u"10 7 19")
        break
chk(u"跨表重號紅", any(r[0] == u"比丘九十單提·聯集" and (r[2] or r[3] or r[4]) for r in matrix_rows(bad)), u"後表 11→7")
bad = list(L)
for i, s in enumerate(bad):
    if u"第三·殺戒" in s:
        bad[i] = s.replace(u"第三·殺戒", u"第三·妄戒")
        break
chk(u"四重缺名紅", any(r[0] == u"比丘四波羅夷" and r[2] for r in matrix_rows(bad)), u"殺→妄")

print(u"\n== 第 192 輪三盲側：%d 合・%d 不合 ==" % (len(OK), len(BAD)))
if BAD:
    print(u"不合者：%s" % BAD)
sys.exit(1 if BAD else 0)
