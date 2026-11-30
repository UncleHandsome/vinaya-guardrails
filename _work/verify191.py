# -*- coding: utf-8 -*-
"""第 191 輪・三盲側驗收（唯讀，可脫 scratch 復跑）。

甲・款級強指針絆線：完整章節款／本章節款；今管轄 0，故只報新式樣，不冒充綠尺。
乙・可枚舉總數：算式分量、條號區間、同層列表、節內款頭、圍欄條目、表格合計。
丙・非粗體歸屬：源名＋歸屬動詞，冊號／本律／義引／本書概括／史實分桶。
負測皆在記憶體副本植入，不寫正本。
用法：python -X utf8 _work/verify191.py
"""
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
import hlregister

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
NL = chr(13) + chr(10)
L = io.open(HP.SRC, encoding="utf-8-sig", newline="").read().split(NL)
APX = next((i for i, s in enumerate(L) if s.startswith(u"# 附錄")), len(L))
U = u"〇零一二三四五六七八九十百廿兩"
NUM = u"(?:[0-9]{1,3}|[%s]{1,4})" % U
OK, BAD = [], []


def chk(tag, cond, detail=u""):
    (OK if cond else BAD).append(tag)
    print(u"  %s %s｜%s" % (u"✓" if cond else u"✗", tag, detail))


def cn(s):
    if s.isdigit():
        return int(s)
    if s in (u"〇", u"零"):
        return 0
    if s.startswith(u"廿"):
        return 20 + (cn(s[1:]) if len(s) > 1 else 0)
    if u"百" in s:
        a, b = s.split(u"百", 1)
        return (cn(a) if a else 1) * 100 + (cn(b) if b else 0)
    if s == u"十":
        return 10
    if s.startswith(u"十"):
        return 10 + cn(s[1:])
    if u"十" in s:
        a, b = s.split(u"十", 1)
        return cn(a) * 10 + (cn(b) if b else 0)
    return {u"一": 1, u"二": 2, u"兩": 2, u"三": 3, u"四": 4, u"五": 5,
            u"六": 6, u"七": 7, u"八": 8, u"九": 9}.get(s, 0)


def quote_spans(line):
    return [(m.start(), m.end()) for m in re.finditer(u"「[^」]*」|『[^』]*』|`[^`]*`", line)]


def inside(pos, spans):
    return any(a <= pos < b for a, b in spans)


# ── 甲・款級強指針 ─────────────────────────────────────────────
CH = re.compile(u"^# 第(%s)章" % NUM)
SEC = re.compile(u"^###\\s+(?:第)?(%s)\\s*[、．.]" % NUM)
KUAN = re.compile(u"^####\\s+(?:第)?(%s)(?:\\s*(?:至|～|-)\\s*(%s))?\\s*[、．.]" % (NUM, NUM))
FULL = re.compile(u"第(?P<c>%s)章\\s*第(?P<s>%s)節\\s*第(?P<k>%s)款" % (NUM, NUM, NUM))
HERE = re.compile(u"本章\\s*第(?P<s>%s)節\\s*第(?P<k>%s)款" % (NUM, NUM))
INSE = re.compile(u"本節\\s*第(?P<k>%s)款" % NUM)


def coords_of(lines):
    coords, h4 = set(), 0
    c = s = None
    inf = False
    for line in lines:
        if line.startswith(u"```"):
            inf = not inf
            continue
        if inf:
            continue
        m = CH.match(line)
        if m:
            c, s = cn(m.group(1)), None
            continue
        m = SEC.match(line)
        if m:
            s = cn(m.group(1))
            continue
        m = KUAN.match(line)
        if m and not line.startswith(u"#### 案例"):
            a, b = cn(m.group(1)), cn(m.group(2) or m.group(1))
            coords |= {(c, s, n) for n in range(a, b + 1)}
            h4 += 1
            continue
        if line.startswith(u"#"):
            s = None
    return coords, h4


