# -*- coding: utf-8 -*-
"""附錄稽核：只量**成文之書**（不複用生成器之記憶），證『每一條都有戶口』。
   一、篇之有無與歷號：兩部戒本之十五篇俱在，篇下歷號 1..N 不缺不重
      （N 以此尺自持之戒本數為準——比 4·13·2·30·90·4·100·7＝250，
        尼 8·17·30·178·8·100·7＝348；第 166 輪補尼三篇，兩部合 598）；
   二、每行須有「｜書中：」欄，其值非『－』者須指向書中實存之『第N章案例M』；
   三、篇題自報之「戒本 N 條／律文別宣 M 條」須與實數相符（自報不虛）。
用法：python -X utf8 _work/apxchk.py
四、防『換版而未重算』之漂移（第卅五輪之實害而生）：書中附錄須與產生器所出之草稿逐字同，
   且凡例須含產生器現算之通數句——否則即如本尺第一版之盲：md 是舊的，書卻報為已修。
"""
import os as _hp_os, sys as _hp_sys; _hp_sys.path.insert(0, _hp_os.path.dirname(_hp_os.path.dirname(_hp_os.path.abspath(__file__)))); import hulan_path as HP  # hulan-path
import io
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import _tk
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
BOOK = HP.SRC
U = u"零一二三四五六七八九"

HEAD = re.compile(u"^## (\\S+?)：(\\S+?)（戒本 (\\d+) 條(?:，律文別宣 (\\d+) 條)?[^）]*）")
ROW = re.compile(u"^(\\d+)(?:～(\\d+))?\\. .*｜書中：(\\S.*)$")
CASE = re.compile(u"^#### 案例([一二三四五六七八九十]+)")
SECT = re.compile(u"^### ([一二三四五六七八九十]+)、")
CHAP = re.compile(u"^# 第(\\S+?)章")
NIR = {u"波羅夷": 8, u"僧殘": 17, u"捨墮": 30, u"單提": 178, u"提舍尼": 8,
       u"學法": 100, u"滅諍": 7}   # 第 166 輪：尼三篇補入附錄，體例與甲部齊
BHR = {u"波羅夷": 4, u"僧殘": 13, u"不定": 2, u"捨墮": 30, u"單提": 90, u"提舍尼": 4, u"學法": 100, u"滅諍": 7}


def cat_of(stem):
    for k in (u"波羅夷", u"僧殘", u"捨墮", u"單提", u"提舍尼"):
        if k in stem:
            return k
    if u"不定" in stem:
        return u"不定"
    return u"學法" if u"學" in stem else u"滅諍"


