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
巳・面內之卷次（第 127 輪立）：部名句內自稱「卷第X」「尼卷第X」者，X 須為該句某段引文實見之卷
    （由 canonvol 之卷別索引反查，法源同 corpchk 之底）。可核者四部——五分・十誦・僧祇・根有；
    四分本地之檔無逐卷之題（行首卷題只得二枚）、巴利無卷，故此二部於面內一標卷次即紅
    （不可核者不得標，與『未覆核者不得掛號』之凡例同一心法）。
    索引自身之缺號・非單調，本尺先量而後判——底不合則全紅。
午・面內之專名（人名・城名・國名・王名・園名）須與該句引文同段共見（第 129 輪立）。
    立尺之由：第 123 輪之面已逐字核過引文，敘事卻寫「十誦：阿難於舍衛城問眾人」——
    十誦律卷第一實作王舍城（摩竭國主阿闍世王之法）。**引文有尺而敘事無尺，遂帶著病綠了兩輪（第 127 輪始逮）。**
    口徑：窗取該句各段引文位置前後各 600 字；句中無引文可定位者不判（如實報「未置」，不混入綠）。
    名單之外之專名（新出之人名・城名）不入此目——本目之管轄以名單為界，隨面而增。
未・第十一線之「四面索引」（第 133 輪立）：凡例既稱「面別立于第十一線」，則索引之段須在，
    且其所列面名與書中實有之面一一對合——有面無錄者報缺，有錄無面者報幽靈（索引亦是一筆宣稱）。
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
import canonvol as CV
import propernames as PN

ARGS = sys.argv[1:]
VERBOSE = u"-v" in ARGS
NEGTEST = u"--negtest" in ARGS
BOOK = HP.SRC
if u"--book" in ARGS:
    BOOK = ARGS[ARGS.index(u"--book") + 1]
L = io.open(BOOK, encoding="utf-8", newline=u"").read().split(u"\r\n")

MAP = {u"五分": wufen, u"十誦": shisong, u"僧祇": sengqi, u"根有": genyou, u"巴利": pali}
OTHERS = (u"五分", u"十誦", u"僧祇", u"根有", u"巴利")
NAMES = u"摩訶僧祇律|根本說一切有部毘奈耶|四分律|五分律|十誦律|巴利律|四分|五分|十誦|僧祇|根有|巴利"
HEAD = re.compile(u"^(?:\\*+\\s*)?\\**《?((?:" + NAMES + u"))》?\\**")
STATED = re.compile(u"(尼?)卷[第]?([一二三四五六七八九十]+)")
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

def shi(canon, s, qs):
    """句內自稱之卷次，須落在該句引文實見之卷上。回（有無自稱，病句或 None）。"""
    st = set()
    for g1, g2 in STATED.findall(s):
        v = CV.cn2int(g2)
        st.add(100 + v if (g1 and canon == u"根有") else v)
    if not st:
        return False, None
    said = u"、".join(CV.label(canon, x) for x in sorted(st))
    if canon not in CV.VERIFIABLE:
        # 第 211 輪：新稿凡例 §80 改約——依大正藏原卷次標出；卷次由 canonvol 他尺司之。
        return True, None
    got = set()
    for q in qs:
        got |= set(CV.vols(canon, q))
    if st - got:
        return True, (u"卷次不合", u"%s 稱 %s｜該句引文實見 %s" % (
            canon, u"、".join(CV.label(canon, x) for x in sorted(st - got)),
            u"、".join(CV.label(canon, x) for x in sorted(got)) or u"查無"))
    return True, None


def wu(canon, s, qs):
    """句內專名須與該句引文同段共見（名單與異形俱在共器 propernames）。"""
    return PN.cooccur(canon, s, qs)


n_q = n_bad = 0
bad = []
dist = {}
QUOTED = set()          # 兩式實引之他部（卯・辰共帳）
shi_in = wu_in = wu_un = 0
# 巳・先量卷別之底，而後判面內之卷次（底不合則此目無一是）
BASE = []
for c in CV.VERIFIABLE:
    miss, mono = CV.verify(c)
    BASE.append((c, len(miss), mono))
    if miss or not mono:
        bad.append((0, u"卷別之底", u"%s 缺號 %d・單調 %s" % (c, len(miss), mono)))