def strong_refs(lines, coords):
    out = []
    c = s = None
    inf = False
    for i, line in enumerate(lines, 1):
        if line.startswith(u"```"):
            inf = not inf
            continue
        if inf:
            continue
        m = CH.match(line)
        if m:
            c, s = cn(m.group(1)), None
            continue
        m = SEC.match(line)
        if m:
            s = cn(m.group(1))
            continue
        qs = quote_spans(line)
        for rx, form in ((FULL, u"全座標"), (HERE, u"本章"), (INSE, u"本節")):
            for m in rx.finditer(line):
                if inside(m.start(), qs):
                    continue
                cc = cn(m.group(u"c")) if form == u"全座標" else c if form == u"本章" else None
                ss = s if form == u"本節" else cn(m.group(u"s"))
                target = (cc, ss, cn(m.group(u"k")))
                out.append((i, form, m.group(0), target, target in coords))
    return out


# ── 乙・可枚舉總數 ─────────────────────────────────────────────
LEAD = (u"共|合計|總計|總共|分為|分成|劃分|區分|列為|包括|包含|有如下|有以下|"
        u"共有|合共|計|總共是|一共|總其")
UNIT = u"項|事|條|階|類|款|端|種|則|組|幕|道|重|層|部|篇|章|節|案|格|欄|列"
CLAIM = re.compile(u"(?P<lead>%s)\\s*(?P<n>%s)\\s*(?P<unit>%s)" % (LEAD, NUM, UNIT))
MARK = [re.compile(u"^\\s*\\d+[.)、]\\s"), re.compile(u"^\\s*[-*]\\s"),
        re.compile(u"^\\s*[%s][.)、]" % u"一二三四五六七八九十"),
        re.compile(u"^\\s*[（(]\\s*[%s0-9]+\\s*[）)]" % u"一二三四五六七八九十"),
        re.compile(u"^\\s*[①-⑳]")]


def marker(s):
    return next((i for i, rx in enumerate(MARK) if rx.match(s)), None)


def indent(s):
    return len(s) - len(s.lstrip())


def table_shape(line):
    return [x.strip() for x in line.strip().strip(u"|").split(u"|")]


