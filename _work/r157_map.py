# -*- coding: utf-8 -*-
"""第 157 輪立案之單一法源（r157_map）：九十單提五板塊之條號歸屬＋舊案例→新章板塊之映射。

由：作者 2026-11-10 明令採外路報告之四維重構（丁案），並限「章次與章數不動」（仍二十一章）。
裁：報告之五板塊清單自檢不 MECE——86 重出（且誤置為『暗室』；附錄實作「作骨、牙、角針筒刳刮」）、
    46（誑騙同行先與食後驅逐）與 51（飲酒）未歸，合計 88／90。今裁定三號俱歸板塊五，遂 1〜90 各歸一次。
    歸屬以**戒名**定（附錄可核），不以報告之號為據；此表是唯一法源，施工之刀與矩陣俱由此取，不兩抄。
口徑：板塊一〜三歸第八章，板塊四〜五歸第九章；一案跨板塊者須拆（SPLIT 明列其號），
    拆後之新案號由本器算，不手排。
用法：python -X utf8 _work/r157_map.py        # 自檢＋印新舊對照（唯讀，不寫書）
"""
import io
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, "_work"))
import hulan_path as HP  # noqa: E402

U = u"零一二三四五六七八九"
CN = {c: i for i, c in enumerate(U)}
CN[u"〇"] = 0

THEME_NAME = {
    1: u"言語與知見防線",
    2: u"空間幾何與兩性隔離",
    3: u"飲食與餐桌公義",
    4: u"微觀生態與敬畏生命",
    5: u"人際秩序・司法與組織邊界（含物資規格）",
}
CH_OF = {1: u"八", 2: u"八", 3: u"八", 4: u"九", 5: u"九"}
CH_TITLE = {
    u"八": u"第八章 九十單提（一）：言語、空間與飲食",
    u"九": u"第九章 九十單提（二）：生態、人際與司法",
}

# 條號→板塊（報告之清單＋三號之裁；以戒名核過）
_LISTS = {
    1: [1, 2, 3, 7, 8, 12, 13, 54, 63] + list(range(68, 74)),
    2: [4, 5, 6, 9, 27, 28, 30, 43, 44, 45],
    3: list(range(31, 43)),
    4: [10, 11, 19, 20, 57, 61, 62],
    5: ([14, 15, 16, 17, 18] + list(range(21, 27)) + [29, 46, 47, 48, 49, 50, 51, 52, 53,
        55, 56, 58, 59, 60, 64, 65, 66, 67] + list(range(74, 91))),
}
THEME = {}
for _t, _ns in _LISTS.items():
    for _n in _ns:
        assert _n not in THEME, u"條號重出：%d" % _n
        THEME[_n] = _t
assert sorted(THEME) == list(range(1, 91)), u"未窮盡：%s" % sorted(set(range(1, 91)) - set(THEME))

# 跨板塊之案須拆：(舊章, 舊案號) → [(板塊, [條號]), …]
SPLIT = {
    (u"九", 10): [(1, [63]), (5, [46])],
    (u"九", 11): [(4, [57, 61, 62]), (5, [56, 60, 65])],
}

NUM = re.compile(u"第([0-9〇零一二三四五六七八九十、，～~\\-]+)條")


def cn2int(s):
    if s.isdigit():
        return int(s)
    if s == u"十":
        return 10
    if len(s) == 1:
        return CN.get(s, -1)
    if s.startswith(u"十"):
        return 10 + (CN.get(s[1:], 0) if len(s) > 1 else 0)
    if u"十" in s:
        a, b = s.split(u"十", 1)
        return CN.get(a, 1) * 10 + (CN.get(b, 0) if b else 0)
    return -1


def nums_of(title):
    out = []
    for g in NUM.findall(title):
        for piece in re.split(u"[、，]", g):
            piece = piece.strip()
            if not piece:
                continue
            m = re.split(u"[～~\\-]", piece)
            if len(m) == 2:
                a, b = cn2int(m[0]), cn2int(m[1])
                if a > 0 and b > 0:
                    out.extend(range(min(a, b), max(a, b) + 1))
            else:
                v = cn2int(piece)
                if v > 0:
                    out.append(v)
    return sorted(set(out))


