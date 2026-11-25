# -*- coding: utf-8 -*-
"""第 186 輪・全書逐字引文普查（唯讀書身，輸出 probe186a.tsv）。

判準之源：正本 L73 凡例——「引號與粗體相合之文（不論誰包在誰外）」方為逐字宣稱；
    未加粗體之引號不構成逐字宣稱。故本器只認兩者邊界正好相合之兩形：
    「**內容**」或 **「內容」**。粗體包住整句評語而引文只在其中者，屬強調，另列不入管轄；
    引號內只有部分文字加粗者亦另列，不以一字之重疊冒充整段宣稱。
管轄：正本全檔；凡例 L71–96 內自舉之非例（『飲酒戒』『動態雷達』等）按文義豁免並自印。
省略號：先試全形相連；不中則按 …／……／... 拆段，須各段在同檔依序命中，缺口原文照印。
邊界：只證「連寫可見／拆段依序」，不證「歸屬何戒」；後者仍逐案查前窗與結戒句。
用法：python -X utf8 _work/probe186a.py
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
import hlpara
import corpslice as CS
import _tk

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
NL = chr(13) + chr(10)
T = HP.text()
L = T.split(NL)
OUT = os.environ.get("QUOTE_AUDIT_TSV") or os.path.join(_R, "_work", "probe186a.tsv")
META = set(range(71, 97))
BOLD_RE = re.compile(r"\*\*(.+?)\*\*")
QUOTE_RE = re.compile(r"「([^」]*)」|『([^』]*)』")
ELL_RE = re.compile(r"(?:…+|\.{2,})")


def norm(s):
    return _tk.norm(s)


def bold_spans(line):
    return [(m.start(1), m.end(1)) for m in BOLD_RE.finditer(line)]


def quote_spans(line):
    """回最外層引號 [(content, c0, c1, delim)]；巢內引號不另計，避免雙算。"""
    got = []
    for m in QUOTE_RE.finditer(line):
        delim = m.group(0)[0]
        content = m.group(1) if delim == u"「" else m.group(2)
        got.append((content, m.start(1) if delim == u"「" else m.start(2),
                    m.end(1) if delim == u"「" else m.end(2), delim))
    outer = []
    for q in got:
        c, a, b, d = q
        if not any(a2 < a and b < b2 for _c2, a2, b2, _d2 in got):
            outer.append(q)
    return outer


def relation(line, a, b, delim, bs):
    """回 claimed／partial／outer／none；只認邊界正好相合。"""
    close = u"」" if delim == u"「" else u"』"
    for x, y in bs:
        if (x, y) == (a, b):
            return u"claimed"
        if (x, y) == (a + 2, b - 2) and line[a:a + 2] == u"**" and line[b - 2:b] == u"**":
            return u"claimed"
        if x == a - 1 and y == b + 1 and line[a - 1] == delim and line[b] == close:
            return u"claimed"
    for x, y in bs:
        if x <= a and y >= b:
            return u"outer"
        if (x < b and y > a) or (a <= x < b) or (a < y <= b):
            return u"partial"
    return u"none"


def full_hit(needle):
    nq = norm(needle)
    if not nq:
        return None
    for f, txt, nrm, mp in CS.FILES:
        i = nrm.find(nq)
        if i >= 0:
            return f, txt[mp[i]:mp[i + len(nq) - 1] + 1], nrm.count(nq)
    return None


def seq_hit(parts):
    """各段須在同檔依序出現；回（檔，原文總跨度，缺口原文表）。"""
    ns = [norm(x) for x in parts]
    if not ns or any(not x for x in ns):
        return None
    for f, txt, nrm, mp in CS.FILES:
        pos, spans = 0, []
        for nq in ns:
            i = nrm.find(nq, pos)
            if i < 0:
                break
            spans.append((mp[i], mp[i + len(nq) - 1] + 1))
            pos = i + len(nq)
        if len(spans) == len(ns):
            gaps = [txt[spans[j][1]:spans[j + 1][0]] for j in range(len(spans) - 1)]
            return f, txt[spans[0][0]:spans[-1][1]], gaps
    return None


def classify(q):
    content = q.replace(u"**", u"")
    h = full_hit(content)
    if h:
        return u"full", h[0], h[1], h[2], []
    parts = [x for x in ELL_RE.split(content) if norm(x)]
    if len(parts) > 1:
        h = seq_hit(parts)
        if h:
            return u"ellipsis", h[0], h[1], len(parts), h[2]
    return u"miss", u"—", u"—", 0, []


def selftest():
    cases = [
        (u"甲「**受已乃至衣時應畜**」乙", 1, 0, 0),
        (u"甲**「受已乃至衣時應畜」**乙", 1, 0, 0),
        (u"甲『**受已乃至衣時應畜**』乙", 1, 0, 0),
        (u"甲**『受已乃至衣時應畜』**乙", 1, 0, 0),
        (u"甲「受已乃至衣時應畜」乙", 0, 0, 0),
        (u"甲**「受已**乃至衣時應畜」乙", 0, 1, 0),
        (u"甲**他說「受已乃至衣時應畜」這樣**乙", 0, 0, 1),
    ]
    for s, want, wp, wo in cases:
        bs = bold_spans(s)
        cc = pp = oo = 0
        for c, a, b, d in quote_spans(s):
            rel = relation(s, a, b, d, bs)
            cc += int(rel == u"claimed")
            pp += int(rel == u"partial")
            oo += int(rel == u"outer")
        assert (cc, pp, oo) == (want, wp, wo), (s, cc, pp, oo, want, wp, wo)
    assert full_hit(u"受已乃至衣時應畜") is not None
    assert full_hit(u"必不是一句真話之詞") is None
    print(u"自證｜七形解析俱合・正控命中・偽形查無")


selftest()
rows = []
counts = {k: 0 for k in (u"full", u"ellipsis", u"miss", u"short", u"partial", u"outer", u"meta")}
odd_bold = []
for n, line in enumerate(L, 1):
    if line.count(u"**") % 2:
        odd_bold.append(n)
    bs = bold_spans(line)
    for content, a, b, delim in quote_spans(line):
        rel = relation(line, a, b, delim, bs)
        if n in META and rel != u"none":
            counts[u"meta"] += 1
            continue
        if rel in (u"partial", u"outer"):
            counts[rel] += 1
            rows.append([n, rel, u"—", content, u"—", u"—", 0, u"",
                         line[max(0, a - 50):min(len(line), b + 50)]])
            continue
        if rel != u"claimed":
            continue
        clean = content.replace(u"**", u"")
        st, f, raw, num, gaps = classify(clean)
        counts[st] += 1
        if hlpara.cn(clean) < 8:
            counts[u"short"] += 1
        rows.append([n, st, delim + clean + (u"」" if delim == u"「" else u"』"),
                     clean, f, raw, num, u"｜".join(gaps),
                     line[max(0, a - 50):min(len(line), b + 50)]])

with io.open(OUT, "w", encoding="utf-8", newline="") as fh:
    w = csv.writer(fh, delimiter=chr(9), lineterminator=NL)
    w.writerow([u"行", u"狀態", u"引文", u"淨文", u"檔", u"原檔跨度", u"段數", u"缺口", u"上下文"])
    w.writerows(rows)

print(u"\n== 管轄自印 ==")
print(u"正本 %d 行｜粗體奇數行 %d %s" % (len(L), len(odd_bold), odd_bold[:20]))
print(u"逐字宣稱 %d 枚＝full %d＋ellipsis %d＋miss %d" % (
    counts[u"full"] + counts[u"ellipsis"] + counts[u"miss"],
    counts[u"full"], counts[u"ellipsis"], counts[u"miss"]))
print(u"短句 <8 漢字 %d（須人工排除戒名／術語）｜部分重疊 %d｜外層評語強調 %d（俱不作逐字管轄）｜凡例非例豁免 %d"
      % (counts[u"short"], counts[u"partial"], counts[u"outer"], counts[u"meta"]))
print(u"TSV %s｜%d 行" % (OUT, len(rows)))

print(u"\n== 查無（逐枚點名）==")
for r in rows:
    if r[1] == u"miss":
        print(u"L%s｜%s｜文：%s" % (r[0], r[3], r[8]))

print(u"\n== 短句（full／ellipsis 亦列出，須人工排除戒名／術語）==")
for r in rows:
    if r[1] in (u"full", u"ellipsis") and hlpara.cn(r[3]) < 8:
        print(u"L%s｜%s｜%s｜%s" % (r[0], r[1], r[3], r[5]))

print(u"\n== 部分重疊／外層評語強調（不作逐字管轄）==")
for r in rows:
    if r[1] in (u"partial", u"outer"):
        print(u"L%s｜%s｜%s｜%s" % (r[0], r[1], r[3], r[8]))

print(u"\n== 省略號序列（缺口原文照印）==")
for r in rows:
    if r[1] == u"ellipsis":
        print(u"L%s｜%s｜%d 段｜缺口：%s" % (r[0], r[4], r[6], r[7]))

# 已知本輪真形與舊偽形之落地自證。
claimed = [r[3] for r in rows if r[1] in (u"full", u"ellipsis")]
assert any(u"嫌臥具，或重、或輕" in x for x in claimed), u"L2065 真形未入管轄"
assert not any(u"發露悔過" in x for x in claimed), u"舊偽形不當入管轄"
assert any(u"前後言語相違" in x for x in claimed), u"L3215 真形未入管轄"
print(u"\n落地自證｜L2065／L3215 真形入冊・舊偽形『發露悔過』0 入冊")
