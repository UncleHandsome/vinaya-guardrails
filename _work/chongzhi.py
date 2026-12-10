# -*- coding: utf-8 -*-
"""chongzhi.py ——廣律『初制→重制』之共器（第 180 輪立・外路第五批第十三節）。

病源：律文每條先有初制（『……欲說戒者當如是說：<A>。』），
      因緣既出（老病、命難、不知、囑授……）佛陀再下重制（『自今已去當如是說戒：<B>。』
      或『自今已去當如是結戒：<B>。』）。重制所增之『除時因緣』『無病』『不囑』『知』
      即主觀要件與開緣，是護欄之出口。本書附錄與案例卡向取初制之文（附錄導言已立此口徑），
      於是凡有重制之條，讀者只見其嚴而不見其開——是為『扭曲法意』之根。

治：本器以語料實形就近配對，全量算出（部、篇聚、初制、重制、檔名），
    附錄對照表・凡例宣稱・尺之管轄俱取於此，不另立第二法源。

口徑三則（皆須可證，故寫死於此）：
 一、窗口止於下一條之初制之前（重制必屬同一條之制戒敘事）。
 二、B 與 A 須同部（皆『若比丘』或皆『若比丘尼』），且最長共段子 >= LCS 閾值（預設 6 字），
     否則視為不同戒，不列（防窗口錯切而配錯）。
 三、A 與 B 字面全同者不列——那不是重制，是別處之重申。
用法：python -X utf8 _work/chongzhi.py [-v]
"""
import glob
import io
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
for _p in (ROOT, os.path.join(ROOT, u"_work")):
    if _p not in sys.path:
        sys.path.insert(0, _p)
SEP = chr(10)
LCS = 6
FILES = sorted(glob.glob(os.path.join(ROOT, u"原文", u"*.txt")))

P_CHU = re.compile(u"欲說戒者當如是說：(若比[丘尼])")
P_CHONG = re.compile(
    u"自今已去(?:(?:應|當)?如是[說結]戒|與(?:諸)?比丘結戒|欲說戒者[，]?當如是說)[：:]")
PENALTIES = (u"波羅提提舍尼", u"尼薩耆波逸提", u"僧伽婆尸沙", u"波逸提",
             u"不共住", u"不定法", u"是法名悔過法", u"是名悔過法")
# 篇聚之標：『(N竟)三十捨墮法之二』『一百七十八單提法之七』『九十單提法之三』
P_PIN = re.compile(u"[（(]?[一二三四五六七八九十百\\d]*竟?[）)]?"
                   u"(四波羅夷法|八波羅夷法|十三僧殘法|十七僧殘法|二不定法|三十捨墮法|"
                   u"九十單提法|一百七十八單提法|四提舍尼|八提舍尼|百[眾種]學法|七滅諍法)"
                   u"(?:之[一二三四五六七八九十]+)?")


def _vol_texts():
    out = []
    for f in FILES:
        txt = re.sub(r"\s*", u"", io.open(f, encoding="utf-8-sig", errors="replace").read())
        out.append((os.path.basename(f).replace(u"原文.txt", u"").strip(), txt))
    return out


def lcs(a, b):
    """最長共段子（按字元，忽略標點）。"""
    ca = re.sub(u"[，。、；：『『』』「」！？（）\\s]", u"", a)
    cb = re.sub(u"[，。、；：『『』』「」！？\\s]", u"", b)
    m = [[0] * (len(cb) + 1) for _ in range(len(ca) + 1)]
    best, at = 0, 0
    for i in range(1, len(ca) + 1):
        for j in range(1, len(cb) + 1):
            if ca[i - 1] == cb[j - 1]:
                m[i][j] = m[i - 1][j - 1] + 1
                if m[i][j] > best:
                    best, at = m[i][j], i
    return best, ca[at - best:at]


def pinjue(txt, pos):
    """pos 之前最近之篇聚名（僅供診斷；印面不取——誤掛之例已見，定位一律走附錄）。"""
    got = None
    for m in P_PIN.finditer(txt[:pos]):
        got = m.group(1)
    return got or u"—"


HDR = re.compile(u"^## ([甲乙])、比丘尼?戒本：(.+?)（")
ROW = re.compile(u"^(\\d+)(?:～(\\d+))?\\. ?「(.+?)」")


