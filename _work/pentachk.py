# -*- coding: utf-8 -*-
"""第 27 尺：五部多棱鏡之引文核（pentachk）——每一部之言，須見於該部之語料。

管轄：【五部多棱鏡…】塊。塊中每句以部名起者（四分・五分・十誦・僧祇・根有・巴利），
      句內之『』引文（折標點後 ≥6 字）須見於該部語料；部名與引文不同句者不認。
判：①每一引文須有據；否則紅並點名部名與引文。②每塊須涉至少四部（不足者紅，非五部之鏡）。
口徑：『』為他部引文之形（「」仍屬《四分律》與鏡像之形，由 hlchk 與 wufenchk 管）；
      四分以 `_tk.VINAYA` 核，餘五部各以其語料模組核。變音符號與異體不折。
用法：python -X utf8 _work/pentachk.py [-v] [--negtest]
"""
import io
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, "_work"))
import hulan_path as HP
import _tk, wufen, shisong, sengqi, genyou, pali

ARGS = sys.argv[1:]
VERBOSE = u"-v" in ARGS
NEGTEST = u"--negtest" in ARGS
BOOK = HP.SRC
L = io.open(BOOK, encoding="utf-8", newline=u"").read().split(u"\r\n")

MAP = {u"五分": wufen, u"十誦": shisong, u"僧祇": sengqi, u"根有": genyou, u"巴利": pali}
NAMES = u"四分|五分|十誦|僧祇|根有|巴利"
HEAD = re.compile(u"^(?:" + NAMES + u")")   # 句首部名即可，不強求冒號（「僧祇不以問答起…」亦是一句之始）


def has(canon, q):
    if canon == u"四分":
        return _tk.norm(q) in _tk.VINAYA
    return MAP[canon].has(q)


blocks, cur = [], None
for i, l in enumerate(L):
    if l.startswith(u"> **【五部多棱鏡"):
        cur = [i + 1, []]
        blocks.append(cur)
    elif cur is not None and not l.startswith(u">"):
        cur = None
    if cur is not None and l.startswith(u">"):
        cur[1].append(l)

n_q = n_bad = 0
bad = []
dist = {}
for ln, lines in blocks:
    txt = u"".join(lines)
    if NEGTEST:
        txt += u"根有：『此形絕不應有』。"
    seen = set()
    for sent in re.split(u"[。]", txt):
        s = sent.lstrip(u"> *")
        m = HEAD.match(s)
        if not m:
            continue
        canon = m.group(0)
        nf = pali.norm if canon == u"巴利" else _tk.norm   # 尺之單位須與被量者同域
        for q in re.findall(u"『([^』]+)』", s):
            if len(nf(q)) < 6:
                continue
            seen.add(canon)          # 部數只計真帶引文之部；僅提及者不計
            n_q += 1
            if not has(canon, q):
                n_bad += 1
                bad.append((ln, canon, q[:36]))
    dist[len(seen)] = dist.get(len(seen), 0) + 1
    if len(seen) < 4:
        n_bad += 1
        bad.append((ln, u"部數", u"僅 %d 部（宜 ≥4）" % len(seen)))

print(u"管轄｜多棱鏡 %d 塊・引文 %d 段入閘（無據或部數不足 %d）｜部數分布 %s" % (
    len(blocks), n_q, n_bad, u"／".join(u"%d部×%d" % (k, dist[k]) for k in sorted(dist))))
if VERBOSE:
    for ln, canon, q in bad:
        print(u"    × L%d｜%s｜%s" % (ln, canon, q))
if NEGTEST:
    caught = any(x[1] == u"根有" for x in bad)
    print(u"負測｜植「此形絕不應有」於根有句，逮 %s（宜逮）" % (u"有" if caught else u"未逮"))
    sys.exit(0 if caught else 1)
print(u"判：多棱鏡引文俱有據、部數俱足" if not bad else u"判：%d 事病" % len(bad))
sys.exit(1 if bad else 0)
