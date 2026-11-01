# -*- coding: utf-8 -*-
"""canonseg.py ——《四分律》篇聚之窗口定位器（第 136 輪立，與 canonvol 之卷別定位器並列）。

緣起：書中已有『此篇之內凡 N 見』一類宣稱（第 135 輪 K1b），卷別有 `canonvol` 而篇聚無器，
      故此类宣稱只能由一次性之刀自量，不可由尺覆核。今立窗表：以『起標』至『迄標』定一段語料。
口徑：①窗口以語料平文（`_tk.VINAYA`）之字索引計，索引不对外示人——書中只標篇題兩端，不落數字；
      ②每窗須自證：長度・條次之界（N竟 枚數）・篇內某詞之見數——自證不合即退 1（尺不取信無窗之表）；
      ③窗名須與書中所稱之篇名相合，書中稱『尼三十捨墮之篇』者即此表之 key。
用法：python -X utf8 _work/canonseg.py            # 自證全表
      python -X utf8 _work/canonseg.py --q 窗名 詞  # 某窗內某詞之見數
"""
import io
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
import _tk

V = _tk.VINAYA
# 窗名 → (起標, 迄標)。起訖俱取篇題之首見（本地語料無逐卷之題，故以篇題定界）。
SEG = {
    u"尼三十捨墮之篇": (u"三十捨墮法爾時佛在舍衛國", u"一百七十八單提法"),
    u"甲三十捨墮之篇": (u"三十捨墮法之一", u"九十單提法之一"),
}
JING = re.compile(u"([一二三四五六七八九十]{1,3})竟")
CORE = re.compile(u"若比[丘尼].{3,110}?尼薩耆波逸提")


def rules(name, upto=30):
    """某篇聚之逐條：以『N竟』為界（戒本連誦之體例），取條末之核心句（若比丘…尼薩耆波逸提）。
       回 [(條次, 核心句, 整段)]；核心句缺者回空字（因緣長段而戒文在别處者）。"""
    _a, _b, seg = window(name)
    pos = [m.start() for m in JING.finditer(seg)]
    out, prev = [], 0
    for k, p in enumerate(pos[:upto]):
        chunk = seg[prev:p]
        prev = p
        ms = CORE.findall(chunk)
        # 取『最長』之核心句：一段之內戒文屢見（略句・全句・釋文所引），
        # 取首會挑到略句（『若比丘畜長衣者尼薩耆波逸提』）、取末會挑到細判釋文（137・138 兩輪各犯一次），
        # 兩者與他端長句皆零重合——即 137 假紅之源。最長式方是本條之全相。
        out.append((k + 1, max(ms, key=len) if ms else u"", chunk))
    return out


FORM = re.compile(u"若.{3,140}?尼薩耆波逸提")
# 戒文以『若』起而不必以『若比丘』起：比端第10 條之戒相作『若不得衣四反五反六反在前默然住得衣者善…』（139 量得：
# 舊式只認『若比[丘尼]』起頭遂漏此句，把書中如實之『尼端一字不易』報成未定位——『尺瞎而書如實』者先修器不改書）。
# 亦不可禁句內之『若』（戒文自有『若過』『若不得衣』之疊），只以長度為限：過長者非一句之相。


def formulas(name, upto=30):
    """逐條之全部戒文式（略句・全句・釋文所引俱收）：回 [(條次, [句子…])]。
       對應之判對一條之諸式取最大相似——只憑一式必偏（138 之教）。"""
    _a, _b, seg = window(name)
    pos = [m.start() for m in JING.finditer(seg)]
    out, prev = [], 0
    for k, p in enumerate(pos[:upto]):
        chunk = seg[prev:p]
        prev = p
        seen, arr = set(), []
        for m in FORM.finditer(chunk):
            t = m.group(0)
            if t not in seen:
                seen.add(t)
                arr.append(t)
        out.append((k + 1, arr))
    return out


def window(name):
    a0, b0 = SEG[name]
    a = V.find(a0)
    if a < 0:
        raise ValueError(u"起標失：%s" % a0)
    if b0 is None:
        b = len(V)
    else:
        b = V.find(b0, a)
        if b < 0:
            raise ValueError(u"迄標失：%s" % b0)
    return a, b, V[a:b]


def count_in(name, word):
    _a, _b, seg = window(name)
    return seg.count(_tk.norm(word)), len(seg)


def selftest():
    bad = []
    print(u"篇聚之窗｜%d 座" % len(SEG))
    for name in SEG:
        try:
            a, b, seg = window(name)
        except ValueError as e:
            bad.append((name, e))
            continue
        jing = len(re.findall(u"[一二三四五六七八九十]{1,3}竟", seg))
        kj = seg.count(_tk.norm(u"自今已去與比丘尼結戒"))
        kb = seg.count(_tk.norm(u"自今已去與比丘結戒"))
        print(u"  %-18s｜%d–%d｜%6d 字｜N竟 %2d｜尼結戒 %2d 見｜比結戒 %2d 見" % (
            name, a, b, len(seg), jing, kj, kb))
        if not (0 < a < b <= len(V)):
            bad.append((name, u"界不合法"))
        if len(seg) < 500:
            bad.append((name, u"窗過短"))
    k, ln = count_in(u"尼三十捨墮之篇", u"自今已去與比丘尼結戒")
    one, _ = count_in(u"尼三十捨墮之篇", u"欲說戒者當如此說")
    print(u"自證｜尼三十捨墮之篇：結戒 %d 見（宜 13）・『欲說戒者當如此說』%d 見（宜 1）・窗長 %d" % (k, one, ln))
    if k != 13 or one != 1:
        bad.append((u"尼三十捨墮之篇", u"與第 135 輪量得不合"))
    for name, 宜 in ((u"甲三十捨墮之篇", 30), (u"尼三十捨墮之篇", 30)):
        rs = rules(name)
        core = [r for r in rs if r[1]]
        print(u"自證｜%s：切 %d 條（宜 %d）・有核心句 %d 條｜末條『%s』" % (
            name, len(rs), 宜, len(core), (rs[-1][1] if rs else u"")[:18]))
        if len(rs) != 宜:
            bad.append((name, u"切條數不合：%d" % len(rs)))
    print(u"判：%s" % (u"窗表俱合" if not bad else u"病 %d 事" % len(bad)))
    for x in bad:
        print(u"   %s｜%s" % x)
    return bad


if __name__ == u"__main__":
    A = sys.argv[1:]
    if u"--q" in A:
        i = A.index(u"--q")
        c, ln = count_in(A[i + 1], A[i + 2])
        print(u"%s｜%s｜窗內 %d 見｜窗長 %d 字" % (A[i + 1], A[i + 2], c, ln))
        sys.exit(0)
    sys.exit(1 if selftest() else 0)
