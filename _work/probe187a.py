# -*- coding: utf-8 -*-
"""第 186 輪所留附錄債・第 187 輪總表戒文普查（唯讀）。

管轄：L6234–6706 甲乙兩部歷條總表中，編號行或未繫號 bullet 行內最外層引文；
    無別宣名稱行、範圍行、七滅諍程序名不入戒文管轄。
判定：full＝原檔正規化連寫命中；ellipsis＝拆段同檔依序；glyph＝[真/心]→瞋之組字正字化；
    miss＝查無。原檔實跨度與省略號缺口俱印。
用法：python -X utf8 _work/probe187a.py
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
import corpslice as CS
import _tk

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
NL = chr(13) + chr(10)
T = HP.text()
L = T.split(NL)
OUT = os.environ.get("QUOTE187_TSV") or os.path.join(_R, "_work", "probe187a.tsv")
QUOTE_RE = re.compile(r"「([^」]*)」|『([^』]*)』")
ELL_RE = re.compile(r"(?:…+|\.{2,})")
NUM_RE = re.compile(r"^(\d+(?:～\d+)?)\.\s+")


def norm(s):
    return _tk.norm(s)


def quote_spans(line):
    got = []
    for m in QUOTE_RE.finditer(line):
        d = m.group(0)[0]
        c = m.group(1) if d == u"「" else m.group(2)
        a = m.start(1) if d == u"「" else m.start(2)
        b = m.end(1) if d == u"「" else m.end(2)
        got.append((c, a, b, d))
    return [q for q in got if not any(a2 < q[1] and q[2] < b2 for _c2, a2, b2, _d2 in got)]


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
            return f, txt[spans[0][0]:spans[-1][1]], [txt[spans[j][1]:spans[j + 1][0]]
                                                     for j in range(len(spans) - 1)]
    return None


def glyph_hit(needle):
    """整句正字化後存在；回檔名與原文中有組字碼之簡短窗口。"""
    nq = norm(needle)
    if not nq or u"瞋" not in needle:
        return None
    for f, txt, _nrm, _mp in CS.FILES:
        if u"[真/心]" not in txt:
            continue
        folded = txt.replace(u"[真/心]", u"瞋")
        if nq in norm(folded):
            i = txt.find(u"[真/心]")
            return f, txt[max(0, i - 60):i + 100]
    return None


def classify(content):
    h = full_hit(content)
    if h:
        return u"full", h[0], h[1], h[2], []
    parts = [x for x in ELL_RE.split(content) if norm(x)]
    if len(parts) > 1:
        h = seq_hit(parts)
        if h:
            return u"ellipsis", h[0], h[1], len(parts), h[2]
    h = glyph_hit(content)
    if h:
        return u"glyph", h[0], h[1], 0, []
    return u"miss", u"—", u"—", 0, []


rows = []
unquoted = 0
explanatory = 0
section = u""
sec_counts = {}
apx = next((i for i, s in enumerate(L, 1) if s.startswith(u"# 附錄")), 1)
apx_end = next((i for i, s in enumerate(L, 1) if s.startswith(u"## 附·本書所稱現代著作")), len(L) + 1)
for n, line in enumerate(L, 1):
    if not (apx <= n < apx_end):
        continue
    if line.startswith(u"## "):
        section = line[3:]
        continue
    m = NUM_RE.match(line)
    bullet = line.startswith(u"- 「")
    if not m and not bullet:
        if quote_spans(line):
            explanatory += 1
        continue
    label = m.group(1) if m else u"未繫號"
    ptr = line.split(u"｜書中：", 1)[1].strip() if u"｜書中：" in line else u""
    qs = quote_spans(line)
    if not qs:
        unquoted += 1
        continue
    for content, _a, _b, delim in qs:
        clean = content.replace(u"**", u"")
        st, f, raw, num, gaps = classify(clean)
        sec_counts.setdefault(section, {k: 0 for k in (u"full", u"ellipsis", u"glyph", u"miss")})[st] += 1
        rows.append([n, section, label, st, delim + clean + (u"」" if delim == u"「" else u"』"),
                     clean, f, raw, num, u"｜".join(gaps), ptr, line])

with io.open(OUT, "w", encoding="utf-8", newline="") as fh:
    w = csv.writer(fh, delimiter=chr(9), lineterminator=NL)
    w.writerow([u"行", u"節", u"號", u"狀態", u"引文", u"淨文", u"檔", u"原檔跨度", u"段數", u"缺口", u"書中", u"上下文"])
    w.writerows(rows)

counts = {k: sum(1 for r in rows if r[3] == k) for k in (u"full", u"ellipsis", u"glyph", u"miss")}
print(u"== 管轄自印 ==")
print(u"總表戒文引文 %d 枚＝full %d＋ellipsis %d＋glyph %d＋miss %d"
      % (len(rows), counts[u"full"], counts[u"ellipsis"], counts[u"glyph"], counts[u"miss"]))
print(u"無引文名稱／範圍行 %d｜節外說明引文 %d（不入戒文管轄）" % (unquoted, explanatory))
print(u"TSV %s｜%d 行" % (OUT, len(rows)))
print(u"\n== 各節 ==")
for sec, cc in sec_counts.items():
    print(u"%s｜%s" % (sec, cc))

print(u"\n== 查無（逐枚點名）==")
for r in rows:
    if r[3] == u"miss":
        print(u"L%s｜%s｜%s｜%s" % (r[0], r[1], r[2], r[5]))

print(u"\n== 組字正字化 ==")
for r in rows:
    if r[3] == u"glyph":
        print(u"L%s｜%s｜%s｜%s" % (r[0], r[2], r[6], r[5]))

print(u"\n== 省略號（缺口照印）==")
for r in rows:
    if r[3] == u"ellipsis":
        print(u"L%s｜%s｜%d 段｜缺口 %s" % (r[0], r[2], r[8], r[9]))

# 落地自證：編號真形、bullet 真形入冊；無別宣名稱行不當入冊。
assert any(r[3] == u"full" and u"若比丘犯不淨行行婬欲法" in r[5] for r in rows), u"初制真形未入"
assert any(r[3] == u"full" and u"若比丘故為塔四邊涕唾者" in r[5] for r in rows), u"bullet 真形未入"
assert not any(any(k in r[11] for k in (u"與前部共戒", u"律文合見前條", u"律云與大僧戒無異")) for r in rows), u"無別宣名稱行誤入"
print(u"\n落地自證｜初制／bullet 真形入冊・無別宣名稱行不入")
