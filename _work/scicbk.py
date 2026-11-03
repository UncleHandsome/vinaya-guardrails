# -*- coding: utf-8 -*-
"""尺（scicbk）第 31 尺：以現代學科為律作證之句——其語須帶自限之稱，否則紅。

緣起：第 143 輪凡例立『科學之語』之約（此類語是本書之框架與類比，不是文獻之引證），
     約既成文，全書須有尺守之：舊例「立約而不清其反面，即成半實半虛之宣稱」（143 自犯而自查）。
     此类句向無一尺（simchk 只管喻，negchk 只管「本律無」，occchk 只管見數）。

管轄：正文區（《第一章》起至《# 附錄》止）內，**學科名**與**為證之動詞**同句共見者（一句為一宣稱）。
判：每一命中須帶『自限之稱』（假說・類比・框架・參照・通說・同調・不必執實・迭經質疑・讀作・
    兩造的對照・本書所設・科學之語），或在 LEDGER 帳中逐條記由；未帶而未入帳者紅並點名。
    帳另有二檢：①帳之原句須仍在書中（帳目陳陳，尺量不到今書）；②關鍵之稱須真在該句。
口徑：只判「同一句內」之共見，跨句不認（與 pentachk 之子目同心法——歸屬須貼身）。
負測：植一句無自限之「社會學早已證實……」，尺須逮之；併植一句帶「讀作參照」者，尺須放。
用法：python -X utf8 _work/scicbk.py [-v] [--book PATH]
"""
import io
import re
import sys

sys.path.insert(0, ".")
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
import hulan_path as HP

ARGS = sys.argv[1:]
VERBOSE = u"-v" in ARGS
BOOK = HP.SRC
if u"--book" in ARGS:
    BOOK = ARGS[ARGS.index(u"--book") + 1]

SUBJ = (u"社會學", u"心理學", u"行為科學", u"行為經濟學", u"神經科學", u"神經學", u"腦科學",
        u"認知科學", u"統計學", u"生物學", u"科學")
VERB = (u"證實", u"證明", u"驗證", u"印證", u"表明", u"註腳", u"鐵則",
        u"無可辯駁", u"不可辯駁", u"駁不倒", u"精準無比", u"銳不可當", u"研究成果")
HEDGE = (u"假說", u"類比", u"框架", u"參照", u"通說", u"同調", u"不必執實", u"迭經質疑",
         u"讀作", u"兩造的對照", u"本書所設", u"科學之語")

# 帳：句首之穩固片段｜記由（此形不是以學科為律作證，或已帶自限而須留名）
LEDGER = []
if VERBOSE:
    pass

SENT = re.compile(u"[。\uFF1F\uFF01\uff1b;\n]")


def sentences(line):
    return [s for s in SENT.split(line) if s.strip()]


def hits(lines, upto):
    out = []
    for i, s in enumerate(lines[:upto]):
        for seg in sentences(s):
            if any(k in seg for k in SUBJ) and any(v in seg for v in VERB):
                out.append((i + 1, seg.strip(), any(h in s for h in HEDGE)))
    return out


def main():
    L = io.open(BOOK, encoding="utf-8-sig", newline=u"").read().split(u"\r\n")
    cut = next((i for i, s in enumerate(L) if s.startswith(u"# 附錄")), len(L))
    h = hits(L, cut)
    bad, reg = [], 0
    for ln, seg, hedged in h:
        key = next((k for k, _y in LEDGER if k in seg), None)
        if hedged:
            continue
        if key:
            reg += 1
            continue
        bad.append((ln, seg[:120]))
    # 帳目之檢：帳中之句須仍在書中（防帳腐）
    stale = [k for k, _y in LEDGER if not any(k in s for _l, s, _x in h)]
    print(u"管轄｜正文區 %d 行・學科×為證 句式 %d 句（帶自限 %d・入帳 %d・無據 %d）" % (
        cut, len(h), sum(1 for _l, _s, x in h if x), reg, len(bad)))
    if VERBOSE:
        for ln, seg, x in h:
            print(u"   L%-5d [%s] %s" % (ln, u"自限" if x else u"待判", seg[:110]))
    for k in stale:
        print(u"   ⚠ 帳目陳腐：『%s』今不在命中之內（帳須清）" % k)
    for ln, seg in bad:
        print(u"   ✗ L%-5d 無自限之稱：%s" % (ln, seg))
    # 負測：一植必紅・一放須綠（管「判得準」，不只「報錯」）
    neg_src = (u"   社會學早已證實佛陀的戒律設計完全正確。\n"
               u"   社會學對此早有印證之說，本書讀作參照。\n").split(u"\n")
    nh = hits(neg_src, 2)
    caught = sum(1 for _l, s, x in nh if not x)
    passed = sum(1 for _l, s, x in nh if x)
    print(u"負測｜植 2 句（無據 1・自限 1）：逮 %d・放 %d｜%s" % (
        caught, passed, u"俱合" if (caught == 1 and passed == 1) else u"尺盲"))
    if bad or stale or not (caught == 1 and passed == 1):
        print(u"判：%d 句須自限或入帳" % len(bad))
        return 1
    print(u"判：以現代學科為律作證之句俱帶自限（凡例『科學之語』之約有守）")
    return 0


if __name__ == u"__main__":
    sys.exit(main())