def main():
    L = io.open(BOOK, encoding="utf-8", newline=u"").read().split(u"\r\n")
    h = [i for i, l in enumerate(L) if l.startswith(u"# 附錄")]
    if len(h) != 1:
        raise SystemExit(u"附錄標題存 %d 處，無從稽核" % len(h))
    apx = L[h[0]:]

    live, cur = set(), None                       # 書中實存之案例與小節位置
    for l in L[:h[0]]:
        m = CHAP.match(l)
        if m:
            cur = m.group(1)
            continue
        m = CASE.match(l)
        if m and cur:
            live.add(u"第%s章案例%s" % (cur, m.group(1)))
        m = SECT.match(l)
        if m and cur:
            live.add(u"第%s章第%s節" % (cur, m.group(1)))

    tot = hit = 0
    bad, got = [], set()
    i = 0
    while i < len(apx):
        m = HEAD.match(apx[i])
        if not m:
            i += 1
            continue
        bu, stem, n = m.group(1), m.group(2), int(m.group(3))
        nsx = int(m.group(4)) if m.group(4) else None
        fam = u"尼" if u"尼戒本" in bu else u"比"
        cat = cat_of(stem)
        got.add((fam, cat))
        want = (NIR if fam == u"尼" else BHR).get(cat)
        if want is None or want != n:
            bad.append(u"%s：%s 篇題自報 %d 條，戒本之數 %s" % (bu, stem, n, want))
        j, seen, nhit, ntxt = i + 1, [], 0, 0
        while j < len(apx) and not HEAD.match(apx[j]):
            line = apx[j].strip()
            r = ROW.match(line)
            if r:
                a, b = int(r.group(1)), int(r.group(2) or r.group(1))
                tag = u"%d" % a if a == b else u"%d～%d" % (a, b)
                seen.extend(range(a, b + 1))      # 「1～69.」之合列行自展開，歷號之數仍逐號核
                w = r.group(3).strip()
                if w == u"－":
                    pass
                elif w in live:
                    nhit += b - a + 1
                else:
                    bad.append(u"%s：第%s條之指針『%s』書中無此案例" % (stem, tag, w))
                if not any(k in line for k in (u"（律文合見前條", u"（與前部共戒",
                                               u"（律云與大僧戒無異")):
                    ntxt += b - a + 1
                    # 戒文欄既自稱律文原句，須在語料連寫可查——本檢不複用產生器之假設，逕量成文之書。
                    body = line[line.find(u"「") + 1:line.rfind(u"」")] if u"「" in line else u""
                    nb = _tk.norm(re.sub(u"[『「』」]", u"", body))
                    if len(nb) >= 8 and nb not in _tk.VINAYA:
                        bad.append(u"%s：第%s號之戒文於語料不連寫：%s" % (stem, tag, body[:36]))
                # 共戒之號（乙部篇首，律但云「義如上」）依凡例「不可於乙部另指」——
                # 第卅七輪之實害：案例題內「一百零九條的第一條」被指針式樣認成第1條，
                # 遂使共戒之號得了一個指著別宣案例的假戶口（指針存在，故舊檢不報）。
                if u"（與前部共戒" in line and w != u"－":
                    bad.append(u"%s：第%s號為與前部共戒（律不別宣），書中欄卻指『%s』" % (stem, tag, w))
            elif u"書中：" in line and line != u"｜書中：":
                bad.append(u"%s：附錄第 %d 行有『書中：』而不成歷號式：%s" % (stem, j + 1, line[:26]))
            j += 1
        if seen != list(range(1, n + 1)):
            miss = sorted(set(range(1, n + 1)) - set(seen))
            dup = sorted({x for x in seen if seen.count(x) > 1})
            bad.append(u"%s：歷號缺 %s／重 %s｜實列 %d 行" % (stem, miss[:12], dup, len(seen)))
        if nsx is not None and nsx != ntxt:
            bad.append(u"%s：篇題自報別宣 %d，實數 %d" % (stem, nsx, ntxt))
        tot += len(seen)
        hit += nhit
        print(u"  %s戒｜%-16s｜歷號 %3d／%3d｜有戒文 %3d｜書中案例 %3d"
              % (fam, stem, len(seen), n, ntxt, nhit))
        i = j
    exp_p = {(u"比", k) for k in BHR} | {(u"尼", k) for k in NIR}
    if got != exp_p:
        bad.append(u"篇之有無不合：缺 %s／多 %s" % (sorted(exp_p - got), sorted(got - exp_p)))
    want_tot = sum(BHR.values()) + sum(NIR.values())
    if tot != want_tot:
        bad.append(u"歷號總數 %d，兩部戒本應 %d" % (tot, want_tot))
    print(u"== 歷號共 %d 號（合列行已展開）｜書中已標案例 %d 條（書中案例位置共 %d 處可指）" % (tot, hit, len(live)))
    if bad:
        for b in bad[:20]:
            print(u"  ✗ " + b)
        raise SystemExit(u"附錄稽核不合格：%d 項" % len(bad))
    print(u"合格：每一條皆有戶口，指針俱可達，自報俱實")


def _norm(s):
    return s.replace("\r\n", "\n").replace(u"\n \n", u"\n").rstrip(u"\n")


def _cmp(book_apx, draft, tag):
    """書身之附錄塊 vs 一份草稿逐字對合；回（差行數, 首差行, 病句或 None）。"""
    a, b = _norm(book_apx).split(u"\n"), _norm(draft).split(u"\n")
    diffs = [k for k in range(max(len(a), len(b))) if (a[k] if k < len(a) else None) != (b[k] if k < len(b) else None)]
    if not diffs:
        return 0, 0, None
    k = diffs[0]
    return len(diffs), k + 1, (u"%s：%d 行有差（首在第 %d 行｜書 %d 行・稿 %d 行）" % (
        tag, len(diffs), k + 1, len(a), len(b)))


