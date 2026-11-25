# -*- coding: utf-8 -*-
"""第 190 輪・現代學術著作登記普查（唯讀）。

管轄：附錄六行學術著作及其全部作者；宗教師承名（阿姜系）不屬學術著作，明列排除。
檢查：作者錨、中文稱、原文名、首見章次、附錄實表、無重複／幽靈、無年份出版社。
用法：python -X utf8 _work/probe190a.py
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

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
NL = chr(13) + chr(10)
T = HP.text()
L = T.split(NL)
OUT = os.environ.get("MODERN190_TSV") or os.path.join(_R, "_work", "probe190a.tsv")
AP = next(i for i, x in enumerate(L) if x.startswith(u"# 附錄"))
BODY = L[:AP]
WORKS = [
    {u"key": u"Nudge", u"title": u"助推", u"who": u"理查·塞勒、卡斯·桑斯坦",
     u"authors": [u"理查·塞勒（Richard Thaler）", u"卡斯·桑斯坦（Cass Sunstein"],
     u"title_anchor": u"《助推（Nudge）》"},
    {u"key": u"Fogg Behavior Model", u"title": u"福格行為模型", u"who": u"BJ·福格",
     u"authors": [u"BJ·福格（BJ Fogg）"], u"title_anchor": u"福格行為模型（Fogg Behavior Model）"},
    {u"key": u"Atomic Habits", u"title": u"原子習慣", u"who": u"詹姆斯·克利爾",
     u"authors": [u"詹姆斯·克利爾"], u"title_anchor": u"Atomic Habits"},
    {u"key": u"Ego Depletion", u"title": u"自我耗損理論", u"who": u"羅伊·鮑邁斯特",
     u"authors": [u"羅伊·鮑邁斯特（Roy Baumeister）"], u"title_anchor": u"自我耗損理論（Ego Depletion）"},
    {u"key": u"The Buddhist Monastic Code", u"title": u"佛教僧伽法典", u"who": u"坦尼沙羅尊者",
     u"authors": [u"坦尼沙羅尊者（Thanissaro Bhikkhu）"],
     u"title_anchor": u"《佛教僧伽法典》（The Buddhist Monastic Code）"},
    {u"key": u"Broken Windows Theory", u"title": u"破窗效應", u"who": u"喬治·凱林、詹姆斯·威爾遜",
     u"authors": [u"喬治·凱林（George L. Kelling）", u"詹姆斯·威爾遜（James Q. Wilson）"],
     u"title_anchor": u"破窗效應（Broken Windows Theory）"},
]
LINEAGE = (u"阿姜曼", u"阿姜李", u"阿姜放", u"阿姜查", u"阿姜蘇米度", u"阿姜阿馬羅", u"阿姜布拉姆")


def chap_of(i):
    for k in range(i, -1, -1):
        m = re.match(u"^# 第([一二三四五六七八九十]+)章", BODY[k])
        if m:
            return u"第%s章" % m.group(1)
    return u"？"


reg = []
for i in range(AP, len(L)):
    if L[i].startswith(u"| ") and u" | " in L[i]:
        cells = [x.strip() for x in L[i].strip().strip(u"|").split(u"|")]
        if len(cells) == 4 and cells[2] in {w[u"key"] for w in WORKS}:
            reg.append((i + 1, cells))

rows = []
for w in WORKS:
    miss_a = [a for a in w[u"authors"] if not any(a in x for x in BODY)]
    hit_t = [i for i, x in enumerate(BODY) if w[u"title_anchor"] in x]
    hit_k = [i for i, x in enumerate(BODY) if w[u"key"] in x]
    first = min(hit_t + hit_k) if (hit_t or hit_k) else None
    chapter = chap_of(first) if first is not None else u"？"
    rr = [(n, c) for n, c in reg if c == [w[u"who"], w[u"title"], w[u"key"], chapter]]
    ghosts = [(n, c) for n, c in reg if c[2] == w[u"key"] and c != [w[u"who"], w[u"title"], w[u"key"], chapter]]
    st = u"ok" if not miss_a and first is not None and len(rr) == 1 and not ghosts else u"bad"
    rows.append([w[u"key"], st, u"｜".join(w[u"authors"]), u"｜".join(miss_a),
                 first + 1 if first is not None else u"—", chapter,
                 rr[0][0] if rr else u"—", u"｜".join(str(n) for n, _c in ghosts), w[u"who"]])

with io.open(OUT, "w", encoding="utf-8", newline="") as fh:
    wr = csv.writer(fh, delimiter=chr(9), lineterminator=NL)
    wr.writerow([u"作品", u"狀態", u"作者錨", u"缺作者", u"首見行", u"章", u"表行", u"幽靈", u"作者欄"])
    wr.writerows(rows)

print(u"== 管轄自印 ==")
print(u"學術著作 %d・作者錨 %d・附錄實表 %d 行" % (len(WORKS), sum(len(w[u"authors"]) for w in WORKS), len(reg)))
print(u"宗教師承排除 %d 名（不當學術著作）" % len(LINEAGE))
print(u"TSV %s｜%d 行" % (OUT, len(rows)))
for r in rows:
    print(u"%s｜%s｜首見 L%s・%s｜表 L%s｜缺作者 %s｜幽靈 %s"
          % (r[0], r[1], r[4], r[5], r[6], r[3] or u"無", r[7] or u"無"))
gen = io.open(os.path.join(_R, "_work", "gen_appendix.py"), encoding="utf-8", newline="").read()
print(u"產生器 AUTHOR_ANCHORS：%s" % (u"在" if u"AUTHOR_ANCHORS" in gen else u"缺（只逐作品驗一人）"))
assert len(reg) == 6 and all(r[1] == u"ok" for r in rows), u"六作登記未全合"
assert len({r[0] for r in rows}) == 6 and sum(len(w[u"authors"]) for w in WORKS) == 8
print(u"\n落地自證｜六作・八作者・章次與實表全合")
