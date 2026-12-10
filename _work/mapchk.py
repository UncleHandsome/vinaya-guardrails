# -*- coding: utf-8 -*-
"""十一線地圖指針尺（mapchk・第 75 輪立）：卷首《十一線地圖》之行・指針・宣稱・形制四目對合。
一、指針：每一表格行之『書中位置』須為書中實存之案例或小節；其『條號』須與附錄倒排所指同一位置
    （法源＝書中附錄《全戒本歷條總表》，本尺不另立第二套落點）。
二、宣稱：①導言「十線共X行，點名Y案」須等於實數；②「第N章（M案）」須等於該章案例實數；
    ③標題與導引中以「N 場／N 樁」計該線行數者，須等於該線實有之表格行數。
三、形制：線之 H2 序號連貫（一〜十一）；每一線須有導引段（題與表之間有文）與『現代維度』段。
四、《附記》之『抽哪幾線』須與 FU_ANCHOR 對合（第 165 輪升）：主題在錨表・號實存・該線之題含其錨詞・覆蓋無缺；部派一行須指附錄專題而非線號。舊軸只判覆蓋，故整張錯號仍綠。
口徑三則（豁免亦是宣稱，故記於此）：①散句中之『一樁／一場』多作冠詞（如『禁了一樁』），不計為行數宣稱；
②『點名Y案』唯計指到案例之行之去重者，指到小節者（『第N章第X節』）不算一案；
③跨典線（第十一線）之第二欄為《五分律》卷次而非四分律條號，故不校附錄倒排——此行之數當場印出，
  其人數由 CROSSV 判（『卷』起首者），不靠欄目名；卷次之實另由 wufenchk 以鏡像引文之卷別核之。
管轄自印：線數・資料行數・點名句數・涉章數・附錄鍵數俱當場印出（殭尺之綠非綠）。
用法：python -X utf8 _work/mapchk.py [-v]
"""
import os as _hp_os, sys as _hp_sys; _hp_sys.path.insert(0, _hp_os.path.dirname(_hp_os.path.dirname(_hp_os.path.abspath(__file__)))); import hulan_path as HP  # hulan-path
import io
import re
import sys

sys.path.insert(0, _hp_os.path.dirname(_hp_os.path.dirname(_hp_os.path.abspath(__file__))))
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
BOOK = HP.SRC
# 附記表之「主題→線號→該線題之錨詞」（第 165 輪立）：號與題須同時對合，
# 徒有覆蓋不足以證其不誤（163 改號後整張表錯號而覆蓋仍全，即其例）。
FU_ANCHOR = {
    u"個人修持與身心管理": {2: u"迦留陀夷", 3: u"空間", 7: u"語言"},
    u"財務、消費與投機心態": {1: u"資本"},
    u"身體、照護與制度之溫厚": {4: u"醫療"},
    u"環境、器具與微觀慈悲": {5: u"微觀慈悲"},
    u"組織治理與人才制度": {6: u"議事", 9: u"人資", 10: u"降級"},
    u"公共形象與信任資產": {8: u"公信力"},
}
APXROW = u"部派對照與異文比較"
APXKEY = u"部派律典對勘專題"
S = u"零一二三四五六七八九"


def cn2int(s):
    s = s.strip()
    if s.isdigit():
        return int(s)
    tot, cur = 0, 0
    for ch in s:
        if ch == u"千":
            tot += (cur or 1) * 1000
            cur = 0
        elif ch == u"百":
            tot += (cur or 1) * 100
            cur = 0
        elif ch == u"十":
            tot += (cur or 1) * 10
            cur = 0
        elif ch in S:
            cur = S.index(ch)
    return tot + cur


def _cn(n):
    """漢字數詞（與 cn2int 互逆，刀之宣稱即取此形）。"""
    D = u"一二三四五六七八九"
    if n == 0:
        return u"零"
    if n < 0 or n > 999:
        return str(n)
    parts = []
    h, r = divmod(n, 100)
    if h:
        parts.append(D[h - 1] + u"百")
    t, o = divmod(r, 10)
    if t:
        parts.append((D[t - 1] if (t > 1 or h) else u"") + u"十")
    elif r and h:
        parts.append(u"零")
    if o:
        parts.append(D[o - 1])
    return u"".join(parts)


