# -*- coding: utf-8 -*-
"""162・指針 sweep：以**改前之快照**（_r162_mp.json）改全書「第N章案例M」。

教：r157_map.plan() 讀活書，重組後再取即得新→新之映射（本輪初犯，133 處俱錯，已還原重跑）。
歧義鍵（拆案之舊號）以同句所舉之條號判歸；無條號可判者列出候裁，不臆改。
"""
import io
import json
import os
import re
import sys
import hashlib

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, u"_work"))
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
import hulan_path as HP  # noqa: E402
import r157_map as M  # noqa: E402

CR = chr(13) + chr(10)
SNAP = json.load(io.open(os.path.join(ROOT, u"_work", u"_r162_mp.json"), encoding="utf-8"))
raw = io.open(HP.SRC, encoding="utf-8", newline=u"").read()
L = raw.split(CR)
PAT = re.compile(u"第([八九])章案例([一二三四五六七八九十]+)")
NUMS = re.compile(u"第(\\d{1,3})(?:[、～~](\\d{1,3}))*條")
GO = u"--go" in sys.argv[1:]

n = [0]
amb = []


def nums_in(line):
    out = []
    for m in re.finditer(u"第([0-9、～~]+)條", line):
        for piece in re.split(u"[、]", m.group(1)):
            mm = re.split(u"[～~]", piece)
            if len(mm) == 2 and mm[0].isdigit() and mm[1].isdigit():
                out.extend(range(int(mm[0]), int(mm[1]) + 1))
            elif piece.isdigit():
                out.append(int(piece))
    return out


APX = next(i for i, l in enumerate(L) if l.startswith(u"# 附錄"))
for i, l in enumerate(L):
    if i >= APX:   #  附錄由產生器重生，其號在行首，不在此 sweep
        continue
    def sub(m):
        key = u"%s|%d" % (m.group(1), M.cn2int(m.group(2)))
        tg = SNAP.get(key)
        if not tg:
            return m.group(0)
        if len(tg) == 1:
            ch, new = tg[0][0], tg[0][1]
        else:
            ns = nums_in(l)
            pick = [t for t in tg if ns and set(ns) & set(t[2])]
            if len(pick) != 1:
                amb.append((i + 1, m.group(0), ns, [(t[0], t[1], t[2]) for t in tg]))
                return m.group(0)
            ch, new = pick[0][0], pick[0][1]
        n[0] += 1
        return u"第%s章案例%s" % (ch, M.int2cn(new))
    L[i] = PAT.sub(sub, l)

print(u"改指針 %d 處｜歧義未決 %d" % (n[0], len(amb)))
for x in amb:
    print(u"  L%-5d %s｜句內條號 %s｜候選 %s" % x)

txt = CR.join(L)
for a, b, w in [(u"一百二十七則案例", u"一百二十九則案例", 2),
                (u"第九章（十三案）", u"第九章（十五案）", 1),
                (u"四章合計六十九案", u"四章合計七十一案", 1)]:
    c = txt.count(a)
    print(u"  %s：%d（宜 %d）" % (a, c, w))
    assert c == w, (a, c)
    txt = txt.replace(a, b)
assert txt.count(chr(13)) == len(L) - 1 == txt.count(chr(10))
assert not amb, u"歧義須先決"
if not GO:
    print(u"（乾跑・未寫檔）")
    sys.exit(0)
BK = HP.bakpath(u"r162e")
io.open(BK, "wb").write(raw.encode("utf-8"))
io.open(HP.SRC, "wb").write(txt.encode("utf-8"))
assert io.open(HP.SRC, encoding="utf-8", newline=u"").read() == txt
print(u"【入冊】%d 行・%d B・sha %s" % (len(L), len(txt.encode("utf-8")),
                                       hashlib.sha256(txt.encode("utf-8")).hexdigest()[:12]))