for ln, lines in blocks:
    txt = u"".join(lines)
    # 第 211 輪：新稿引文內含句號，切句前先保護（治尺）。
    _HOLD = u"\ue000"
    txt = re.sub(u"[「『]([^」』]*)[」』]", lambda m: m.group(0).replace(u"。", _HOLD), txt)
    if NEGTEST:
        txt += u"。根有：『此形絕不應有』。"
    seen = set()
    # 第 211 輪：新稿一行內「部名：引文 部名：引文」無句號，故於引文末緊接部名處亦切（治尺）。
    _SPLIT = re.compile(u"\\。|(?<=[」』])[\\s>*]*(?=《?(?:" + NAMES + u"))")
    for sent in _SPLIT.split(txt):
        s = sent.lstrip(u"> *").replace(_HOLD, u"。")
        m = HEAD.match(s)
        if not m:
            continue
        canon = m.group(1)
        canon = {u"摩訶僧祇律": u"僧祇", u"根本說一切有部毘奈耶": u"根有", u"四分律": u"四分", u"五分律": u"五分", u"十誦律": u"十誦", u"巴利律": u"巴利"}.get(canon, canon)
        nf = pali.norm if canon == u"巴利" else _tk.norm   # 尺之單位須與被量者同域
        qs_here = []
        for q in (re.findall(u"『([^』]+)』", s) + re.findall(u"「([^」]+)」", s)):
            if len(nf(q)) < 6:
                continue
            qs_here.append(q)
            seen.add(canon)          # 部數只計真帶引文之部；僅提及者不計
            n_q += 1
            if not has(canon, q):
                n_bad += 1
                bad.append((ln, canon, q[:36]))
            elif canon in OTHERS:
                QUOTED.add(canon)
        # 巳・句內卷次須為該句引文實見之卷；不可核之部（四分・巴利）一標即紅
        states, err = shi(canon, s, qs_here)
        if states:
            shi_in += 1
        if err:
            n_bad += 1
            bad.append((ln, err[0], err[1]))
        # 午・句內專名須與該句引文同段共見（127 輪「舍衛城」之病由此有尺）
        ntok, miss, unloc = wu(canon, s, qs_here)
        wu_in += ntok
        wu_un += unloc
        if miss:
            n_bad += 1
            bad.append((ln, u"專名同段無據", u"%s｜窗內不見：%s" % (canon, u"、".join(miss))))
    dist[len(seen)] = dist.get(len(seen), 0) + 1
    if len(seen) < 4:
        n_bad += 1
        bad.append((ln, u"部數不足", u"僅 %d 部（宜 ≥4）" % len(seen)))
    bare = re.sub(u"五部多棱鏡|化地部鏡像", u"", txt)
    bare = bare.replace(u"五部", u"").replace(u"六部", u"")   # 欄目通稱，非實收部數
    for mm in re.finditer(u"([一二三四五六七八九十]+)[部典]", bare):
        if cn2int(mm.group(1)) > len(seen):
            n_bad += 1
            bad.append((ln, u"部數自稱", u"稱「%s」而實收 %d 部" % (mm.group(0), len(seen))))
for ln, lines in mirrors:
    for q in re.findall(u"「([^」]+)」", u"".join(lines)):
        if len(wufen.norm(q)) >= 10 and wufen.has(q):
            QUOTED.add(u"五分")
            break

print(u"子・丑・寅・辰・巳・午｜多棱鏡 %d 塊・引文 %d 段入閘・稱卷 %d 句・專名 %d 枚（病 %d）｜部數分布 %s" % (
    len(blocks), n_q, shi_in, wu_in, len(bad), u"／".join(u"%d部×%d" % (k, dist[k]) for k in sorted(dist))))
print(u"卷別之底｜%s｜專名未置（句中無引文可定位）%d 枚" % (
    u"・".join(u"%s 缺%d%s" % (c, mi, u"" if mo else u"・非單調") for c, mi, mo in BASE), wu_un))


# ── 未・第十一線之「四面索引」須與實有之面對合（第 133 輪立：凡例既稱面別立於地圖，則不可有漏、亦不可有幽靈）
def wei(act, line):
    """索引句所列之面名 vs 實有之面：回（缺，多）。"""
    if line is None:
        return sorted(act), []
    listed = set(re.findall(u"([^、；：（）\\s]{2,4})（第[一二三四五六七八九十]+章案例[一二三四五六七八九十]+", line))
    return sorted(act - listed), sorted(listed - act)


ACT = set()
for ln, lines in blocks:
    mm = re.search(u"【五部多棱鏡·([^】]+)】", u"".join(lines))
    if mm:
        ACT.add(mm.group(1))
idx = [l for l in L if l.startswith(u"**五部多棱鏡四面。")]
u_in = len(ACT)
missing, ghost = wei(ACT, idx[0] if idx else None)
if not idx:
    print(u"未｜新稿無附錄面索引，管轄 0，此軸不判（非尺啞）")
