# -*- coding: utf-8 -*-
"""第 189 輪・署名引文與自撰普查（唯讀）。

管轄：第一章至附錄前，含道宣／元照／弘一／南傳／坦尼沙羅及諸師承名，且同行有引號或粗體。
判準：義引／非逐字／未覆核／冊號／本律原文／本書自撰分桶；直接歸屬而無標記者點名。
對照：hlregister.scan 之署名題詞與六式自撰，另列「有自撰語義卻未登記」。
用法：python -X utf8 _work/probe189a.py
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
import hlregister

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
NL = chr(13) + chr(10)
T = HP.text()
L = T.split(NL)
OUT = os.environ.get("SIGNED189_TSV") or os.path.join(_R, "_work", "probe189a.tsv")
NAMES = (u"道宣", u"元照", u"弘一", u"南傳", u"坦尼沙羅", u"慧光", u"道雲", u"道洪",
         u"智首", u"允堪", u"霅溪", u"阿姜", u"南山", u"靈芝", u"Thanissaro")
EXTRA_MARKS = (u"義引", u"大意", u"義譯", u"括旨", u"非逐字", u"未及逐覆", u"未能逐字",
               u"撮譯大旨", u"括其大意", u"取其旨", u"據其義", u"本書撮", u"本書概括",
               u"非彼經論之現成句", u"非道宣自著", u"非道宣原判", u"本書之解")
DIRECT = re.compile(u"(宣告|說道|曰：|語曰|疾呼|開示|教誡|訓誡)")
BOLD_RE = re.compile(r"\*\*(.+?)\*\*")
QUOTE_RE = re.compile(r"「([^」]+)」|『([^』]+)』")
TSIG = re.compile(u"T\\d{2}n?\\d{4}")


def spans(line):
    b = [m.group(1) for m in BOLD_RE.finditer(line)]
    q = [m.group(1) or m.group(2) for m in QUOTE_RE.finditer(line)]
    return b, q


def klass(line, n):
    if 71 <= n <= 96:
        return u"meta", u"凡例"
    if line.strip().startswith(u"> ——"):
        return u"title", u"署名題詞"
    marks = [k for k in hlregister.MARKS if k in line]
    extra = [k for k in EXTRA_MARKS if k in line]
    if marks or extra:
        return u"self", u"／".join(marks + extra)
    if TSIG.search(line):
        return u"source", u"冊號"
    if u"四分律" in line and any(x in line for x in (u"原文", u"律文", u"結戒", u"初制")):
        return u"source", u"本律原文"
    names = [x for x in NAMES if x in line]
    if names and DIRECT.search(line):
        return u"direct_risk", u"無標記直接歸屬"
    return u"mention", u"敘事／術語"


tj, zy = hlregister.scan(HP.SRC)
reg_t = {x for x, _w in tj}
reg_z = {re.sub(u"[>*#\\s]+", u"", x) for x, _k in zy}
rows = []
apx = next((i for i, s in enumerate(L, 1) if s.startswith(u"# 附錄")), len(L) + 1)
for n, line in enumerate(L, 1):
    if n < 200 or n >= apx:
        continue
    if not any(x in line for x in NAMES):
        continue
    b, q = spans(line)
    is_title = line.strip().startswith(u"> ——")
    if not is_title and not b and not q:
        continue
    if line.startswith(u"#") or re.match(u"^\\s*\\*\\s*\\*\\*第[一二三四五六七八九十]+章", line):
        continue
    cl, mark = klass(line, n)
    if cl == u"self" and not b:
        cl, mark = u"mention", u"術語／解說"
    title_text = re.sub(u"\\s+", u"", line.strip()[4:]) if cl == u"title" else u""
    registered = (title_text in reg_t if cl == u"title" else
                  re.sub(u"[>*#\\s]+", u"", line.strip()) in reg_z if cl == u"self" else None)
    if cl == u"self" and not registered and not any(k in line for k in hlregister.MARKS):
        cl = u"unregistered_self"
    rows.append([n, u"、".join(x for x in NAMES if x in line), cl, mark,
                 u"｜".join(b), u"｜".join(q), registered, line])

with io.open(OUT, "w", encoding="utf-8", newline="") as fh:
    w = csv.writer(fh, delimiter=chr(9), lineterminator=NL)
    w.writerow([u"行", u"名", u"類", u"標記", u"粗體", u"引文", u"已登記", u"書行"])
    w.writerows(rows)

counts = {}
for r in rows:
    counts[r[2]] = counts.get(r[2], 0) + 1
print(u"== 管轄自印 ==")
print(u"候選 %d｜%s" % (len(rows), counts))
print(u"登記器：署名題詞 %d・自撰 %d" % (len(tj), len(zy)))
print(u"TSV %s｜%d 行" % (OUT, len(rows)))
print(u"\n== 未登記自撰／直接歸屬（逐枚點名）==")
for r in rows:
    if r[2] in (u"unregistered_self", u"direct_risk"):
        print(u"L%s｜%s｜%s｜%s｜粗體 %s｜引文 %s" % (r[0], r[1], r[2], r[3], r[4], r[5]))
        print(u"  %s" % r[7])
print(u"\n== 已登記自撰／題詞 ==")
for r in rows:
    if r[6]:
        print(u"L%s｜%s｜%s｜%s" % (r[0], r[2], r[3], r[7][:120]))

assert not any(r[2] in (u"unregistered_self", u"direct_risk") for r in rows), u"仍有未登記或直接歸屬"
assert any(r[6] and u"本書撮舉之喻" in r[7] for r in rows), u"撮喻未入登記"
assert any(k == u"此據其義，非" and u"威儀者，心之表也" in x for x, k in zy), u"威儀條未入登記"
assert any(r[2] == u"mention" and u"本書據南山" in r[7] for r in rows), u"南山條仍屬直接歸屬"
assert any(r[6] and u"防非止惡" in r[7] for r in rows), u"防非止惡已登記自撰未入"
assert any(r[2] == u"title" and r[6] and u"弘一大師語" in r[7] for r in rows), u"弘一題詞未入"
print(u"\n落地自證｜未登記／直接歸屬 0・撮喻／威儀已登記・南山本書概括・防非止惡／弘一題詞已登記")
