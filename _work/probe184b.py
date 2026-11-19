# -*- coding: utf-8 -*-
"""第 184 輪・探針乙（唯讀）：靶點欄之案級對位——掛名 × 該案戒文罪級。

外路一案：「防禦靶點機械貼標籤」。欲立判準，先量三事：
  ① 每欄掛何名（第N重／僧殘／他法益），屬何案何章；
  ② 該案【條文】之罪級為何（波羅夷／僧殘／捨墮／單提／眾學…）——
     掛「根本重戒」而本罪非波羅夷者，即「延伸論證」而非「本罪」，其數須點名；
  ③ 書中已有之「延伸」標記成例（第某輪曾於案例七靶點標『盜戒之延伸…本書之推』）凡幾處。
只量不改。用法：python -X utf8 _work/probe184b.py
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
NEXT = re.compile(u"^\\s*(?:\\*\\s*)?(?:\\*\\*)?【")
heads = [i for i, l in enumerate(L) if HEAD.match(l)]


def prev(i, pat):
    # 用 search 而非 match：【條文】之實形前冠 `> **【`，match 自行首起判即 0 命中（第一版之器病）
    for j in range(i - 1, -1, -1):
        if re.search(pat, L[j]):
            return j
    return -1


def block(i, limit=40):
    out = [L[i]]
    j = i + 1
    while j < len(L) and j - i < limit:
        s = L[j].strip()
        if not s or NEXT.match(L[j]):
            break
        out.append(L[j])
        j += 1
    return u"\n".join(out)


# 罪級之法源：本案【…條文】／【…戒文】諸行（一案可列多條，故取其集合）。
# 第一版只認【條文】一形，得 12／134；第二版認「第N條 條文」得 78／134——
# 實形尚有【第五波羅夷·條文】【第10、11條 條文】【不定法第1條 條文】（見探針丙戊），
# 故今改通式：凡【…條文】／【…戒文】皆收。犍度諸案本無戒文，另以【律制】為次法源。
WEN = re.compile(u"【[^【】]{0,28}(?:條文|戒文)】：")
LU = re.compile(u"【律制】：")
GRADE = [(u"波羅夷", u"波羅夷"), (u"僧伽婆尸沙", u"僧殘"), (u"僧殘", u"僧殘"),
         (u"尼薩耆波逸提", u"捨墮"), (u"波逸提", u"單提"), (u"波羅提提舍尼", u"悔過"),
         (u"突吉羅", u"突吉羅"), (u"越毘尼", u"越毘尼")]
ORDER = [g for _k, g in GRADE]


def grades_of(txt):
    hits = {g for k, g in GRADE if k in txt}
    # 「尼薩耆波逸提」字面含「波逸提」；唯二者次數相等時方無獨立之單提條
    if txt.count(u"尼薩耆波逸提") >= txt.count(u"波逸提"):
        hits.discard(u"單提")
    return sorted(hits, key=ORDER.index)


ROWS = []
for i in heads:
    ci = prev(i, u"^#### ")
    ch = prev(i, u"^# 第[一二三四五六七八九十]+章")
    lo = max(ci + 1, 0)
    wen = [L[j] for j in range(lo, i) if WEN.search(L[j])]
    tb = u"\n".join(wen)
    gs = grades_of(tb)
    src = u"戒文" if gs else u""
    if not gs:
        tb = u"\n".join(block(j) for j in range(lo, i) if LU.search(L[j]))
        gs = grades_of(tb)
        src = u"律制" if gs else u"（無法源）"
    b = L[i]
    spans = [s for s in re.findall(u"【([^【】]{1,120})】", b) if s != u"防禦靶點"]
    zh = re.findall(u"第([一二三四])重", b)
    ROWS.append(dict(line=i + 1, case=(L[ci][5:].strip() if ci >= 0 else u"（無案題）"),
                     chap=(L[ch][2:].strip()[:12] if ch >= 0 else u"（無章）"),
                     grades=gs, grade=(u"＋".join(gs) if gs else u"（無法源）"), src=src,
                     nwen=len(wen), spans=spans, zh=zh, raw=b, tblk=tb))

print(u"== 甲・欄數與案數 ==")
print(u"靶點欄 %d｜案例標題 %d｜欄所屬案例去重 %d" % (
    len(ROWS), sum(1 for l in L if l.startswith(u"#### 案例")), len({r["case"] for r in ROWS})))
print(u"罪級法源：%s" % dict(collections.Counter(r["src"] for r in ROWS)))
print(u"\n-- 戒文之樣（第一欄，截 200 字）--")
print(ROWS[0]["tblk"][:200])
print(u"\n-- 無法源者逐欄點名 --")
for r in ROWS:
    if r["src"] == u"（無法源）":
        print(u"  L%-5d %-9s %s" % (r["line"], r["chap"], r["case"][:60]))

print(u"\n== 乙・掛『第N重』× 本案罪級 之交叉表 ==")
CT = collections.Counter()
for r in ROWS:
    for z in r["zh"]:
        CT[(z, r["grade"])] += 1
cols = sorted({r["grade"] for r in ROWS if r["zh"]}, key=lambda g: (g == u"（無法源）", g))
for g in cols:
    print(u"  %-14s 第一重 %2d・第二重 %2d・第三重 %2d・第四重 %2d" % (
        g, CT[(u"一", g)], CT[(u"二", g)], CT[(u"三", g)], CT[(u"四", g)]))
print(u"  掛重戒之欄共 %d｜其中本案戒文含波羅夷者 %d" % (
    sum(1 for r in ROWS if r["zh"]), sum(1 for r in ROWS if r["zh"] and u"波羅夷" in r["grades"])))

print(u"\n== 丙・掛根本重戒而本罪非波羅夷者（延伸論證之候選）==")
ext = [r for r in ROWS if r["zh"] and u"波羅夷" not in r["grades"]]
print(u"其數：%d 欄（掛重戒之欄共 %d）" % (len(ext), sum(1 for r in ROWS if r["zh"])))
print(u"  按罪級分：%s" % dict(collections.Counter(r["grade"] for r in ext)))
mk = [r for r in ext if any(k in r["raw"] for k in (u"延伸", u"本書之推", u"同構", u"同脈", u"滑坡", u"互為表裡"))]
print(u"其中已自標『延伸／本書之推／同構／同脈／滑坡／互為表裡』者：%d 欄" % len(mk))
for r in mk:
    print(u"    L%d %s" % (r["line"], r["case"][:50]))
print(u"全書靶點欄含『延伸』者：%d｜含『本書之推』者：%d" % (
    sum(1 for r in ROWS if u"延伸" in r["raw"]), sum(1 for r in ROWS if u"本書之推" in r["raw"])))

print(u"\n== 丁・第二重（盜戒）之掛：逐欄點名 ==")
for r in ROWS:
    if u"二" in r["zh"]:
        print(u"L%-5d %-9s %-16s %s" % (r["line"], r["chap"], r["grade"], r["case"][:64]))
print(u"\n== 戊・第三重（殺戒）之掛：逐欄點名 ==")
for r in ROWS:
    if u"三" in r["zh"]:
        print(u"L%-5d %-9s %-16s %s" % (r["line"], r["chap"], r["grade"], r["case"][:64]))
print(u"\n== 戊二・第一重（淫戒）之掛：逐欄點名 ==")
for r in ROWS:
    if u"一" in r["zh"]:
        print(u"L%-5d %-9s %-16s %s" % (r["line"], r["chap"], r["grade"], r["case"][:64]))

print(u"\n== 己・報告所舉五事之靶點原形 ==")
KEY = [u"藏衣", u"乞美食", u"七日藥", u"生草", u"瞻病"]
for k in KEY:
    hit = [r for r in ROWS if k in r["case"] or k in r["raw"] or k in r["tblk"]]
    print(u"\n-- %s：%d 欄 --" % (k, len(hit)))
    for r in hit[:4]:
        print(u"  L%d %s｜%s｜罪級 %s" % (r["line"], r["chap"], r["case"][:56], r["grade"]))
        print(u"    靶點：%s" % r["raw"].strip()[:300])

print(u"\n== 庚・書中既有之『延伸／本書之推』標記與判準宣告（全書搜，不限靶點欄）==")
for k in [u"延伸", u"本書之推", u"律之呵責", u"兩處用『重』字不同義", u"城牆", u"以號為經",
          u"居士生慢", u"消耗信施"]:
    hits = [i + 1 for i, l in enumerate(L) if k in l]
    print(u"  %-16s %2d 行 %s" % (k, len(hits), hits[:10]))
    for i in hits[:2]:
        print(u"      L%d: %s" % (i, L[i - 1].strip()[:150]))

print(u"\n== 辛・案例骨架之欄名普查（【…】：之形）與罪級之法源 ==")
lab = collections.Counter()
for l in L:
    for m in re.finditer(u"【([^【】：]{2,24})】：", l):
        lab[m.group(1)] += 1
for k, v in lab.most_common(24):
    print(u"  %4d  【%s】：" % (v, k))
print(u"\n-- 七日藥案之骨架（L2197 起至靶點，各截 90 字）--")
for j in range(2196, 2206):
    print(u"  L%d: %s" % (j + 1, L[j][:90]))
print(u"\n-- 第七章案例七靶點全文（L2032）--")
print(u"  " + L[2031].strip())
