# -*- coding: utf-8 -*-
"""pairchk ——『同甲部第N條』對應之探器（第 137 輪立，**未成尺・不入跑批**）。

何以未成尺（第 137 輪量得・記此為往後之基）：
  ①比端之窗是『制戒因緣＋戒文＋細判』之合段，以『N竟』分段會把上一條之細判切進下一條——
     於是書中真確之對應（尼1 畜長衣→比1、尼6 乞衣→比6）反報『條號可疑』（假紅）。
     量據：尼端引文『衣已竟迦絺那衣已捨畜長衣經十日…』之最合者落在比端第2 段（0.35），
     『從非親里居士居士婦乞衣』之最合者落在第7 段（0.45）——皆偏一格。
  ②故正確之條界須取於『三十捨墮法之N』之heading・或以戒文公式『自今已去與比丘結戒…欲說戒者當如是說』
     為界，另立對位表——與他冊『同案合一之前提未齊』同一型（碼在不等於文在）。
  ③假紅比無尺更壞：它訓練執尺者忽略紅。故此器只供取證，不入 hlbattery（29 尺之數不變）。
已成之副產物（可用）：canonseg 得『甲三十捨墮之篇』窗（46171–90543，44,372 字・切 30 段・比結戒 27 見）
  與逐段核心句抽取（取『第一』個核心句，非末個——末個常是細判之釋文）。
用法：python -X utf8 _work/pairchk.py [-v]
"""
import io
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
import hulan_path as HP
import _tk
import canonseg

CLAIM = re.compile(u"甲部第([0-9一二三四五六七八九十]{1,3})條")
QUOTE = re.compile(u"「([^」]{6,220}?)」")
S = u"零一二三四五六七八九"


def cn2int(s):
    s = s.strip()
    if s.isdigit():
        return int(s)
    tot, cur = 0, 0
    for ch in s:
        if ch == u"十":
            tot += (cur or 1) * 10
            cur = 0
        elif ch in S:
            cur = S.index(ch)
    return tot + cur


def grams(t, n=4):
    return {t[i:i + n] for i in range(len(t) - n + 1)} if len(t) >= n else ({t} if t else set())


def norm_rule(text):
    t = _tk.norm(text)
    for cut in (u"若比丘尼", u"若比丘", u"比丘尼", u"尼薩耆波逸提", u"突吉羅", u"波逸提"):
        t = t.replace(cut, u"#")
    parts = [x for x in t.split(u"#") if len(x) >= 4]
    return max(parts, key=len) if parts else u""


def score(rule, core):
    """兩端戒文之『四字組重合率』（交錯異文如『自取金銀』vs『自手捉金銀』仍可對，LCS 則斷）。"""
    x, y = grams(norm_rule(rule)), grams(norm_rule(core))
    if not x or not y:
        return 0.0, u""
    inter = x & y
    best = max(inter, key=len) if inter else u""
    return len(inter) / float(min(len(x), len(y))), best


def candidates(text, btab, thr=0.34, top=3):
    sc = []
    for k, core, _chunk in btab:
        r, best = score(text, core)
        sc.append((r, k, best))
    sc.sort(reverse=True)
    got = [k for r, k, _b in sc[:top] if r >= thr]
    return got, sc[:top]


def check(lines, upto, btab=None):
    btab = btab if btab is not None else canonseg.rules(u"甲三十捨墮之篇")
    ok = doubt = lost = 0
    hits = []
    for i in range(min(upto, len(lines))):
        s = lines[i].replace(u"*", u"")
        if u"甲部第" not in s:
            continue
        for m in CLAIM.finditer(s):
            N = cn2int(m.group(1))
            pre = s[:m.start()]
            qs = [q for q in QUOTE.findall(pre) if len(_tk.norm(q)) >= 10]
            if not qs:
                lost += 1
                hits.append((i + 1, N, u"無戒文可查", u"", u""))
                continue
            rule = qs[-1]
            got, top = candidates(rule, btab)
            detail = u"｜".join(u"%d:%.2f(%s)" % (k, r, b[:6]) for r, k, b in top)
            if not got:
                lost += 1
                hits.append((i + 1, N, u"未定位", rule[:26], detail))
            elif N in got:
                ok += 1
                hits.append((i + 1, N, u"合", rule[:26], detail))
            else:
                doubt += 1
                hits.append((i + 1, N, u"條號可疑", rule[:26], detail))
    return ok, doubt, lost, hits, len(btab)


def main():
    lines = io.open(HP.SRC, encoding="utf-8-sig").read().replace("\r\n", "\n").split("\n")
    apx = next(i for i, s in enumerate(lines) if s.startswith(u"# 附錄"))
    ok, doubt, lost, hits, nb = check(lines, apx)
    print(u"管轄｜稱『甲部第N條』%d 枚（合 %d・可疑 %d・未定位 %d）｜比端切條 %d" % (
        ok + doubt + lost, ok, doubt, lost, nb))
    if u"-v" in sys.argv:
        for ln, N, tag, rule, extra in hits:
            print(u"   L%-5d 第%-3d｜%-6s｜%s｜%s" % (ln, N, tag, rule, extra))
    bad = [h for h in hits if h[2] == u"條號可疑"]
    neg = ntest()
    print(u"負測｜%s" % neg)
    # 探器不判成敗：條界未準之前，紅是假紅、綠是假綠，故一律退 0 而把可疑如實印出。
    print(u"探器｜可疑 %d・未定位 %d（皆因比端『竟』分段把細判切進他條，非書之病）" % (len(bad), lost))
    return 0


def ntest():
    btab = canonseg.rules(u"甲三十捨墮之篇")
    a = candidates(u"若比丘尼，衣已竟、迦絺那衣已捨，畜長衣經十日不淨施得持。若過，尼薩耆波逸提。", btab)[0]
    b = candidates(u"若比丘尼，知物向僧，自求入己，尼薩耆波逸提。", btab)[0]
    c = candidates(u"若比丘尼，自取金銀、若錢，若教人取、若口可受，尼薩耆波逸提。", btab)[0]
    d = candidates(u"若比丘尼，決無此等句式之假戒文一二三四五六七八九十。", btab)[0]
    good = (1 in a and 30 in b and 18 in c and not d)
    return u"異文中 1（得%s）・僧物中 30（得%s）・金銀中 18（得%s）・假文不中（得%s）｜%s" % (
        a, b, c, d, u"四桩俱合" if good else u"有未合")


if __name__ == u"__main__":
    sys.exit(main())