def numeric_rows(lines):
    apx = next((i for i, s in enumerate(lines) if s.startswith(u"# 附錄")), len(lines))
    rows = []
    inf = False
    for i, line in enumerate(lines[:apx]):
        if line.startswith(u"```"):
            inf = not inf
            continue
        if inf:
            continue
        for m in CLAIM.finditer(line):
            if inside(m.start(), quote_spans(line)) or marker(line) is not None:
                continue
            n, unit = cn(m.group(u"n")), m.group(u"unit")
            if n <= 0:
                continue
            j = i + 1
            while j < apx and not lines[j].strip() and j - i < 5:
                j += 1
            kind, got, note = u"無列", None, u""
            if j < apx and lines[j].lstrip().startswith(u"|"):
                cells = table_shape(lines[j])
                sep = j + 1
                if sep < apx and re.match(u"^\\s*\\|?\\s*:?-{3,}", lines[sep]):
                    sep += 1
                if unit == u"欄":
                    got, kind = len(cells), u"表欄"
                else:
                    got = sum(1 for k in range(sep, apx) if lines[k].lstrip().startswith(u"|"))
                    kind = u"表列"
            else:
                mk = marker(lines[j]) if j < apx else None
                if mk is not None:
                    lvl, got, k, sub = indent(lines[j]), 0, j, False
                    while k < apx and k - j < 80:
                        s = lines[k]
                        if not s.strip():
                            k += 1
                            continue
                        if indent(s) < lvl:
                            break
                        if indent(s) > lvl:
                            sub, k = True, k + 1
                            continue
                        if marker(s) != mk:
                            break
                        got, k = got + 1, k + 1
                    kind = u"同層列表"
                    if sub:
                        note = u"有子層，只數同層"
            if got is None:
                comps = re.findall(u"第(%s)章（(%s)案）" % (NUM, NUM), line[:m.start()])
                if len(comps) >= 2:
                    got, kind = sum(cn(x[1]) for x in comps), u"算式分量"
                rng = re.search(u"第(\\d+)條至第(\\d+)條", line)
                if got is None and rng:
                    got, kind = int(rng.group(2)) - int(rng.group(1)) + 1, u"條號區間"
                fence = next((k for k in range(i + 1, min(apx, i + 16)) if lines[k].startswith(u"```")), None)
                if got is None and fence is not None:
                    end = next((k for k in range(fence + 1, min(apx, fence + 80)) if lines[k].startswith(u"```")), fence)
                    body = NL.join(lines[fence + 1:end])
                    levels = {cn(x) for x in re.findall(u"第(%s)重" % NUM, body)}
                    if levels:
                        got, kind = len(levels), u"圍欄層次"
                    items = {int(x) for x in re.findall(u"[（(](\\d+)[）)]", body)}
                    if items and (got is None or len(items) >= n):
                        got, kind = len(items), u"圍欄條目"
                    if got is None or got < n:
                        h3 = next((k for k in range(i + 1, min(apx, i + 16)) if lines[k].startswith(u"### ")), None)
                        if h3 is None:
                            h3 = next((k for k in range(i - 1, -1, -1) if lines[k].startswith(u"### ")), i)
                        h3e = next((k for k in range(h3 + 1, apx) if lines[k].startswith(u"### ")), apx)
                        h4s = [x for x in lines[h3 + 1:h3e] if x.startswith(u"#### ") and not x.startswith(u"#### 案例")]
                        if h4s:
                            got, kind = len(h4s), u"節內款頭"
            status = u"無列" if got is None else (u"合" if got == n else u"不合")
            rows.append((i + 1, m.group(0), n, unit, kind, got, status, note))
    for i, line in enumerate(lines[:apx]):
        if not line.lstrip().startswith(u"|") or u"合計" not in line:
            continue
        cells = [re.sub(u"[*\\s]", "", x) for x in table_shape(line)]
        if not cells or not any(re.fullmatch(u"\\d+", x) for x in cells[1:]):
            continue
        a = i - 1
        while a >= 0 and lines[a].lstrip().startswith(u"|") and not re.match(u"^\\s*\\|?\\s*:?-{3,}", lines[a]):
            a -= 1
        data = [table_shape(lines[k]) for k in range(a + 1, i)]
        for col, val in enumerate(cells):
            if not val.isdigit() or col == 0 or col >= len(data[0] if data else []):
                continue
            nums = []
            for row in data:
                cell = re.sub(u"[*\\s]", "", row[col]) if col < len(row) else u""
                if not cell.isdigit():
                    nums = []
                    break
                nums.append(int(cell))
            if nums:
                got = sum(nums)
                rows.append((i + 1, u"合計%s" % val, int(val), u"格", u"表列", got,
                             u"合" if got == int(val) else u"不合", u"第%d欄" % (col + 1)))
    return rows


# ── 丙・非粗體歸屬 ─────────────────────────────────────────────
NAMES = (u"道宣", u"元照", u"弘一", u"南傳", u"坦尼沙羅", u"慧光", u"道雲", u"道洪",
         u"智首", u"允堪", u"霅溪", u"阿姜", u"南山", u"靈芝", u"Thanissaro",
         u"塞勒", u"桑斯坦", u"福格", u"克利爾", u"鮑邁斯特", u"凱林", u"威爾遜",
         u"Nudge", u"Fogg", u"Atomic Habits", u"Ego Depletion", u"Broken Windows")
VERB = re.compile(u"主張|認為|指出|說道|曰：|語曰|疾呼|開示|教誡|訓誡|告誡|批評|讚賞|"
                  u"描述|記載|記錄|統計|發現|提出|建立|完成|撰寫|著作|集結|註解|解釋|"
                  u"判定|判為|稱之為|稱為|稱作|視為|設定|制定|創制|倡導|教導|告示|"
                  u"宣稱|斷言|證明|顯示|說：|說道")