def drift():
    """四之檢（第 155 輪改）：書中附錄須＝產生器**今態**，非＝紙上之草稿檔。
       舊法只比檔，檔一陳舊即假綠——154 之實害：器已改簡寫規則，檔未重生，尺仍報合格。
       今兩道並檢：①書身 vs 器今態（G.md）；②檔 vs 器今態（不同齡即紅，先 `gen_appendix --go`）。
       凡例須含器今算之通數句。"""
    raw = io.open(BOOK, encoding="utf-8", newline=u"").read()
    a = raw.find(u"# 附錄")
    assert a >= 0, u"書中查無附錄"
    # 版權頁（第 94 輪之外部增補）附於全書之末，非附錄之文；漂移檢以此為界。
    _col = raw.find(u"**版權頁**", a)
    _seg = raw[a:_col] if _col > 0 else raw[a:]
    _seg = _seg.rstrip()
    if _seg.endswith(u"---"):
        _seg = _seg[:-3].rstrip()
    book_apx = _seg.replace(chr(13) + chr(10), chr(10))
    ap = os.path.join(os.path.dirname(os.path.abspath(__file__)), u"appendix_jieben.md")
    import contextlib as _cl
    # 遮其噪音須用真檔（產生器會 sys.stdout.reconfigure，StringIO 無此法）
    _dn = open(os.devnull, "w", encoding="utf-8")
    with _cl.redirect_stdout(_dn):
        import gen_appendix as G
    _dn.close()
    live = u"\n".join(G.md)                      # 器今態（記憶體，未經紙上之檔）
    tong = G._TONG
    bad = []
    n1, k1, msg = _cmp(book_apx, live, u"書身與產生器今態不合")
    if msg:
        bad.append(msg + u"——換版未重算，或書被直改")
    if os.path.exists(ap):
        mdfile = io.open(ap, encoding="utf-8", newline=u"").read()
        n2, k2, msg2 = _cmp(mdfile, live, u"草稿檔與產生器今態不同齡")
        if msg2:
            bad.append(msg2 + u"——先 `gen_appendix --go` 重生，再 `append_appendix --refresh --go`")
        stale = u"%d 行差" % n2 if msg2 else u"同齡"
    else:
        stale = u"無檔"
    if tong not in book_apx:
        bad.append(u"凡例缺產生器現算之『至通數之別』句——md 為舊版")
    print(u"漂移檢｜書附錄 %d 行／器今態 %d 行｜書對器：%s｜檔對器：%s｜通數句：%s" % (
        len(_norm(book_apx).split(u"\n")), len(_norm(live).split(u"\n")),
        (u"%d 行差" % n1) if msg else u"合", stale,
        u"在" if tong in book_apx else u"缺"))
    if u"--negtest" in sys.argv:
        one = live.split(u"\n")
        hit1 = _cmp(book_apx, u"\n".join(one[:len(one) // 2] + [u"（植一行）"] + one[len(one) // 2 + 1:]), u"負測・改稿")[2]
        hit2 = _cmp(book_apx, _norm(book_apx) + u"\n9. 植一行｜書中：第七章案例九", u"負測・書多一行")[2]
        print(u"負測｜削一行換一行：逮 %s｜書身多植一行：逮 %s（俱宜逮）" % (
            u"有" if hit1 else u"未逮", u"有" if hit2 else u"未逮"))
        raise SystemExit(0 if (hit1 and hit2) else 1)
    if bad:
        for b in bad:
            print(u"  ✗ " + b)
        raise SystemExit(u"附錄漂移：%d 項" % len(bad))


CATH = re.compile(u"^#{3,4} ")
CH1 = re.compile(u"^# 第\\S+?章(.*)$")
RNG = re.compile(u"(\\d{1,3}|[〇零一二三四五六七八九]{1,4})\\s*(?:[～~–—-]|至)\\s*(?:第)?(\\d{1,3}|[〇零一二三四五六七八九]{1,4})")
MARK = re.compile(u"第[^。；）\\n]{0,40}?(?:條|波羅夷|僧殘|提舍尼)")


def _cn2int(s):
    if s.isdigit():
        return int(s)
    tot, cur = 0, 0
    for c in s:
        i = 0 if c == u"〇" else U.find(c)
        if i > 0 or c == u"〇" or c == u"零":
            cur = 0 if c == u"〇" else i
        elif c == u"十":
            tot += (cur or 1) * 10
            cur = 0
        elif c == u"百":
            tot += (cur or 1) * 100
            cur = 0
        else:
            return -1
    return tot + cur


def _hitset(L, h0):
    """書附錄之落點集：{族: 有落點之號}（合列行已展開；號之族屬依篇題『比／尼』，同號異篇取並集——口徑寬，不罰）。"""
    hit = {u"比": set(), u"尼": set()}
    bu = None
    for l in L[h0:]:
        m = HEAD.match(l)
        if m:
            bu = m.group(1)
            continue
        r = ROW.match(l.strip())
        if r and bu:
            if r.group(3).strip() == u"－":
                continue
            fam = u"尼" if u"尼戒本" in bu else u"比"
            a, b = int(r.group(1)), int(r.group(2) or r.group(1))
            hit[fam].update(range(a, b + 1))
    return hit


def _segs(lines):
    """書身（非案例）標題之條號範圍：[(行, 族, 起, 迄, 題)]；管轄與產生器同域（第…條／波羅夷／僧殘／提舍尼）。"""
    segs, fam = [], u"比"
    for i, l in enumerate(lines):
        m = CH1.match(l)
        if m:
            fam = u"尼" if (u"比丘尼" in m.group(1) or u"不共單提" in m.group(1)) else u"比"
            continue
        if not CATH.match(l) or l.startswith(u"#### 案例"):
            continue
        for mm in MARK.finditer(l):
            for x, y in RNG.findall(mm.group(0)):
                a, b = _cn2int(x), _cn2int(y)
                if a > 0 and b > 0:
                    segs.append((i + 1, fam, min(a, b), max(a, b), l.strip()[:44]))
    return segs


def rangechk():
    """五之檢（第 155 輪立）：非案例標題以『第a～b條』簡寫列號，產生器 book_index 於此式不展開（只點全段），
       其號若別無標記便靜靜退成『－』——第 152 輪之實害（節題改簡寫，十六號之落點無聲而失）。
       本檢不罰修辭，只罰『簡寫＋實損』：段中成員須於附錄別有落點，否則紅並點名。
       合法之全段總覽（第八・九章矩陣（第1～45條）之類）其號俱另有落點，故不觸。"""
    L = io.open(BOOK, encoding="utf-8", newline=u"").read().split(u"\r\n")
    hh = [i for i, l in enumerate(L) if l.startswith(u"# 附錄")]
    if len(hh) != 1:
        raise SystemExit(u"附錄標題存 %d 處，無從稽簡寫" % len(hh))
    hit = _hitset(L, hh[0])
    segs = _segs(L[:hh[0]])
    bad = []
    for ln, fam, lo, hi, t in segs:
        miss = [q for q in range(lo, hi + 1) if q not in hit[fam]]
        if miss:
            bad.append(u"L%d %s｜『%s』段 %d～%d 之第 %s 條於附錄全無落點（簡寫為器所不取，宜改逐號列舉）" % (
                ln, fam, t, lo, hi, u"、".join(str(x) for x in miss[:14]) + (u"…共 %d" % len(miss) if len(miss) > 14 else u"")))
    ok = len(segs) - len(bad)
    print(u"簡寫檢｜非案例標題之條號範圍 %d 段・成員俱有落點 %d・實損 %d（管轄：書身 ###/#### 標題，案例題外）" % (
        len(segs), ok, len(bad)))
    if u"--negtest" in sys.argv:
        dash = {f: sorted(set(range(1, 180)) - hit[f]) for f in (u"比", u"尼")}
        plant = None
        for f in (u"尼", u"比"):
            run = [q for q in dash[f] if q + 1 in dash[f] and q + 2 in dash[f]]
            if run:
                plant = (f, run[0])
                break
        if plant is None:
            raise SystemExit(u"負測・簡寫｜無相連三號俱無落點者可植，此測無靶（須查）")
        f, a = plant
        s2 = _segs([u"# 第七章 植題", u"### 一、植：單提第%d～%d條（負測）" % (a, a + 2)])
        m2 = [q for q in range(a, a + 3) if q not in hit[f]]
        caught = bool(s2) and len(m2) == 3
        print(u"負測・簡寫｜植『第%d～%d條』於%s端（此三號今俱無落點），成段 %s・缺號 %d／3（俱宜是）" % (
            a, a + 2, f, u"有" if s2 else u"未成段", len(m2)))
        if not caught:
            raise SystemExit(u"負測・簡寫｜未逮")
    if bad:
        for b in bad:
            print(u"  ✗ " + b)
        raise SystemExit(u"簡寫失落點：%d 段" % len(bad))


if __name__ == u"__main__":
    _src = io.open(HP.SRC, encoding="utf-8-sig").read()
    if any(x.startswith(u"# 附錄") for x in _src.replace("\r\n", "\n").split("\n")):
        main()
        rangechk()
        drift()
    else:
        print(u"未｜新稿無附錄，附錄稽核・簡寫・漂移三軸管轄 0，不判（非尺啞）")
