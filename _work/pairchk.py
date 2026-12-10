# -*- coding: utf-8 -*-
"""第 30 尺：尼・比『同制』條號對應之核（pairchk）——書中稱尼端某條『同甲部第N條』者，N 須即該戒文在比端之條次。

緣起：第十四章（尼捨墮）全章之結構立於『同制／不共』之判，書中逐條標『同甲部第N條』，
      而歷尺只校指針可達（apxchk）・戒文逐字（hlchk），無人校『兩端條號之對應』本身。
口徑（137・138 兩輪量得，兩輪各犯一病，俱記於此）：
  ①不作全句包含——兩端戒文本有異文（比端『迦絺那衣已出…得畜』、尼端『已捨…得持』），全句比對則真對應報無據；
  ②不作一條一式——一段之內戒文屢見（略句・全句・釋文所引），取首取末皆會挑錯
     （137 取末→抓到細判釋文；138 取首→抓到略句『若比丘畜長衣者』，兩者與他端長句零重合＝假紅之源）；
     今對 `canonseg.formulas` 之一條諸式取最大重合（四字組重合率），方不漏；
  ③閾 0.34 由產物推：可對者落在 0.50–1.00，異文過大者落在 0.00–0.20，兩群之間有空隙，閾置隙中；
  ④三判：合（候選含 N）・可疑（候選非空而不含 N，紅）・未定位（候選空，軟報不紅——
     如『自取金銀若錢若教人取』對『自手捉金銀若錢教人捉』、『知物向僧』對『知是僧物』，
     義同字異，文字無從證。不判非放行：此類須人工，且如實印其枚數）。
分工：apxchk 管指針可達，negchk 管否定宣稱，occchk 管見數宣稱，本尺管兩端條號之對應——句式互斥。
管轄自印：宣稱枚數・合・可疑・未定位・比端條數・一條諸式之總枚（切條若失或管轄為空，綠即假綠）。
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
# 書中自限之註（義同字異・同一時制之兩面・與比丘端同）：有此註者，『文字無從證』不屬缺漏，
# 列『已註』而不占軟報之名（豁免亦是宣稱，故把所認之詞列明於此）。
NOTED = re.compile(u"義同字異|字異義同|同一時制之兩面|與比丘端同|異文")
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
    """btab = canonseg.formulas(...)：對每條之諸戒文式取最大重合，方不漏略句與全句之異。"""
    sc = []
    for k, arr in btab:
        best = max([score(text, c) for c in arr] or [(0.0, u"")], key=lambda x: x[0])
        sc.append((best[0], k, best[1]))
    sc.sort(reverse=True)
    got = [k for r, k, _b in sc[:top] if r >= thr]
    return got, sc[:top]


def check(lines, upto, btab=None):
    btab = btab if btab is not None else canonseg.formulas(u"甲三十捨墮之篇")
    ok = doubt = lost = weak = noted = 0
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
            first = top[0] if top else (0.0, 0, u"")
            tail = s[m.start():m.start() + 90]          # 自限之註只認本句之內（宣稱之後 90 字）
            if N in got:
                ok += 1
                hits.append((i + 1, N, u"合", rule[:26], detail))
            elif got:
                doubt += 1
                hits.append((i + 1, N, u"條號可疑", rule[:26], detail))
            elif first[1] == N and first[0] >= 0.05:
                if NOTED.search(tail):
                    noted += 1
                    hits.append((i + 1, N, u"已註", rule[:26], detail))
                else:
                    weak += 1                   # 最佳者即所稱之條，惟異文過大，重合未及閾——弱證，不紅
                    hits.append((i + 1, N, u"合（弱證）", rule[:26], detail))
            elif NOTED.search(tail):
                noted += 1
                hits.append((i + 1, N, u"已註", rule[:26], detail))
            else:
                lost += 1
                hits.append((i + 1, N, u"未定位", rule[:26], detail))
    return ok, doubt, lost, hits, len(btab), weak, noted


def main():
    lines = io.open(HP.SRC, encoding="utf-8-sig").read().replace("\r\n", "\n").split("\n")
    apx = next((i for i, s in enumerate(lines) if s.startswith(u"# 附錄")), len(lines))
    if not any(u"甲部第" in s for s in lines[:apx]):
        neg0 = ntest()
        print(u"管轄｜稱『甲部第N條』0 枚（新稿改為篇名＋漢序，無此表述）")
        print(u"負測｜%s" % neg0)
        print(u"未｜甲部條號對應軸管轄 0，不判（非尺啞；負測仍中方可信）")
        return 0 if neg0.endswith(u"俱合") else 1
    ft = canonseg.formulas(u"甲三十捨墮之篇")
    ok, doubt, lost, hits, nb, weak, noted = check(lines, apx, btab=ft)
    print(u"管轄｜稱『甲部第N條』%d 枚（合 %d・弱證 %d・已註 %d・未定位 %d・可疑 %d）｜比端 %d 條・一條諸式共 %d 句" % (
        ok + doubt + lost + weak + noted, ok, weak, noted, lost, doubt, nb,
        sum(len(a) for _k, a in ft)))
    for ln, N, tag, rule, extra in hits:
        if tag not in (u"合",) or u"-v" in sys.argv:
            print(u"   L%-5d 第%-3d｜%-8s｜%s｜%s" % (ln, N, tag, rule, extra))
    neg = ntest()
    print(u"負測｜%s" % neg)
    if doubt:
        print(u"判：%d 枚條號可疑" % doubt)
        return 1
    if not ok:
        print(u"判：管轄為空（無一枚可對）——綠非綠")
        return 1
    if lost or weak or noted:
        print(u"（弱證 %d・已註 %d・未定位 %d：字異而條可指、書中已自註義同字異、文字全無從證——皆軟報不紅）" % (
            weak, noted, lost))
    print(u"判：可對之條號俱合" if neg.endswith(u"俱合") else u"判：尺不自證，退")
    return 0 if neg.endswith(u"俱合") else 1


def ntest():
    """須逮者：錯號報可疑・假戒文無候選；須放者：對號報合・異文過大只落未定位而不紅。"""
    ft = canonseg.formulas(u"甲三十捨墮之篇")
    zhi = candidates(u"若比丘尼，自求縷使非親里織師織作衣者，尼薩耆波逸提。", ft)[0]
    chang = candidates(u"若比丘尼，衣已竟、迦絺那衣已捨，畜長衣經十日不淨施得持。若過，尼薩耆波逸提。", ft)[0]
    xi = candidates(u"若比丘尼，知物向僧，自求入己，尼薩耆波逸提。", ft)[0]
    jia = candidates(u"若比丘尼，決無此等句式之假戒文一二三四五六七八九十。", ft)[0]
    # 錯號之判：以同一戒文而稱第5條 → 第5 不在候選（候選只含 23）＝可疑
    wrong = (23 in zhi) and (5 not in zhi)
    good = (23 in zhi) and (1 in chang) and (not xi) and (not jia) and wrong
    return u"織衣含23 %s・含畜長衣1 %s・知物向僧不判 %s・假文不中 %s・錯號可逮 %s｜%s" % (
        u"是" if 23 in zhi else u"否", u"是" if 1 in chang else u"否",
        u"是" if not xi else u"否（得%s）" % xi, u"是" if not jia else u"否",
        u"是" if wrong else u"否", u"五桩俱合" if good else u"有未合")


if __name__ == u"__main__":
    sys.exit(main())
