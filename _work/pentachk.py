# -*- coding: utf-8 -*-
"""第 27 尺：五部多棱鏡之引文核（pentachk）——每一部之言，須見於該部之語料；兩式之自稱，須對實收之帳。

管轄五目：
子・【五部多棱鏡…】塊中每句以部名起者（四分・五分・十誦・僧祇・根有・巴利），
    句內之『』引文（折標點後 ≥6 字）須見於該部語料；部名與引文不同句者不認。
丑・每塊須涉至少四部（不足者紅，非五部之鏡）。
寅・巴利之言以巴利語料之口徑量（尺之單位須與被量者同域）。
卯・凡例稱部之帳（第 126 輪立）：凡例條目（以「**（」起）之句中有兩種自限之稱，俱以兩式
    （鏡像＋多棱鏡）實收之部為帳。①稱他部「未入正文」而其文實已引者紅（過稱）；
    ②稱「今唯某幾典」而有部實已引而不在其列者紅（不及）。兩軸合守，故一面入冊而凡例未改，
    與凡例改寬而正文未實，俱現形。（立尺之由：兩面既已入十誦・僧祇・根有・巴利，
    舊凡例「今唯《五分律》」「四部今止為校核之底，未入正文」遂成虛稱，而諸尺無一守之。）
辰・塊內「N部」「N典」之自稱不得超過該塊實收之部數（式樣名「五部多棱鏡」先剝，不計）。
口徑：『』為他部引文之形（「」仍屬《四分律》與鏡像之形，由 hlchk 與 wufenchk 管）；
      四分以 `_tk.VINAYA` 核，餘五部各以其語料模組核。變音符號與異體不折。
用法：python -X utf8 _work/pentachk.py [-v] [--negtest] [--book PATH]（後二者供負測，不寫檔）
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
if u"--book" in ARGS:
    BOOK = ARGS[ARGS.index(u"--book") + 1]
L = io.open(BOOK, encoding="utf-8", newline=u"").read().split(u"\r\n")

MAP = {u"五分": wufen, u"十誦": shisong, u"僧祇": sengqi, u"根有": genyou, u"巴利": pali}
OTHERS = (u"五分", u"十誦", u"僧祇", u"根有", u"巴利")
NAMES = u"四分|五分|十誦|僧祇|根有|巴利"
HEAD = re.compile(u"^(?:" + NAMES + u")")   # 句首部名即可，不強求冒號（「僧祇不以問答起…」亦一句之始）
S = u"零一二三四五六七八九"


def cn2int(s):
    s = s.strip()
    if s.isdigit():
        return int(s)
    tot, cur = 0, 0
    for ch in s:
        if ch == u"百":
            tot += (cur or 1) * 100
            cur = 0
        elif ch == u"十":
            tot += (cur or 1) * 10
            cur = 0
        elif ch in S:
            cur = S.index(ch)
    return tot + cur


def has(canon, q):
    if canon == u"四分":
        return _tk.norm(q) in _tk.VINAYA
    return MAP[canon].has(q)


def grab(mark):
    out, cur = [], None
    for i, l in enumerate(L):
        if l.startswith(u"> **" + mark):
            cur = [i + 1, []]
            out.append(cur)
        elif cur is not None and not l.startswith(u">"):
            cur = None
        if cur is not None and l.startswith(u">"):
            cur[1].append(l)
    return out


blocks = grab(u"【五部多棱鏡")
mirrors = grab(u"【化地部鏡像")

n_q = n_bad = 0
bad = []
dist = {}
QUOTED = set()          # 兩式實引之他部（卯・辰共帳）
for ln, lines in blocks:
    txt = u"".join(lines)
    if NEGTEST:
        txt += u"。根有：『此形絕不應有』。"
    seen = set()
    for sent in re.split(u"。", txt):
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
            elif canon in OTHERS:
                QUOTED.add(canon)
    dist[len(seen)] = dist.get(len(seen), 0) + 1
    if len(seen) < 4:
        n_bad += 1
        bad.append((ln, u"部數不足", u"僅 %d 部（宜 ≥4）" % len(seen)))
    bare = re.sub(u"五部多棱鏡|化地部鏡像", u"", txt)
    for mm in re.finditer(u"([一二三四五六七八九十]+)[部典]", bare):
        if cn2int(mm.group(1)) > len(seen):
            n_bad += 1
            bad.append((ln, u"部數自稱", u"稱「%s」而實收 %d 部" % (mm.group(0), len(seen))))
for ln, lines in mirrors:
    for q in re.findall(u"「([^」]+)」", u"".join(lines)):
        if len(wufen.norm(q)) >= 10 and wufen.has(q):
            QUOTED.add(u"五分")
            break

print(u"子・丑・寅・辰｜多棱鏡 %d 塊・引文 %d 段入閘（病 %d）｜部數分布 %s" % (
    len(blocks), n_q, n_bad, u"／".join(u"%d部×%d" % (k, dist[k]) for k in sorted(dist))))


# ── 卯・凡例稱部之帳（函式化：負測得真投假帳）────────────────────
def mao(lines, quoted):
    n_in, out = 0, []
    for i, l in enumerate(lines):
        if not l.startswith(u"**（"):
            continue
        for sent in re.split(u"[。；]", l):
            if u"未入正文" in sent:
                n_in += 1
                named = {x for x in OTHERS if x in sent}
                gap = sorted((named or set(OTHERS)) & quoted)
                if gap:
                    out.append((i + 1, u"%s｜自稱未入正文，實已引：%s" % (
                        sent[:26], u"、".join(gap))))
            elif u"今唯" in sent:
                n_in += 1
                named = {x for x in OTHERS if x in sent}
                gap = sorted(quoted - named)
                if gap:
                    out.append((i + 1, u"%s｜自稱今唯，實已引：%s" % (
                        sent[:26], u"、".join(gap))))
    return n_in, out


m_in, mbad = mao(L, QUOTED)
n_bad += len(mbad)
print(u"卯 凡例稱部：%d 條宣稱區・自限之稱（未入正文／今唯）%d 句入閘（虛稱 %d）｜兩式實引他部：%s" % (
    len([x for x in L if x.startswith(u"**（")]), m_in, len(mbad),
    u"、".join(x for x in OTHERS if x in QUOTED) or u"無"))

if VERBOSE:
    for ln, a, b in bad:
        print(u"    × L%d｜%s｜%s" % (ln, a, b))
    for ln, w in mbad:
        print(u"    × L%d｜卯｜%s" % (ln, w))
if NEGTEST:
    caught = any(x[1] == u"根有" for x in bad)
    fake = QUOTED | {u"十誦"}
    n2, out2 = mao([u"**（校核之底假帳）《十誦律》今止為校核之底，未入正文。"], fake)
    n3, out3 = mao([u"**（部派對照假帳）凡引他部律典（今唯《五分律》）者，另立一欄。"], fake)
    print(u"負測・引文｜植『此形絕不應有』於根有句：逮 %s（宜逮）" % (u"有" if caught else u"未逮"))
    print(u"負測・凡例過稱｜植『十誦未入正文』而帳中已引：逮 %s・入閘 %d（宜逮 1）" % (
        u"有" if out2 else u"未逮", n2))
    print(u"負測・凡例不及｜植『今唯五分』而帳中有巴利：逮 %s・入閘 %d（宜逮 1）" % (
        u"有" if out3 else u"未逮", n3))
    sys.exit(0 if (caught and out2 and out3 and n2 == 1 and n3 == 1) else 1)
print(u"判：多棱鏡引文俱有據、部數俱足、凡例稱部對實收之帳" if not n_bad
      else u"判：%d 事病（引文 %d・凡例 %d）" % (n_bad, len(bad), len(mbad)))
sys.exit(1 if n_bad else 0)
