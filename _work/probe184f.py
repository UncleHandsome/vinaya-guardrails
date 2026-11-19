# -*- coding: utf-8 -*-
"""第 184 輪・探針己（唯讀）：靶點之粒度與既有延伸標記——判準案之最後三量。

探針戊已證：第九章案例九包四條（52水中嬉戲・53指擊攊他・55恐怖他・58藏衣鉢），
律之呵責各異其法益（53「乃令命終」・52王與夫人譏嫌・55恐怖・58戲笑調弄），
而靶點只一欄、只掛一名。故本探針量：
  甲・一案包幾條（以本案戒文行數為據），掛重戒之欄中多條案佔幾何；
  乙・書中既有之延伸標記語（同構／同脈／互為表裡／滑坡／本書之推）逐欄點名；
  丙・他法益之既有詞彙全表（判準須立在既有詞上，不另造新名）；
  丁・無戒文法源之 44 欄，其篇聚罪級為何（眾學＝突吉羅・提舍尼＝悔過・犍度＝制度）。
只量不改。用法：python -X utf8 _work/probe184f.py
"""
import os as _os
import sys as _sys

_ROOT = _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))
_sys.path.insert(0, _ROOT)
_sys.path.insert(1, _os.path.join(_ROOT, "_work"))
import hulan_path as HP
import collections
import io
import re
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
T = io.open(HP.SRC, encoding="utf-8-sig").read().replace(u"\r\n", u"\n")
L = T.split(u"\n")
HEAD = re.compile(u"^\\s*(?:\\*\\s*)?\\*\\*【防禦靶點】")
WEN = re.compile(u"【[^【】]{0,28}(?:條文|戒文)】：")
heads = [i for i, l in enumerate(L) if HEAD.match(l)]


def prev(i, pat):
    for j in range(i - 1, -1, -1):
        if re.search(pat, L[j]):
            return j
    return -1


ROWS = []
for i in heads:
    ci = prev(i, u"^#### ")
    ch = prev(i, u"^# 第[一二三四五六七八九十]+章")
    lo = max(ci + 1, 0)
    nw = sum(1 for j in range(lo, i) if WEN.search(L[j]))
    ttl = L[ci] if ci >= 0 else u""
    nos = re.findall(u"第([0-9]+)[、～\\-]?", ttl)
    rng = re.findall(u"第([0-9]+)[～\\-]([0-9]+)條", ttl)
    n = len(set(nos))
    for a, b in rng:
        n += max(0, int(b) - int(a))          # 區間之號須補足（第77～78條＝二條）
    zh = re.findall(u"第([一二三四])重", L[i])
    spans = [s for s in re.findall(u"【([^【】]{1,120})】", L[i]) if s != u"防禦靶點"]
    ROWS.append(dict(line=i + 1, ci=ci + 1, case=ttl[5:].strip(), nw=nw, ntitle=n,
                     chap=(L[ch][2:].strip()[:12] if ch >= 0 else u""), zh=zh,
                     spans=spans, raw=L[i]))

print(u"== 甲・一案包幾條（戒文行數 vs 案題條號數）==")
print(u"戒文行數之分布：%s" % dict(sorted(collections.Counter(r["nw"] for r in ROWS).items())))
multi = [r for r in ROWS if r["nw"] >= 2]
print(u"列戒文 ≥2 條之案：%d／%d 欄" % (len(multi), len(ROWS)))
zhmulti = [r for r in multi if r["zh"]]
print(u"其中掛『第N重』者：%d 欄（掛重戒之欄共 %d）" % (
    len(zhmulti), sum(1 for r in ROWS if r["zh"])))
print(u"  逐欄（戒文條數・掛名・案題截 56 字）：")
for r in zhmulti:
    print(u"    L%-5d %d條 第%s重 %s" % (r["line"], r["nw"], u"".join(r["zh"]), r["case"][:56]))

print(u"\n== 乙・既有延伸標記語之逐欄點名 ==")
MK = [u"同構", u"同脈", u"互為表裡", u"滑坡", u"延伸", u"本書之推", u"本書之解", u"非律判", u"同一"]
tot = 0
for k in MK:
    hit = [(r["line"], s) for r in ROWS for s in r["spans"] if k in s]
    tot += len(hit)
    print(u"  %-6s %d 語 %s" % (k, len(hit), [n for n, _s in hit]))
    for n, s in hit:
        print(u"      L%d: %s" % (n, s[:110]))
print(u"  合計 %d 語・所覆欄數 %d" % (tot, len({r["line"] for r in ROWS for s in r["spans"]
                                          if any(k in s for k in MK)})))
print(u"  掛重戒之 80 欄中，已自標延伸者：%d 欄" % sum(
    1 for r in ROWS if r["zh"] and any(k in r["raw"] for k in MK)))

print(u"\n== 丙・他法益之既有詞彙（靶點語中含下列詞者全列）==")
FA = [u"和合", u"僧團", u"僧伽", u"譏嫌", u"少欲", u"知足", u"慈", u"信施", u"威儀",
      u"正法", u"公共", u"外部性", u"community", u"公信", u"中立"]
seen = set()
for k in FA:
    hit = [(r["line"], s) for r in ROWS for s in r["spans"] if k in s]
    print(u"  %-6s %2d 語" % (k, len(hit)))
    for n, s in hit:
        if (n, s) in seen:
            continue
        seen.add((n, s))
        print(u"      L%d: %s" % (n, s[:96]))

print(u"\n== 丁・無戒文法源之欄：按章歸其篇聚罪級 ==")
noW = [r for r in ROWS if r["nw"] == 0]
print(u"其數 %d 欄・按章：%s" % (len(noW), dict(collections.Counter(r["chap"] for r in noW))))
print(u"  掛重戒者 %d 欄：%s" % (sum(1 for r in noW if r["zh"]),
                              [(r["line"], u"".join(r["zh"])) for r in noW if r["zh"]]))