def cases():
    """自今書取第八・九章之案例：[(章, 案號, 行 index, 題, 條號)]。"""
    L = io.open(HP.SRC, encoding="utf-8", newline=u"").read().split(u"\r\n")
    H1 = [(i, l) for i, l in enumerate(L) if l.startswith(u"# ")]
    out = []
    for k, (i, l) in enumerate(H1):
        m = re.match(u"^# 第([八九])章", l)
        if not m:
            continue
        z = H1[k + 1][0] if k + 1 < len(H1) else len(L)
        for j in range(i, z):
            mm = re.match(u"^#### 案例([一二三四五六七八九十]+)：(.*)$", L[j])
            if mm:
                out.append((m.group(1), cn2int(mm.group(1)), j, mm.group(2).strip(),
                            nums_of(mm.group(2))))
    return out


def int2cn(n):
    if n < 10:
        return U[n]
    if n < 20:
        return u"十" + (U[n % 10] if n % 10 else u"")
    return U[n // 10] + u"十" + (U[n % 10] if n % 10 else u"")


def plan():
    """回 [(新章, 板塊, 新案號, 舊章, 舊案號, 條號, 舊題, 拆否)]，新案號由本器算。
       板塊內之序以**最小條號**為鍵（客觀可覆算，不手排名單）；板塊五既含物資規格，
       其序遂與戒本次第相近，此為自設之口徑，記於此以免後人疑其亂。"""
    cs = cases()
    buckets = {t: [] for t in THEME_NAME}
    for ch, no, j, title, ns in cs:
        assert ns, u"案題無條號可取：第%s章案例%d %s" % (ch, no, title[:40])
        ts = sorted({THEME[n] for n in ns if n in THEME})
        foreign = [n for n in ns if n not in THEME]
        assert not foreign, u"條號出九十之外：%s（%s）" % (foreign, title[:30])
        if len(ts) == 1:
            buckets[ts[0]].append((ch, no, ns, title, False))
        else:
            sp = SPLIT.get((ch, no))
            assert sp, u"一案跨板塊 %s 而未列 SPLIT：第%s章案例%d（%s）" % (ts, ch, no, title[:36])
            assert sorted(n for _t, xs in sp for n in xs) == ns, u"SPLIT 之號與案題不合：%s vs %s" % (sp, ns)
            for t, xs in sp:
                buckets[t].append((ch, no, xs, title, True))
    rows, cnt = [], {u"八": 0, u"九": 0}
    for t in sorted(buckets):
        ch = CH_OF[t]
        for ch0, no0, ns, title, sp in sorted(buckets[t], key=lambda x: (min(x[2]), x[0], x[1])):
            cnt[ch] += 1
            rows.append((ch, t, cnt[ch], ch0, no0, ns, title, sp))
    return rows, cnt


def main():
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    cs = cases()
    rows, cnt = plan()
    print(u"【自檢】條號 1〜90 各歸一次：%s｜板塊之數 %s" % (
        u"合" if sorted(THEME) == list(range(1, 91)) else u"不合",
        u"・".join(u"%s=%d" % (THEME_NAME[t][:6], sum(1 for v in THEME.values() if v == t)) for t in sorted(THEME_NAME))))
    print(u"【舊案】第八章 %d 案・第九章 %d 案（合 %d）" % (
        sum(1 for c in cs if c[0] == u"八"), sum(1 for c in cs if c[0] == u"九"), len(cs)))
    print(u"【新案】第八章 %d 案・第九章 %d 案（合 %d）｜須拆之案 %d（拆出 %d 案）" % (
        cnt[u"八"], cnt[u"九"], sum(cnt.values()), len(SPLIT), sum(len(v) for v in SPLIT.values())))
    covered = sorted(n for r in rows for n in r[5])
    print(u"【覆蓋】新案所攝條號 %d／90｜缺 %s｜重 %s" % (
        len(set(covered)), sorted(set(range(1, 91)) - set(covered)),
        sorted({n for n in covered if covered.count(n) > 1})))
    print(u"\n【新舊對照】（新章・板塊・新案號 ← 舊章案號｜條號｜拆）")
    last = None
    for ch, t, new, ch0, no0, ns, title, sp in rows:
        if (ch, t) != last:
            print(u"  ── %s・板塊%d %s" % (CH_TITLE[ch], t, THEME_NAME[t]))
            last = (ch, t)
        print(u"     第%s章案例%s ← 第%s章案例%s｜%s%s" % (
            ch, int2cn(new), ch0, int2cn(no0), u"、".join(str(x) for x in ns), u"〔拆〕" if sp else u""))
        print(u"        舊題：%s" % title[:78])
    return 0


if __name__ == u"__main__":
    sys.exit(main())
