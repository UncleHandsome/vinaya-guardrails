# -*- coding: utf-8 -*-
"""第 188 輪・鏡像／多棱鏡盲側嚴格普查（唯讀）。

補既有尺之盲：鏡像短引不再「兩典之一」放行，而按 「」＝五分、『』＝四分；
    多棱鏡不先切句，按引文前最近且不在引號內之部名路由；跨句引文仍可查；
    省略號須同檔依序；只折已知組字 [真/心]→瞋。
用法：python -X utf8 _work/probe188a.py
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
import wufen
import shisong
import sengqi
import genyou
import pali

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
NL = chr(13) + chr(10)
T = HP.text()
L = T.split(NL)
OUT = os.environ.get("QUOTE188_TSV") or os.path.join(_R, "_work", "probe188a.tsv")
MODS = {u"五分": wufen, u"十誦": shisong, u"僧祇": sengqi, u"根有": genyou, u"巴利": pali}
DIRS = {u"五分": u"五分律", u"十誦": u"十誦律", u"僧祇": u"摩訶僧祇律"}
CANONS = (u"四分", u"五分", u"十誦", u"僧祇", u"根有", u"巴利")
NAME_RE = re.compile(u"|".join(CANONS))
QUOTE_RE = re.compile(r"「([^」]*)」|『([^』]*)』")
ELL_RE = re.compile(r"(?:…+|\.{2,})")
EXEMPT = {
    (u"波羅夷羯磨", u"波羅夷羯磨"), (u"波羅夷羯磨", u"波羅夷戒"),
    (u"波羅夷羯磨", u"不復成比丘"), (u"似人與人", u"人"), (u"似人與人", u"似人"),
    (u"五賊之最", u"最上大賊"), (u"五賊之最", u"最大賊"), (u"反教調象", u"調達"),
    (u"忽起長者", u"數數食"), (u"單提補遺二條", u"迴與餘人"),
    (u"九種得施", u"得施"), (u"孝養父母", u"重罪"),
    (u"廁坑一肘", u"生草"), (u"廁坑一肘", u"看牆外"),
    (u"七百集法", u"跋闍子"), (u"七百集法", u"跋耆"),
    (u"七百集法", u"行十事"), (u"七百集法", u"十非法"),
    (u"隨方毘尼", u"此形在此律 0 見"),
}


def norm(canon, s):
    s = s.replace(u"[真/心]", u"瞋")
    if canon == u"四分":
        return _tk.norm(s)
    return pali.norm(s) if canon == u"巴利" else MODS[canon].norm(s)


def corpus_files(canon):
    if canon == u"四分":
        return [(f, txt) for f, txt, _nrm, _mp in CS.FILES]
    mod = MODS[canon]
    if hasattr(mod, u"FILES"):
        paths = [os.path.join(mod.ROOT, DIRS[canon], f) for f in mod.FILES]
    else:
        paths = mod.files()
    return [(os.path.basename(p), io.open(p, encoding="utf-8", newline="").read()) for p in paths]


CORP = {c: [(f, norm(c, txt)) for f, txt in corpus_files(c)] for c in CANONS}
RAW = {c: dict(corpus_files(c)) for c in CANONS}


def match(canon, quote):
    parts = [x for x in ELL_RE.split(quote) if norm(canon, x)]
    if not parts:
        return u"empty", u"—", u"", []
    ns = [norm(canon, x) for x in parts]
    for f, flat in CORP[canon]:
        pos, spans = 0, []
        for nq in ns:
            i = flat.find(nq, pos)
            if i < 0:
                break
            spans.append((i, i + len(nq)))
            pos = i + len(nq)
        if len(spans) == len(ns):
            gaps = [flat[spans[j][1]:spans[j + 1][0]] for j in range(len(spans) - 1)]
            ctx = flat[max(0, spans[0][0] - 50):spans[-1][1] + 50]
            st = u"full" if len(parts) == 1 else u"ellipsis"
            if u"瞋" in quote and u"[真/心]" in RAW[canon][f]:
                st = u"glyph"
            return st, f, ctx, gaps
    return u"miss", u"—", u"", []


def quote_spans(txt, outermost=True):
    got = []
    for m in QUOTE_RE.finditer(txt):
        d = m.group(0)[0]
        c = m.group(1) if d == u"「" else m.group(2)
        a = m.start(1) if d == u"「" else m.start(2)
        b = m.end(1) if d == u"「" else m.end(2)
        got.append((c, a, b, d))
    if not outermost:
        return got
    return [q for q in got if not any(a2 < q[1] and q[2] < b2 for _c2, a2, b2, _d2 in got)]


def blocks(mark):
    out, cur = [], None
    for i, l in enumerate(L):
        if l.startswith(u"> **" + mark):
            cur = [i + 1, []]
            out.append(cur)
        elif cur is not None and not l.startswith(u">"):
            cur = None
        if cur is not None and l.startswith(u">"):
            cur[1].append(l)
    return out


def title_of(txt):
    m = re.search(r"【(?:化地部鏡像|五部多棱鏡)·([^】]+)】", txt)
    return m.group(1) if m else u""


rows = []
for kind, mark in ((u"mirror", u"【化地部鏡像"), (u"prism", u"【五部多棱鏡")):
    for ln, lines in blocks(mark):
        txt = u"\n".join(lines)
        qs = quote_spans(txt, outermost=(kind == u"prism"))
        all_qs = quote_spans(txt, outermost=False)
        names = [m for m in NAME_RE.finditer(txt)
                 if not any(a <= m.start() < b for _c, a, b, _d in all_qs)]
        for q, a, b, d in qs:
            if not q.strip() or (kind == u"prism" and d != u"『"):
                continue
            if kind == u"mirror":
                canon = u"五分" if d == u"「" else u"四分"
            else:
                prev = [m for m in names if m.end() <= a]
                canon = prev[-1].group(0) if prev else u"未路由"
            line_no = ln + txt.count(u"\n", 0, a)
            if (title_of(txt), q) in EXEMPT:
                st, f, ctx, gaps = u"exempt", u"—", u"", []
            elif canon == u"未路由":
                st, f, ctx, gaps = u"unrouted", u"—", u"", []
            else:
                st, f, ctx, gaps = match(canon, q)
            rows.append([line_no, kind, title_of(txt), canon, d, st, q, f, ctx,
                         u"｜".join(gaps), L[line_no - 1]])

with io.open(OUT, "w", encoding="utf-8", newline="") as fh:
    w = csv.writer(fh, delimiter=chr(9), lineterminator=NL)
    w.writerow([u"行", u"類", u"題", u"部", u"引號", u"狀態", u"引文", u"檔", u"上下文", u"缺口", u"書行"])
    w.writerows(rows)

print(u"== 管轄自印 ==")
print(u"鏡像 %d 塊・多棱鏡 %d 塊・引文 %d 枚" % (
    len(blocks(u"【化地部鏡像")), len(blocks(u"【五部多棱鏡")), len(rows)))
for kind in (u"mirror", u"prism"):
    cc = {}
    for r in rows:
        if r[1] == kind:
            cc[r[5]] = cc.get(r[5], 0) + 1
    print(u"%s｜%s" % (kind, cc))
print(u"各部：")
for c in CANONS + (u"未路由",):
    cc = {}
    for r in rows:
        if r[3] == c:
            cc[r[5]] = cc.get(r[5], 0) + 1
    if cc:
        print(u"  %s｜%s" % (c, cc))
print(u"TSV %s｜%d 行" % (OUT, len(rows)))

print(u"\n== 查無／未路由（逐枚點名）==")
for r in rows:
    if r[5] in (u"miss", u"unrouted"):
        print(u"L%s｜%s｜%s｜%s｜%s" % (r[0], r[1], r[2], r[3], r[6]))

print(u"\n== 短引 <10（不再豁免）==")
for r in rows:
    if r[3] != u"未路由" and len(norm(r[3], r[6])) < 10:
        print(u"L%s｜%s｜%s｜%s｜%s" % (r[0], r[1], r[3], r[5], r[6]))

print(u"\n== 組字命中 ==")
for r in rows:
    if r[5] == u"glyph":
        print(u"L%s｜%s｜%s｜%s" % (r[0], r[3], r[7], r[6]))

# 落地自證：鏡像真形、稜鏡兩部路由真形、塊數。
assert len(blocks(u"【化地部鏡像")) == 23 and len(blocks(u"【五部多棱鏡")) == 4
assert any(r[2] == u"似人與人" and r[3] == u"五分" and r[5] == u"exempt" for r in rows)
assert any(r[2] == u"五錢" and r[3] == u"五分" and r[6] == u"五錢已上便與死罪" and r[5] == u"full" for r in rows)
assert any(r[2] == u"五錢" and r[3] == u"十誦" and r[6] == u"盜至五錢若五錢直便與大罪" and r[5] == u"full" for r in rows)
print(u"\n落地自證｜23 鏡・4 面・似人與人・五賊之最五分／十誦路由真形")