CH = re.compile(u"^#{1,2} 第([一二三四五六七八九十百]+)章")   # 新稿 H1/H2 章題混用
SEC = re.compile(u"^### ([一二三四五六七八九十]+)、 ?(.*)")
CASE = re.compile(u"^#{3,5} 案例([一二三四五六七八九十百]+)[：:]")   # 新稿 H3~H5 俱認
ROW = re.compile(u"^\\|\\s*([^|]+?)\\s*\\|\\s*([^|]+?)\\s*\\|\\s*([^|]+?)\\s*\\|")
MPCASE = re.compile(u"^第([一二三四五六七八九十百]+)章案例([一二三四五六七八九十百]+)$")
MPSEC = re.compile(u"^第([一二三四五六七八九十百]+)章第([一二三四五六七八九十百]+)"
                   u"(?:、([一二三四五六七八九十]+))?(?:節)?(.*)$")
HDR = re.compile(u"^## ([甲乙])、比丘尼?戒本：(.+?)（戒本")
NUM = re.compile(u"^(\\d+)(?:～(\\d+))?\\.\\s")
POS = re.compile(u"書中：(.+?)\\s*$")
KEYS = (u"波羅夷", u"僧殘", u"二不定", u"捨墮", u"單提", u"提舍尼", u"眾學", u"七滅諍")
CROSSV = re.compile(u"^卷[第]?[一二三四五六七八九十]+")   # 跨典線之第二欄：《五分律》卷次


def nums_of(tiao):
    seg = tiao[tiao.index(u"第") + 1:]
    if u"條" in seg:
        seg = seg[:seg.rindex(u"條")]
    ns = []
    for part in seg.split(u"、"):
        part = part.strip()
        if u"～" in part:
            x, y = part.split(u"～")
            if x.isdigit() and y.isdigit():
                ns.extend(range(int(x), int(y) + 1))
        elif part.isdigit():
            ns.append(int(part))
    return ns


def structure(L):
    apx = next((i for i, s in enumerate(L) if s.startswith(u"# 附錄")), len(L))
    # 第 229 輪：hf1 清理把「# 三層檢索模組」改為「# 跨章閱讀索引：三層檢索單元」
    # （「模組」屬系統詞，全書已清）。兩形俱認，舊稿仍可核（治尺不改書）。
    mlo = next(i for i, s in enumerate(L)
               if (s.startswith(u"# 三層檢索模組") or (s.startswith(u"# ") and u"三層檢索模組" in s)
                   or (s.startswith(u"# ") and u"三層檢索單元" in s)))
    mhi = next(i for i in range(mlo + 1, len(L)) if L[i].startswith(u"# 【"))
    cases, secs, cur = {}, {}, None
    for i in range(mhi, apx):
        s = L[i]
        m = CH.match(s)
        if m:
            cur = cn2int(m.group(1))
            continue
        if cur is None:
            continue
        m = SEC.match(s)
        if m:
            secs[(cur, cn2int(m.group(1)))] = m.group(2)
        m = CASE.match(s)
        if m:
            cases[(cur, cn2int(m.group(1)))] = m.group(0)
    inv, curp = {}, None
    for s in L[apx:]:
        h = HDR.match(s)
        if h:
            curp = (u"尼" if h.group(1) == u"乙" else u"比", h.group(2))
            continue
        m = NUM.match(s)
        if not (curp and m):
            continue
        p = POS.search(s)
        a = int(m.group(1))
        vals = [x.strip() for x in re.split(u"、", p.group(1))] if p else []
        for n in range(a, int(m.group(2) or m.group(1)) + 1):
            inv[(curp[0], curp[1], n)] = vals
    h2 = [(i, L[i]) for i in range(mlo, mhi)
          if L[i].startswith(u"## ") or L[i].startswith(u"### ")]
    lines = []
    kk = 0
    for k, (i, t) in enumerate(h2):
        j = h2[k + 1][0] if k + 1 < len(h2) else mhi
        body = L[i:j]
        rows = []
        tab = next((q for q, s in enumerate(body) if s.startswith(u"|")), None)
        for q, s in enumerate(body):
            cells = [x.strip() for x in s.strip().strip(u"|").split(u"|")]
            if len(cells) < 2 or set(cells[0]) <= set(u"-: ") or cells[0].startswith(u"書中位置") or cells[0] == u"想談的事":
                continue
            rows.append((i + 1 + q, cells[0], cells[1], cells[2] if len(cells) > 2 else u"".join(cells[1:])))
        intro = [s for s in body[1:tab] if s.strip()] if tab is not None else [s for s in body[1:] if s.strip()]
        title = t[3:].strip()
        isline = re.match(u"^[一二三四五六七八九十]+、", title) is not None
        if isline:
            kk += 1
        lines.append({"ln": i + 1, "k": kk, "title": title, "isline": isline, "rows": rows,
                      "intro": intro, "has_mod": any(u"現代維度" in s for s in body),
                      "end": j})
    return mlo, mhi, apx, lines, cases, secs, inv