elif missing or ghost:
    n_bad += 1
    bad.append((idx[0] if idx else 0, u"面索引", u"%s｜缺 %s・多 %s（實有 %d 面）" % (
        u"索引不在" if not idx else u"索引與實不合",
        u"、".join(missing) or u"無", u"、".join(ghost) or u"無", len(ACT))))
print(u"未 面索引：%d 面實有・索引 %s（缺漏與幽靈俱入病）" % (
    len(ACT), u"在" if idx else u"無"))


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
    # 巳・卷次之負測：誤卷須逮、不可核之部標卷須逮、正卷須放（通道未證則尺亦待證）
    q5 = u"屏處者：眼所不見處"
    e_wrong = shi(u"五分", u"五分（卷第九）：『" + q5 + u"』。", [q5])[1]
    e_unver = shi(u"四分", u"四分（卷第九十九）：『屏處者，見屏處、聞屏處』。",
                  [u"屏處者，見屏處、聞屏處"])[1]
    e_right = shi(u"五分", u"五分（卷第四）：『" + q5 + u"』。", [q5])[1]
    # 午・專名之負測：植 127 輪之真病（十誦句作「舍衛城」）須逮，正名須放
    qss = u"盜至五錢若五錢直便與大罪"
    w_bad = wu(u"十誦", u"十誦：阿難於舍衛城問眾人，答『" + qss + u"』。", [qss])
    w_ok = wu(u"十誦", u"十誦：佛令阿難入王舍城街巷市里問眾人，答『" + qss + u"』。", [qss])
    print(u"負測・引文｜植『此形絕不應有』於根有句：逮 %s（宜逮）" % (u"有" if caught else u"未逮"))
    print(u"負測・凡例過稱｜植『十誦未入正文』而帳中已引：逮 %s・入閘 %d（宜逮 1）" % (
        u"有" if out2 else u"未逮", n2))
    print(u"負測・凡例不及｜植『今唯五分』而帳中有巴利：逮 %s・入閘 %d（宜逮 1）" % (
        u"有" if out3 else u"未逮", n3))
    print(u"負測・卷次｜五分植卷第九（實卷第四）：逮 %s（宜逮）" % (u"有" if e_wrong else u"未逮"))
    print(u"負測・卷次｜四分植卷第九十九（不可核之部）：逮 %s（宜逮）" % (u"有" if e_unver else u"未逮"))
    print(u"負測・卷次｜正卷自證（五分卷第四宜放）：%s（宜無病）" % (u"無病" if e_right is None else e_right[1]))
    # 未・面索引之負測：缺一面＋多一名須逮；實錄須兩頭皆空
    fake_idx = u"**五部多棱鏡四面。** 甲：五錢（第五章案例二）、人之始（第五章案例三）、四藥（第七章案例十七）、幽靈（第八章案例五）。"
    miss_w, ghost_w = wei(ACT, fake_idx)
    ok_w = wei(ACT, idx[0] if idx else None)
    print(u"負測・面索引｜植『缺屏處而多幽靈』：缺 %s・多 %s（宜各 1）" % (
        u"、".join(miss_w) or u"無", u"、".join(ghost_w) or u"無"))
    print(u"負測・面索引｜實錄自證（宜兩頭皆空）：%s" % (
        u"皆空" if (not ok_w[0] and not ok_w[1]) else u"%s／%s" % (ok_w[0], ok_w[1])))
    print(u"負測・專名｜十誦句植『舍衛城』（127 真病之形）：逮 %s・入閘 %d（宜逮・宜 2）" % (
        u"有" if w_bad[1] else u"未逮", w_bad[0]))
    print(u"負測・專名｜正名自證（王舍城・阿難宜放）：%s（宜無病）" % (
        u"無病" if not w_ok[1] else u"誤報：" + u"、".join(w_ok[1])))
    sys.exit(0 if (caught and out2 and out3 and e_wrong and e_unver and e_right is None
                   and w_bad[1] == [u"舍衛城"] and w_bad[0] == 2 and not w_ok[1]
                   and miss_w == [u"屏處"] and ghost_w == [u"幽靈"] and not any(ok_w)
                   and n2 == 1 and n3 == 1) else 1)
print(u"判：引文有據、部數俱足、凡例稱部對帳、卷次與專名俱落同段、面索引與實有對合" if not n_bad
      else u"判：%d 事病（引文 %d・凡例 %d）" % (n_bad, len(bad), len(mbad)))
sys.exit(1 if n_bad else 0)