BIO = re.compile(u"生於|出生|圓寂|逝世|住世|出家|受具|學於|受學|從師|譯場|西行|返國|"
                 u"玄奘|生平|年表|傳承|師承|嗣法|弘法|行腳")
SAFE = tuple(hlregister.MARKS) + (u"義引", u"大意", u"義譯", u"括旨", u"非逐字", u"未及逐覆",
         u"未能逐字", u"撮譯大旨", u"括其大意", u"取其旨", u"據其義", u"本書撮",
         u"本書概括", u"非彼經論之現成句", u"非道宣自著", u"非道宣原判", u"本書之解",
         u"本書認為", u"本書主張", u"本書將", u"本書據", u"本書把", u"本書稱", u"本書判斷",
         u"本書理解", u"本書的", u"據本書", u"本書設")
TSIG = re.compile(u"T\\d{2}n?\\d{4}")


def attribution_rows(lines):
    apx = next((i for i, s in enumerate(lines) if s.startswith(u"# 附錄")), len(lines))
    rows = []
    inf = False
    for i, line in enumerate(lines[:apx], 1):
        if i < 200:
            continue
        if line.startswith(u"```"):
            inf = not inf
            continue
        if inf or line.startswith(u"#") or re.match(u"^\\s*\\|?\\s*:?-{3,}", line):
            continue
        if re.match(u"^\\s*(?:[*+-]\\s+)?(?:[一二三四五六七八九十]+|\\d+)[、．.]", line) and u"。" not in line:
            continue
        names = [n for n in NAMES if n in line]
        if not names or not VERB.search(line):
            continue
        bs = [(m.start(), m.end()) for m in re.finditer(r"\*\*(.+?)\*\*", line)]
        qs = quote_spans(line)
        pairs = []
        for nm in names:
            for mn in re.finditer(re.escape(nm), line):
                if inside(mn.start(), bs + qs):
                    continue
                for mv in VERB.finditer(line):
                    if inside(mv.start(), bs + qs):
                        continue
                    if 0 <= mv.start() - mn.end() <= 42 or 0 <= mn.start() - mv.end() <= 12:
                        pairs.append((nm, mv.group(0)))
        if not pairs:
            continue
        marks = [x for x in SAFE if x in line]
        if marks:
            cl, why = u"有標記", u"／".join(marks)
        elif TSIG.search(line):
            cl, why = u"冊號", u"可檢索"
        elif u"四分律" in line and any(x in line for x in (u"原文", u"律文", u"結戒", u"初制", u"制戒", u"戒文")):
            cl, why = u"本律", u"本地律文"
        elif BIO.search(line) and not re.search(u"主張|認為|指出|宣稱|斷言|證明|顯示", line):
            cl, why = u"傳記", u"生平／傳承"
        elif re.search(u"著作了|提出.*(?:理論|公式|效應)|在《.*》中提出", line):
            cl, why = u"理論／著作起源", u"史實，非引句"
        elif re.search(u"南傳|阿姜", line) and re.search(u"傳統|體系|傳承|學派|佛教", line) \
                and not re.search(u"主張|認為|指出|宣稱|斷言|證明", line):
            cl, why = u"傳統敘述", u"非單一著作"
        else:
            cl, why = u"待查", u"無標記直接歸屬"
        rows.append((i, u"、".join(sorted({p[0] for p in pairs})),
                     u"、".join(sorted({p[1] for p in pairs})), cl, why))
    return rows


print(u"== 甲・款級強指針絛線 ==")
coords, h4 = coords_of(L)
refs = strong_refs(L, coords)
chk(u"形制", len(L) == HS.EXPECTED_LINES and h4 == 42 and len(coords) == 42,
    u"%d 行・H4 款頭 %d・座標 %d" % (len(L), h4, len(coords)))