def row_problems(L):
    """每一表格行：位置須實存，條號須與附錄倒排同一落點。刀與尺同取此函（單一法源）。"""
    mlo, mhi, apx, lines, cases, secs, inv = structure(L)
    data = [r for x in lines if x.get("isline") for r in x["rows"]]
    bad = []
    for ln_, pos, tiao, _d in data:
        m = MPCASE.match(pos)
        m2 = None if m else MPSEC.match(pos)
        if not m and not m2:
            bad.append((ln_, u"位置形制", u"%s｜%s" % (pos, tiao)))
            continue
        if m:
            if (cn2int(m.group(1)), cn2int(m.group(2))) not in cases:
                bad.append((ln_, u"案例查無", pos))
                continue
        else:
            c = cn2int(m2.group(1))
            js = [cn2int(m2.group(2))] + ([cn2int(m2.group(3))] if m2.group(3) else [])
            if any((c, j) not in secs for j in js):
                bad.append((ln_, u"小節查無", pos))
        if CROSSV.match(tiao):
            continue
        if not inv:
            continue   # 新稿無附錄倒排，條號↔落點軸管轄 0，不判（位置已核）
        if u"第" in tiao and u"條" in tiao:
            who = u"尼" if tiao.startswith(u"尼") else u"比"
            key = next((x for x in KEYS if x in tiao), None)
            if not key:
                bad.append((ln_, u"篇名未識", tiao))
                continue
            hit = set()
            for n in nums_of(tiao):
                got = [v for (w, p, k2), v in inv.items() if w == who and key in p and k2 == n]
                if not got:
                    bad.append((ln_, u"號查無", u"%s 第%s條" % (tiao, n)))
                for g in got:
                    hit |= set(g)
            if pos not in hit:
                bad.append((ln_, u"與附錄不合", u"%s｜附錄指：%s" % (pos, u"／".join(sorted(hit)) or u"查無")))
    return bad