def apx_index(BL):
    """附錄之行 → [(淨戒文, 部, 篇名, 號起, 號訖, 行)]；篇聚與條號即以書中附錄為法源。"""
    out, cur = [], None
    for i, s in enumerate(BL):
        h = HDR.match(s)
        if h:
            cur = (u"尼" if h.group(1) == u"乙" else u"比", h.group(2).strip())
        m = ROW.match(s.strip())
        if m and cur:
            out.append((flat(m.group(3)), cur[0], cur[1], int(m.group(1)),
                        int(m.group(2) or m.group(1)), i + 1))
    return out


def locate(apx, A):
    """初制 A 在書中附錄之（部, 篇, 號起, 號訖, 行）；查無回 None。取共段最長之號。"""
    fa = flat(A)
    best = None
    for fap, b, pin, n1, n2, ln in apx:
        k = lcs(fa, fap)[0]
        if fa in fap or fap in fa:
            k = max(k, min(len(fa), len(fap)))
        if k >= 8 and (best is None or k > best[0]):
            best = (k, b, pin, n1, n2, ln)
    return None if not best else best[1:]


SUPPLEMENT = [
    (u"若比丘犯不淨行行婬欲法", u"若比丘共比丘同戒，若不捨戒"),
    (u"若比丘犯不淨行行婬欲法", u"若比丘共比丘同戒，若不還戒"),
    (u"若比丘實無所知，自稱言", u"我已入聖智勝法，我知是、我見是"),
    (u"若比丘，故弄陰失精", u"若比丘故弄陰失精，除夢中"),
    (u"若比丘畜長衣者", u"若比丘衣已竟，迦絺那衣已出，畜長衣經十日"),
    (u"若比丘，居士、居士婦欲為比丘辦衣價", u"是比丘先不受自恣請，到居士家作如是說"),
    (u"若比丘畜長鉢，尼薩耆波逸提", u"若比丘畜長鉢，不淨施得齊十日"),
    (u"若比丘斷僧物而自入己者", u"若比丘知是僧物，自求入己者"),
    (u"若比丘尼，比丘食時供給水、以扇扇者", u"若比丘尼，比丘無病，食時供給水、以扇扇者"),
    (u"若比丘尼問比丘義者", u"若比丘尼欲問比丘義，先不求而問者"),
]


def formula_from(txt, pos):
    """從戒文起點回切至罪級罰則之主句；句內引號不截斷，亦不吞下一條。"""
    depth, hits = 0, []
    for i in range(pos, min(len(txt), pos + 900)):
        ch = txt[i]
        if ch in u"『「":
            depth += 1
        elif ch in u"」』":
            depth = max(0, depth - 1)
        if depth == 0 and (txt.startswith(u"欲說戒者", i) or txt.startswith(u"自今已去", i)):
            break
        if depth == 0 and ch == u"。":
            for term in PENALTIES:
                k = txt.rfind(term, pos, i)
                if k >= 0:
                    hits.append((k, term))
            if hits:
                return txt[pos:i + 1]
    raise ValueError(u"戒文罰則句查無：%s" % txt[pos:pos + 80])


def formula_at(needle):
    """以唯一 needle 回原文完整戒句；不重打律文。"""
    for vn, txt in _vol_texts():
        pos = txt.find(needle)
        if pos < 0:
            continue
        if not txt.startswith((u"若比丘", u"若比丘尼"), pos):
            pos = txt.rfind(u"若比丘", max(0, pos - 240), pos + 1)
            if pos < 0:
                continue
        return formula_from(txt, pos), vn, pinjue(txt, pos)
    raise ValueError(u"補配 needle 查無：%s" % needle)


def supplement_pairs():
    out = []
    for na, nb in SUPPLEMENT:
        a, va, pa = formula_at(na)
        b, vb, pb = formula_at(nb)
        if bu(a) != bu(b):
            raise ValueError(u"補配跨部：%s／%s" % (na, nb))
        n, frag = lcs(a, b)
        out.append({"file": va, "pin": pa, "chu": a, "chong": b, "lcs": n, "frag": frag})
    return out