chk(u"強指針零見", not refs, u"管轄 %d（今為空，只作新式樣絛線）" % len(refs))

print(u"\n== 乙・可枚舉總數 ==")
nums = numeric_rows(L)
want = {u"合計七十一案", u"共有五道", u"分為三種", u"共有十七條", u"共109條", u"合計227", u"合計250"}
chk(u"七項全合", len(nums) == 7 and {r[1] for r in nums} == want and all(r[6] == u"合" for r in nums),
    u"候選 %d・不合 %d" % (len(nums), sum(r[6] != u"合" for r in nums)))
for r in nums:
    print(u"  L%s｜%s｜%s %s" % (r[0], r[1], r[4], r[5]))

print(u"\n== 丙・非粗體歸屬 ==")
attrs = attribution_rows(L)
counts = {}
for r in attrs:
    counts[r[3]] = counts.get(r[3], 0) + 1
for r in attrs:
    if r[3] == u"待查":
        print(u"  待查 L%d｜%s｜%s" % (r[0], r[1], r[2]))
chk(u"十候選零待查", len(attrs) == 10 and not any(r[3] == u"待查" for r in attrs), u"%s" % counts)
chk(u"L5676 概括標記", any(u"本書將其開示概括為" in x and u"本書概括，非逐字" in x for x in L),
    u"擬句已明標本書概括")

print(u"\n== 負測（記憶體副本） ==")
syn = [u"# 第一章", u"### 一、節", u"#### 一、款甲", u"#### 二、款乙",
       u"第七章第三節第二款", u"第一章第一節第一款", u"「第七章第三節第二款」"]
sc, _ = coords_of(syn)
sr = strong_refs(syn, sc)
chk(u"幽靈款點名", len(sr) == 2 and sum(not r[4] for r in sr) == 1, u"%s" % sr)
bad = list(L)
i = next(i for i, x in enumerate(bad) if u"四章合計七十一案" in x)
bad[i] = bad[i].replace(u"七十一案", u"七十二案")
chk(u"錯總數紅", any(r[0] == i + 1 and r[6] == u"不合" for r in numeric_rows(bad)), u"L%d 71→72" % (i + 1))
bad = list(L)
i = next(i for i, x in enumerate(bad) if u"三、就耳語行籌" in x)
del bad[i]
chk(u"少一列表項紅", any(r[1] == u"分為三種" and r[6] == u"不合" for r in numeric_rows(bad)), u"L%d 刪第三項" % (i + 1))
bad = list(L)
i = next(i for i, x in enumerate(bad) if u"| **合計** | **227**" in x)
bad[i] = bad[i].replace(u"**227**", u"**228**")
chk(u"表合計紅", any(r[0] == i + 1 and r[2] == 228 and r[6] == u"不合" for r in numeric_rows(bad)), u"L%d 227→228" % (i + 1))
old = u"然而，弘一大師對現代修道者最偉大、最振聾發聵的歷史貢獻，是他提出了一個貫穿本書全篇的至高法理原則："
bad = list(L)
i = next(i for i, x in enumerate(bad) if u"本書將其開示概括為" in x)
bad[i] = old
chk(u"無標歸屬紅", any(r[0] == i + 1 and r[3] == u"待查" for r in attribution_rows(bad)), u"還原舊句")
bad[i] = old[:-1] + u"（本書概括，非逐字）："
chk(u"加概括標記轉綠", not any(r[0] == 5676 and r[3] == u"待查" for r in attribution_rows(bad)), u"同一舊句加標記")
chk(u"單人名不紅", not attribution_rows([u"道宣"]), u"無歸屬動詞")

print(u"\n== 第 191 輪三盲側：%d 合・%d 不合 ==" % (len(OK), len(BAD)))
if BAD:
    print(u"不合者：%s" % BAD)
sys.exit(1 if BAD else 0)