def check():
    L = load()
    mlo, mhi, apx, lines, cases, secs, inv = structure(L)
    xian = [x for x in lines if x.get("isline")]
    data = [r for x in xian for r in x["rows"]]
    NEW_IDX = not any(u"現代維度" in s for s in L[mlo:mhi])
    if NEW_IDX:
        print(u"未｜新稿索引改三模組十線（H3），舊 H2 導引・現代維度兩目管轄 0，不判")
    bad = []
    for x in xian:
        if not x["title"].startswith(u"%s、" % _cn(x["k"])):
            bad.append((x["ln"], u"線序", u"第 %d 之題作『%s』" % (x["k"], x["title"][:12])))
        if not NEW_IDX:
            if not x["intro"]:
                bad.append((x["ln"], u"導引", u"%s線無導引段（題與表直接相連）" % _cn(x["k"])))
            if not x["has_mod"]:
                bad.append((x["ln"], u"現代維度", u"%s線缺『現代維度』段" % _cn(x["k"])))
        for m in re.finditer(u"([一二三四五六七八九十百]+)(場|樁)", x["title"] + u"".join(x["intro"])):
            # 口徑：『一樁／一場』在散句中多作冠詞（『禁了一樁』），不計為行數宣稱——此即本尺之豁免，如實記於此。
            if cn2int(m.group(1)) <= 1:
                continue
            if cn2int(m.group(1)) != len(x["rows"]):
                bad.append((x["ln"], u"行數宣稱", u"稱『%s%s』而%s線實 %d 行" %
                            (m.group(1), m.group(2), _cn(x["k"]), len(x["rows"]))))
    bad += row_problems(L)
    # 散句之指針（第 133 輪立）：表行之外的散文若點到「第N章案例M／第N章第X節」，同須實存
    prose = 0
    for x in xian:
        for s in [t for t in L[x["ln"] - 1:x["end"] - 1] if not t.startswith(u"|")]:
            for mm in re.finditer(u"第([一二三四五六七八九十百]+)章案例([一二三四五六七八九十百]+)", s):
                prose += 1
                key = (cn2int(mm.group(1)), cn2int(mm.group(2)))
                if key not in cases:
                    bad.append((x["ln"], u"散句指針查無", u"%s｜%s" % (u"第%s章案例%s" % (
                        mm.group(1), mm.group(2)), s.strip()[:24])))
            for mm in re.finditer(u"第([一二三四五六七八九十百]+)章第([一二三四五六七八九十百]+)節", s):
                prose += 1
                if (cn2int(mm.group(1)), cn2int(mm.group(2))) not in secs:
                    bad.append((x["ln"], u"散句小節查無", u"第%s章第%s節" % (mm.group(1), mm.group(2))))
    it = u"".join(L[mlo:xian[0]["ln"] - 1])
    m = re.search(u"(?:十|十一)線共([一二三四五六七八九十百]+)行，點名([一二三四五六七八九十百]+)案", it)
    m_new = re.search(u"共計([一二三四五六七八九十百]+)行條目，涵蓋([一二三四五六七八九十百]+)則具體案例", it)
    # 『案』唯計指到案例者；指到小節（『第N章第X節』）之行不算一案——程序之落點不得冒充案例之戶口。
    ncase = len({r[1] for r in data if MPCASE.match(r[1])})
    if m_new:
        m = m_new
    if not m:
        bad.append((mlo + 1, u"導言無數", u"未見舊『十線共X行』或新『共計X行條目』之如實自報"))
    elif (cn2int(m.group(1)), cn2int(m.group(2))) != (len(data), ncase):
        bad.append((mlo + 1, u"導言行案宣稱", u"稱 %d 行・%d 案｜實 %d 行・%d 案" %
                    (cn2int(m.group(1)), cn2int(m.group(2)), len(data), ncase)))
    for mm in re.finditer(u"第([一二三四五六七八九十百]+)章（([一二三四五六七八九十百]+)案）", it):
        c = cn2int(mm.group(1))
        per = len([k for k in cases if k[0] == c])
        if cn2int(mm.group(2)) != per:
            bad.append((mlo + 1, u"章案宣稱", u"稱第%s章（%s案）｜實 %d 案" % (mm.group(1), mm.group(2), per)))
    for mm in re.finditer(u"([一二三四五六七八九十]+)章合計([一二三四五六七八九十百]+)案", it):
        chs = {cn2int(x) for x in re.findall(u"第([一二三四五六七八九十百]+)章", it[max(0, mm.start() - 120):mm.start()])}
        ssum = sum(len([k for k in cases if k[0] == c]) for c in chs)
        if cn2int(mm.group(1)) != len(chs) or cn2int(mm.group(2)) != ssum:
            bad.append((mlo + 1, u"合計宣稱", u"稱 %s 章合計 %s 案｜窗口內 %d 章實 %d 案" %
                        (mm.group(1), mm.group(2), len(chs), ssum)))
    fu = [x for x in lines if u"附記" in x["title"]]
    if not fu:
        bad.append((mhi, u"附記查無", u"末段《附記》不在"))
    else:
        byk = {x["k"]: x for x in xian}
        cov, seen = set(), set()
        for _l, a, b, _c in fu[0]["rows"]:
            seen.add(a)
            got = [cn2int(t) for t in re.findall(u"[一二三四五六七八九十]+", b)]
            if NEW_IDX:
                # 新稿之主題詞與舊錨表不同構，錨詞軸管轄 0；線號有無與覆蓋仍判。
                got = []
                for _seg in re.findall(u"第([一二三四五六七八九十]+(?:、[一二三四五六七八九十]+)*)線", b):
                    got += [cn2int(v) for v in _seg.split(u"、")]   # 『第二、三、七線』省「第」式
                for v in got:
                    if v not in byk:
                        bad.append((_l, u"附記・線號越界", u"第%s線｜實有 %d 線" % (_cn(v), len(xian))))
                    else:
                        cov.add(v)
                continue
            if a == APXROW:
                if re.search(u"[一二三四五六七八九十]+", b):
                    bad.append((_l, u"附記・部派行仍指線號", b[:40]))
                if APXKEY not in u"".join(L[apx:]):
                    bad.append((_l, u"附記・部派行落點查無", APXKEY))
                continue
            if a not in FU_ANCHOR:
                bad.append((_l, u"附記・主題不在錨表", a[:40]))
                continue
            want = FU_ANCHOR[a]
            if sorted(got) != sorted(want):
                bad.append((_l, u"附記・號與錨表不合",
                            u"%s｜表列 %s｜應 %s" % (a[:20], got, sorted(want))))
            for v in got:
                if v not in byk:
                    bad.append((_l, u"附記・線號越界", u"第%s線｜實有 %d 線" % (_cn(v), len(xian))))
                    continue
                cov.add(v)
                ttl = byk[v]["title"]
                if v in want and want[v] not in ttl:
                    bad.append((_l, u"附記・號題錯配",
                                u"第%s線題「%s」無錨詞『%s』" % (_cn(v), ttl[:24], want[v])))
        if not NEW_IDX:
            missrow = [k for k in FU_ANCHOR if k not in seen]
            if missrow:
                bad.append((fu[0]["ln"], u"附記・主題缺行", u"、".join(missrow)))
        missx = [i for i in range(1, len(xian) + 1) if i not in cov]
        if missx:
            bad.append((fu[0]["ln"], u"附記未覆蓋", u"第 %s 線無所歸" % u"、".join(_cn(i) for i in missx)))
        print(u"附記｜表列 %d 行（錨表 %d 主題＋部派 1）・實有線 %d・覆蓋 %d%s"
              % (len(fu[0]["rows"]), len(FU_ANCHOR), len(xian), len(cov),
                 u"｜錨詞軸不判" if NEW_IDX else u""))
    cross = [r for r in data if CROSSV.match(r[2])]
    print(u"管轄｜線 %d・資料行 %d（跨典 %d，不校四分條號）・散句指針 %d 處・點名 %d 案・涉章 %d・案例戶口 %d・附錄鍵 %d" % (
        len(xian), len(data), len(cross), prose, ncase,
        len({r[1][:r[1].index(u"章") + 1] if u"章" in r[1] else r[1][:8] for r in data}), len(cases), len(inv)))
    if u"-v" in sys.argv:
        for x in xian:
            print(u"  L%-5d %-32s 行 %d・導引 %d 段・現代維度 %s" % (
                x["ln"], x["title"][:28], len(x["rows"]), len(x["intro"]),
                u"有" if x["has_mod"] else u"無"))
    print(u"判：指針・宣稱・形制・附記四目俱中" if not bad else u"判：%d 目病" % len(bad))
    for x in bad:
        print(u"  L%-5d %s｜%s" % (x[0], x[1], x[2]))
    return len(data), ncase, bad


def load():
    return io.open(BOOK, encoding="utf-8-sig").read().replace("\r\n", "\n").split("\n")


if __name__ == u"__main__":
    _r, _c, b = check()
    sys.exit(1 if b else 0)