def pairs(lcs_min=LCS):
    """回 [{'file','pin','chu','chong','lcs','frag'}]，全量、去重、依檔序。"""
    res, seen = [], set()
    for vn, txt in _vol_texts():
        chus = [(m.start(), m.end(), m.group(1)) for m in P_CHU.finditer(txt)]
        for k, (s, e, _lead) in enumerate(chus):
            hi = chus[k + 1][0] if k + 1 < len(chus) else min(len(txt), e + 2600)
            a = formula_from(txt, s + len(u"欲說戒者當如是說："))
            local_seen = set()
            for m2 in P_CHONG.finditer(txt[e:hi]):
                lead_end = e + m2.end()
                q = re.search(u"若比[丘尼]", txt[lead_end:min(hi, lead_end + 100)])
                if not q:
                    continue
                b = formula_from(txt, lead_end + q.start())
                if a == b or bu(a) != bu(b) or b in local_seen:
                    continue
                n2, frag2 = lcs(a, b)
                if n2 < lcs_min:
                    continue
                local_seen.add(b)
                key = (a, b)
                if key in seen:
                    continue
                seen.add(key)
                res.append({"file": vn, "pin": pinjue(txt, s), "chu": a,
                            "chong": b, "lcs": n2, "frag": frag2})
    out, seen = [], set()
    for p in supplement_pairs() + res:
        key = (p["chu"], p["chong"])
        if key in seen:
            continue
        seen.add(key)
        out.append(p)
    return out


def bu(x):
    return u"尼" if x.startswith(u"若比丘尼") else u"比"


def flat(s):
    """去標點・空白——書中戒文取自底冊，律文取自原文，標點不必同，故以淨文相驗。"""
    return re.sub(u"[，。、；：『』「」（）？！\\s]", u"", s)


def book_positions():
    """書之淨文行表——引文與否以 flat 之子串驗，標點不計。"""
    import hulan_path as HP
    BL = io.open(HP.SRC, encoding="utf-8-sig").read().replace(chr(13) + SEP, SEP).split(SEP)
    return BL, [flat(s) for s in BL]


def table():
    """回（列, 帳）。列＝(部, 篇名, 號, 初制, 重制, 檔, 書中引初制之行)。"""
    ps = pairs()
    BL, _fb = book_positions()
    apx = apx_index(BL)
    rows, inbook = [], 0
    for p in ps:
        ls = [i + 1 for i, f in enumerate([flat(s) for s in BL]) if flat(p["chu"]) in f]
        loc = locate(apx, p["chu"])
        rows.append((bu(p["chu"]), loc[1] if loc else u"—",
                     u"%d%s" % (loc[2], u"～%d" % loc[3] if loc[3] != loc[2] else u"") if loc else u"—",
                     p["chu"], p["chong"], p["file"], ls))
        if ls:
            inbook += 1
    acct = {"總配對": len(ps), "書中引其初制": inbook, "書中未引": len(ps) - inbook,
            "附錄定位中": sum(1 for r in rows if r[1] != u"—"),
            "尼": sum(1 for r in rows if r[0] == u"尼"),
            "比": sum(1 for r in rows if r[0] == u"比")}
    return rows, acct


if __name__ == u"__main__":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    rows, acct = table()
    print(u"管轄｜%s" % u"・".join(u"%s=%s" % kv for kv in sorted(acct.items())))
    print(u"閾值｜最長共段子 >= %d 字（同部始配）" % LCS)
    if u"-v" in sys.argv:
        for r in rows:
            print(u"%s｜%-12s 第%-6s｜%-9s｜書%s" % (
                r[0], r[1], r[2], r[5], u",".join(map(str, r[6])) or u"—"))
            print(u"    初 %s" % r[3])
            print(u"    重 %s" % r[4])
    else:
        weak = [r for r in rows if len(r[3]) == len(r[4])]
        noloc = [r for r in rows if r[1] == u"—"]
        print(u"等長之配對 %d 組｜附錄定位不中 %d 組（宜 0）" % (len(weak), len(noloc)))
        for r in noloc:
            print(u"  ✗ 定位不中：%s" % r[3][:60])
        sys.exit(1 if (len(rows) < 40 or noloc) else 0)
