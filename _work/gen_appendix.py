# -*- coding: utf-8 -*-
"""附錄產生器：自《四分律》原文逐篇擷取各條之「結戒宣說」，配上本書既有案例之落點，
   生成「全戒本歷條總表」之 markdown 塊（寫入 _work/appendix_jieben.md，不徑改書檔）。
   律文錨點：每條戒之制戒宣告「集十句義乃至正法久住，欲說戒者當如是說：X。」——X 即該條戒文。
   自證：逐篇計數並與戒本之數相符者全收；律文以數條合宣一篇者（眾學法、尼諸篇之一部），
         如實標為「律文合宣 N 條」，不虚報為全。
用法：python -X utf8 _work/gen_appendix.py [--go]
"""
import os as _hp_os, sys as _hp_sys; _hp_sys.path.insert(0, _hp_os.path.dirname(_hp_os.path.dirname(_hp_os.path.abspath(__file__)))); import hulan_path as HP  # hulan-path
import difflib
import glob
import io
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
import _tk  # noqa: E402  —— 組字碼折正字之單一法源在其 BRACKET_MAP（逐字閘兩側同一口徑）
DISP = [(u"[" + k + u"]", v) for k, v in _tk.BRACKET_MAP.items()]


def disp(t):
    """印面之形：語料之 CBETA 組字碼折為正字（『[真/心]』→『瞋』），無正字可折者存其形。"""
    for a, b in DISP:
        t = t.replace(a, b)
    return t


def inner_q(t):
    """戒文內之引號折為『』：本表以「」為戒文之外框，律文原有之引號須降一層（甲部多已作『』，
       尼部新收之條（八波羅夷六～八・三十捨墮七條）則原文件用「」，不折則兩套書中形不一致。"""
    out = []
    for ch in t:
        out.append({u"「": u"『", u"」": u"』"}.get(ch, ch))
    return u"".join(out)


BOOK = HP.SRC
U = u"零一二三四五六七八九"
DECLARE = re.compile(u"如是說(?:戒)?[：:]")
SPLIT = re.compile(u"集十句義")
# 尾標：『(N)』『(N竟)』之半形全形俱收；容『(N竟』反括號佚失一處（01-10「痛惱所纏。(五竟三十捨墮法之二」）；
# 亦容『(N篇名竟)』——二不定法之末標作「(二不定法竟)」，缺此式則第二條之界不立。
# 「竟」在而反括號佚者方許無閉，故篇內列舉之「(一)」「(三」之屬仍不入界（界之真偽另有閘）。
TAIL = re.compile(u"[(（]([〇零一二三四五六七八九十百]{1,5})[^()]{0,10}?(?:竟[)）]|竟|[)）])")
# 界後另起之因緣語（隨制並宣之條，其界唯以此件與篇內戒文列舉分別）
NIYUAN = re.compile(u"^\\s*(?:爾時|時有|時諸|復次)")
RUN_MIN = 8                             # 連段全同之歷號行，滿此數方合為「a～b.」一行
ENDS = [(u"波羅夷", u"不共住。"), (u"僧殘", u"僧伽婆尸沙。"), (u"捨墮", u"尼薩耆波逸提。"),
        (u"提舍尼", u"波羅提提舍尼。"), (u"學法", u"式叉迦羅尼。"), (u"單提", u"波逸提。"),
        (u"不定", u"不定法。")]

# 篇序：(部, 篇名, 章標題, 罪級, 戒本應有條數, 原文檔)
PLAN = [
    (u"甲、比丘戒本", u"四波羅夷法", u"四波羅夷（斷頭罪）", u"波羅夷", 4, u"01-10"),
    (u"甲、比丘戒本", u"十三僧殘法", u"十三僧殘（僧伽婆尸沙）", u"僧殘", 13, u"01-10"),
    (u"甲、比丘戒本", u"二不定法", u"二不定法（隨所犯而治，不立定名）", u"不定", 2, u"01-10"),
    (u"甲、比丘戒本", u"三十捨墮法", u"三十捨墮（尼薩耆波逸提）", u"捨墮", 30, u"01-10"),
    (u"甲、比丘戒本", u"九十單提法", u"九十單提（波逸提）", u"單提", 90, u"11-21"),
    (u"甲、比丘戒本", u"四提舍尼", u"四提舍尼（波羅提提舍尼）", u"提舍尼", 4, u"11-21"),
    (u"甲、比丘戒本", u"百眾學法", u"百眾學法（式叉迦羅尼）", u"學法", 100, u"11-21"),
    (u"乙、比丘尼戒本", u"八波羅夷法", u"八波羅夷（斷頭罪）", u"波羅夷", 8, u"22-30"),
    (u"乙、比丘尼戒本", u"十七僧殘法", u"十七僧殘（僧伽婆尸沙）", u"僧殘", 17, u"22-30"),
    (u"乙、比丘尼戒本", u"三十捨墮法", u"三十捨墮（尼薩耆波逸提）", u"捨墮", 30, u"22-30"),
    (u"乙、比丘尼戒本", u"一百七十八單提法", u"一百七十八單提（波逸提）", u"單提", 178, u"22-30"),
]
def mie_names():
    """七滅諍之名與次第一律取戒本之宣告句（「應與X，當與X」七番），不從後人科判，亦不手打——
       手打必與律文異次（南傳傳本以多人語為第五，《四分律》戒本以覓罪相為第五）。"""
    s = corpus(u"11-21")
    k = s.find(u"七滅諍法")
    assert k >= 0, u"戒本『七滅諍法』段不可得"
    nm = re.findall(u"應與([^，；]{2,8})，當與\\1", s[k:k + 800])
    assert len(nm) == 7, u"宣告句得 %d 名（應 7）：%s" % (len(nm), nm)
    return nm


rows = []

def cn2int(s):
    if s == u"十":
        return 10
    if u"百" in s:
        a, b = s.split(u"百", 1)
        v = (U.index(a) if a else 1) * 100
        if b:
            if u"十" in b:
                c, d = b.split(u"十", 1)
                v += (U.index(c) if c else 1) * 10 + (U.index(d) if d else 0)
            elif b in U:
                v += U.index(b)
        return v
    if s.startswith(u"十"):
        return 10 + (U.index(s[1]) if len(s) > 1 else 0)
    if u"十" in s:
        a, b = s.split(u"十")
        return U.index(a) * 10 + (U.index(b) if b else 0)
    return U.index(s) if s in U else -1


def corpus(tag):
    f = [p for p in glob.glob(os.path.join(ROOT, u"原文", u"*.txt")) if tag in os.path.basename(p)]
    s = io.open(f[0], encoding="utf-8").read().replace("\r\n", "\n")
    return s


def pick(chunk, cat):
    """界內取該條戒文，四层退路：結戒宣說 → 任何「說：」宣說 → 「若X…罪級」句 → 學法之「不得X」句。

    上限 420 字：僧殘第十二（污他家行惡行）之結戒宣說含三諫驅出之全文，實測 340 字，
    舊上限 240 遂使此條淪為『合見前條』——非律文未別宣，是尺太短（用戶所引外審即指此）。
    """
    term = dict(ENDS)[cat]
    if cat == u"提舍尼":
        # 初制以「是法名悔過法」收；generic 罪級只在犯相末出現，直取會把故事與重制一併吞入。
        flat = chunk.replace(u"\n", u"").replace(u"\u3000", u"")
        lead = re.search(u"欲說戒者當如是說[：:]", flat)
        tail = flat[lead.end():] if lead else flat
        m = re.search(u"若比丘.*?是法名悔過法。", tail)
        if m and 8 <= len(m.group(0)) <= 420:
            return m.group(0)
    bare = term.rstrip(u"。")
    terms = [term, bare] + ([u"突吉羅。", u"突吉羅"] if cat == u"學法" else [])
    m = list(re.finditer(u"集十句義[^：]{0,40}[：:]", chunk))
    for pat in ([m[-1]] if m else []):
        tail = chunk[pat.end():pat.end() + 900]
        p = tail.find(term)
        cut = len(term)
        if p < 0:
            # 律文有未斷句者：尼波羅夷六～八作「…是比丘尼波羅夷不共住犯此八事故…」，句末無圓點，
            # 舊口徑強求「不共住。」遂整條丟棄，附錄反報『律文合見前條，未別宣』——非律不別宣，是尺太苛。
            bare = term.rstrip(u"。")
            p = tail.find(bare)
            cut = len(bare)
            if p >= 0:
                nx = re.search(u"[。；]", tail[p + cut:p + cut + 7])
                if nx:
                    cut += nx.end()
        if p >= 0:
            t = tail[:p + cut].replace(u"\n", u"").replace(u"\u3000", u"").strip().strip(u"『「』」 ")
            # 宣說前段不入戒文：附錄凡例明言戒文乃「欲說戒者當如是說」之後所宣之原句，
            # 而十句義之列舉常與宣說句同段（『一、攝取於僧……當如是說：若比丘…』），
            # 不削則此格以結戒動機冒充戒文（實測四波羅夷第1、尼八波羅夷第1 兩格）。
            dm = list(re.finditer(u"(?:如是|如此)說[：:]", t))
            if dm:
                t = t[dm[-1].end():]
            if 8 <= len(t) <= 420:
                return t
    best = None
    for mm in re.finditer(u"(?:如是|如此)說(?:戒)?[：:]([^：]{4,420}?" + re.escape(term) + u")", chunk):
        t = mm.group(1).replace(u"\n", u"").replace(u"\u3000", u"").strip().strip(u"『「』」 ")
        if 8 <= len(t) <= 420:
            best = t
    if best:
        return best
    # 尾標所切之界本身就是戒文者（尼端多段不作「集十句義」，只宣一句）：舊口徑至此只剩
    # 「若過，尼薩耆波逸提。」之零頭（實測尼捨墮第3・5・6・7・12・15・17 七條），
    # 今先認全段——以「若」起、以罪級收、段中無「義如上」者，即以此段為戒文（仍是語料之連續子串）。
    cc = chunk.replace(u"\n", u"").replace(u"\u3000", u"").strip(u"｜|『「』」 \r\n\t ")
    for tt in (term, bare):
        if cc.startswith(u"若") and cc.endswith(tt) and u"義如上" not in cc and 8 <= len(cc) <= 420:
            return cc
        if cc.startswith(u"若") and u"義如上" not in cc:
            q = cc.find(tt)                       # 段末若另接細判或「此是時。」之屬，取至第一處罪級止
            if q >= 0 and 8 <= q + len(tt) <= 420:
                nx = re.search(u"[。；]", cc[q + len(tt):q + len(tt) + 4])
                return cc[:q + len(tt) + (nx.end() if nx else 0)]
    if cat == u"學法":                                 # 眾學法多作「不得X，式叉迦羅尼（如上）」之別宣
        p = chunk.rfind(u"式叉迦羅尼")
        if p >= 0:
            w = chunk[max(0, p - 90):p]
            st = max(w.rfind(u"。"), w.rfind(u"\n"), w.rfind(u"；"))
            t = ((w[st + 1:] if st >= 0 else w) + u"式叉迦羅尼").replace(u"\n", u"")
            t = re.sub(u"[，,]?\\s*(如上|亦如是)[^。]*$", u"", t).strip(u" ，。") + u"。"
            if 6 <= len(t) <= 90 and (t.startswith(u"不得") or t[0] in u"當應"):
                return t
    for tt in terms:
        for mm in re.finditer(u"若[^。\n]{4,200}?" + re.escape(tt), chunk):
            t = mm.group(0).replace(u"\n", u"")
            if 10 <= len(t) <= 240:
                return t
    return None


def xue_rules(seg):
    """百眾學法不依本地重複尾標，改依 100 個獨立宣說單元之源序回切。

    「式叉迦羅尼／式叉伽羅尼／尸叉罽賴尼」是同一罪級之本地異形；
    五條但云「坐亦如上／如是」者仍各為一單元，不補造原文。重制句與
    初制句須併為同一條：以其間是否有新因緣、犯相或尾界判之。
    """
    term = u"(?:式叉(?:迦|伽)羅尼|尸叉罽賴尼)"
    pat = re.compile(
        u"(?:欲說戒者當如是說[：:]|自今已去(?:應|當)如是說戒[：:]|"
        u"自今已去(?:與諸比丘結戒)?[，：])"
        u"([^。\n]{4,180}?" + term + u"[。；，])"
        u"|^((?:人[^。\n]{0,30}。)?(?:不得|人)[^。\n]{4,180}?" + term + u"[。；，])",
        re.M)
    events = [(m.start(), m.end(), u"decl", m) for m in pat.finditer(seg)]
    events += [(m.start(), m.end(), u"short", m)
               for m in re.finditer(u"^(?:坐)?亦(?:如上|如是)。", seg, re.M)]
    events.sort(key=lambda x: x[0])
    units, prev_end = [], 0
    for start, end, kind, m in events:
        if kind == u"short":
            text, is_decl = m.group(0), False
        else:
            text = (m.group(1) or m.group(2)).replace(u"\n", u"").strip()
            if u"欲說戒者當如是說：" in text:
                text = text.split(u"欲說戒者當如是說：", 1)[1]
            text = re.sub(u"[，,]\\s*$", u"。", text)
            is_decl = m.group(1) is not None
        gap = seg[prev_end:start]
        close_gap = (not re.search(u"爾時|若比丘|痛惱所纏|病惱所纏|[(（][〇零一二三四五六七八九十百]", gap)
                     and (len(gap) < 250 or u"彼疑" in gap))
        same_rule = ((u"佛言" in gap or u"彼疑" in gap)
                     and difflib.SequenceMatcher(None, units[-1][2], text).ratio() >= 0.55)
        if is_decl and units and (close_gap or same_rule):
            units[-1][2] = text
        else:
            units.append([start, text, text])
        prev_end = end
    assert len(units) == 100, u"百眾學法單元得 %d（應 100），不可依亂尾標補號" % len(units)
    assert units[0][2].startswith(u"當齊整著涅槃僧") and units[-1][2].startswith(u"人持蓋")
    return [(i + 1, u[2]) for i, u in enumerate(units)]


def rules_of(s, stem, cat, exp=0):
    """篇題（含其「之子卷」）定範圍 → 尾標定條界 → 界內取戒文；行號以界之序為準。"""
    alias = {u"百眾學法": u"百[眾種]學法", u"四提舍尼": u"四(?:波羅提|波提)?提舍尼(?:法)?"}
    pats = [(u"四波羅夷法", u"四波羅夷法"), (u"十三僧殘法", u"十三僧殘法"), (u"二不定法", u"二不定法"),
            (u"三十捨墮法", u"三十捨墮法"),
            (u"九十單提法", u"九十單提法"), (u"四提舍尼", u"四(?:波羅提)?提舍尼(?:法)?"),
            (u"百眾學法", u"(?:百[眾種]學法|式叉迦羅尼法)(?:之一)?"), (u"七滅諍法", u"七滅諍法"),
            (u"八波羅夷法", u"八波羅夷法"), (u"十七僧殘法", u"十七僧殘法"),
            (u"一百七十八單提法", u"一百七十八單提法")]
    pts = []
    for key, rx in pats:
        for m in re.finditer(u"(?:^|\n)" + rx + u"(?:之[〇零一二三四五六七八九十]+)?[ \t）)]*", s):
            pts.append((m.start(), key, m.end()))
    pts.sort()
    mine = [p for p in pts if p[1] == stem]
    if not mine:
        return []
    a = mine[0][0]
    after = [p for p in pts if p[1] != stem and p[0] > a]
    b = after[0][0] if after else len(s)
    seg = s[a:b]
    if stem == u"百眾學法" and cat == u"學法":
        return xue_rules(seg)
    if os.environ.get(u"JDBG"):
        n_jing = len([m for m in TAIL.finditer(seg) if u"竟" in m.group(0)])
        print(u"  DBG %s｜段 %d 字｜尾標 %d（含竟 %d）" % (stem, len(seg), len(list(TAIL.finditer(seg))), n_jing))
    out, prev = [], 0
    off, prevn = 0, 0
    term = dict(ENDS)[cat]
    for m in TAIL.finditer(seg):
        n = cn2int(m.group(1))
        if n <= 0:
            continue
        before = seg[max(0, m.start() - 24):m.start()]
        # 條界之真伪：帶「竟」、前文以「痛惱所纏」收（因緣之例）、或前文即以罪級收「且後文另起因緣」——
        # 第三式乃「隨前條並宣」之條（尼單提第118號教人誦習呪術，全篇唯此一見）：律但宣戒文，
        # 不附犯相與不犯段，故無「痛惱所纏」可據；舊口徑不認此式，遂使該號別宣之戒文佚於前條界內，
        # 附錄反報『未別宣』。必兼「後文另起因緣」者，以篇內戒文之列舉「(一)(二)(三)」亦以罪級收，
        # 不兼此件則增 61 偽界（實測），反噬其後之號。
        real = ((u"竟" in m.group(0)) or before.endswith(u"痛惱所纏。")
                or (before.rstrip(u"\n\r\t ").endswith(term)
                    and NIYUAN.match(seg[m.end():m.end() + 12])))
        if not real:
            continue                      # 篇內列舉之括號（如「(一)」）非條界；條界帶「竟」或以「痛惱所纏」收
        if n == 1 and prevn >= 50:          # 唯篇之後半自一重數者還其連號（小數列之「(一)」乃條內列舉，非重數）
            off += prevn
        prevn = n
        nn = off + n
        if exp and nn > exp:
            if n <= exp:                    # 篇末之標本已作全域號（「(一百七十八波逸提法竟)」即第178條，非重數78），
                nn = n                      # 加偏移反成 278 而逾篇——故先退偏移，不退則實據此標所宣之戒文即佚
            else:
                prev = m.end()              # 既逾全域之數又非本篇之號者（卷次括號）不立界
                continue
        t = pick(seg[prev:m.start()], cat)
        prev = m.end()
        if t:
            out.append((nn, t))
    dedup, seen = [], set()
    for n, t in out:                      # 同號重出（界之偽）者唯留其先
        if n in seen or n < 1:
            continue
        seen.add(n)
        dedup.append((n, t))
    return sorted(dedup)


def int2cn(n):
    if n < 10:
        return U[n]
    if n == 10:
        return u"十"
    if n < 20:
        return u"十" + U[n - 10]
    return U[n // 10] + u"十" + (U[n % 10] if n % 10 else u"")


def num_cn(n):
    """百位數之漢讀（第 89 輪・A3 附錄終筆用）：int2cn 只及九十九，號數四百八十三在彼即越界。
    終筆之數一取 _TOT 自算，不手打——手打則改表之日必漂。"""
    if n < 100:
        return int2cn(n)
    h, r = divmod(n, 100)
    s = U[h] + u"百"
    if r == 0:
        return s
    if r < 10:
        return s + u"〇" + U[r]
    return s + int2cn(r)


def book_index():
    """書中條次索引：{(族, 罪級, 條次): 「第N章案例M」或「第N章第X節」}；章→族類之配屬依本書今制。

    標記不止於案例：第十章四提舍尼乃以小節逐條陳述（『#### 1. …（第N條）』），
    若只取『#### 案例』則此四條於附錄反成『－』——收而未列，是附錄之誤，非書之缺。
    故凡帶『第N條』式標記者一律入索引，案例歸案例、非案例者歸其所在之節。
    """
    L = io.open(BOOK, encoding="utf-8", newline="").read().split(u"\r\n")
    CHH = re.compile(u"^# 第(.+?)章")
    st = [(cn2int(m.group(1)), i) for i, l in enumerate(L) for m in [CHH.match(l)] if m]
    # 章→(族, 罪級) 不手打章號（第 91 輪之教：拆章後舊表 12/13/14/15 盡錯，附錄『－』暴增 127 號）；
    # 改取 H1 之題與族類對位——題含『比丘尼／不共單提』者歸尼，含罪級名者取其級；
    # 尼部首章題作『為什麼比丘尼戒更多？』而不名罪級，其內含八波羅夷與十七僧殘，故歸波羅夷，
    # 僧殘之號由標記旁之篇名（KW）另定。
    kind = {}
    _CH2 = re.compile(u"^# 第(.+?)章\\s*(.*)$")
    for _m in [_CH2.match(x) for x in L]:
        if not _m:
            continue
        _n, _t = cn2int(_m.group(1)), _m.group(2)
        _fam = u"尼" if (u"比丘尼" in _t or u"不共單提" in _t) else u"比"
        _cat = next((k2 for k2 in (u"波羅夷", u"僧殘", u"捨墮", u"單提", u"提舍尼") if k2 in _t), None)
        if _cat is None and u"比丘尼" in _t:
            _cat = u"波羅夷"
        if _cat:
            kind[_n] = (_fam, _cat)
    NUM = re.compile(u"[〇零一二三四五六七八九十百]{1,4}|\\d{1,3}")
    RNG = re.compile(u"(\\d{1,3}|[〇零一二三四五六七八九十百]{1,4})\\s*(?:[～~–—-]|至)\\s*(?:第)?(\\d{1,3}|[〇零一二三四五六七八九十百]{1,4})")
    SECH = re.compile(u"^### ([〇零一二三四五六七八九十]+)、")
    SPLIT = re.compile(u"[、，：:；;（）()·—／\\s]+")
    # 一篇之主而章兼他篇者（第十章有提舍尼、眾學法、七滅諍），其號須由標記旁之篇名定歸屬：
    # 「（眾學法第26～48條）」之「學法」在「第」字前六字內，或標記以篇名收尾（「第十、十一僧殘」）者從之；
    # 無篇名可據者仍從本章主篇。此即第十章食組二十三条於附錄不作『－』之故。
    KW = [(u"學法", u"學法"), (u"眾學", u"學法"), (u"式叉迦羅尼", u"學法"), (u"波羅夷", u"波羅夷"),
          (u"僧殘", u"僧殘"), (u"僧伽婆尸沙", u"僧殘"), (u"捨墮", u"捨墮"), (u"尼薩耆", u"捨墮"),
          (u"提舍尼", u"提舍尼"), (u"不定", u"不定"), (u"單提", u"單提"), (u"波逸提", u"單提")]
    famcat = {}
    for b, st_, ti, c_, e_, tg in PLAN:
        famcat.setdefault(u"尼" if u"尼" in b else u"比", set()).add(c_)
    idx, idxr, names = {}, {}, []

    def _put(key, lab, isc):
        """強指針之寫入：案例優先於節（第 87 輪）——舊法 setdefault 先掃者勝，
        而第十二章第三節（以『#### 1. …（第N條）』逐條述）在案例一・二之前，
        遂令尼波羅夷 5～8 停在『第十二章第三節』、永不取案例一／二之現行犯解剖。"""
        old = idx.get(key)
        if old is None or (isc and u"案例" not in old):
            idx[key] = lab

    def num(s):
        return int(s) if s.isdigit() else cn2int(s)
    for j, k in enumerate([x[0] for x in st]):
        if k not in kind:
            continue
        fam, cat = kind[k]
        a = st[j][1]
        z = st[j + 1][1] if j + 1 < len(st) else len(L)
        sec = None
        for i in range(a, z):
            l = L[i]
            m = SECH.match(l)
            if m:
                sec = m.group(1)
            if not l.startswith((u"### ", u"#### ")):
                continue
            isc = l.startswith(u"#### 案例")
            tt = l[5:].strip() if isc else l[4:].strip()
            if isc:
                label = u"第%s章%s" % (int2cn(k), tt.split(u"：")[0].strip())
            elif sec:
                label = u"第%s章第%s節" % (int2cn(k), sec)
            else:
                continue
            for mm in re.finditer(u"第[^。；）]{0,40}?(?:條|波羅夷|僧殘|提舍尼)", tt):
                run = mm.group(0)
                # 篇名之取：以『括注為句』——回看至最近的句界（（「：；。）而非定長六字。
                # 舊口徑六字窗會漏掉同一括注內之第二段範圍（『（眾學法第2～25條、第49～100條）』
                # 之第二段遂歸本章主篇『提舍尼』，遂使眾學法 49～52、60～61 六號於附錄成『－』）。
                # 取窗內『離錨最近』之篇名，而非 KW 表之最前者——一名兩現之句自此有定準。
                clause = max([tt.rfind(ch, 0, mm.start()) for ch in u"（「：；。（("] + [-1]) + 1
                near = tt[max(clause, mm.start() - 24):mm.start()] + run
                cat2, pd = cat, -1
                for kw, c2 in KW:
                    p = near.rfind(kw)
                    if p > pd and c2 in famcat[fam]:
                        cat2, pd = c2, p
                # 範圍（『第20～23條』『第一至第四僧殘』）分兩種：在案例標題下，該段之
                # 每一條俱屬此案，故展開；在小節總覽（『矩陣（第1～45條）』）則只點全段、
                # 非逐條解剖，故不列——若列，其端點反以 setdefault 搶去真正案例之指針。
                # 並列之數（『第七、八波羅夷』『第12、13、14條』）為實指諸條，兩處俱收。
                # 範圍所推之號只為弱指針（idxr）：一案例自「第26～48條」者，其中三六、四二
                # 二條實由案例一以戒名解剖，強指針（明列之號與戒名）須優先，否則連列吞單條。
                # ⚠『非案例』標題遇範圍即不取（下兩行）：故節題若把「第1、3、…18條」改作
                #   「第1～18條」之簡寫，此類號便無聲退成『－』——第 152 輪之實害。
                #   形制既為器所讀，改式樣即改碼；守此縫者 apxchk 第五目（簡寫＋實損即紅，點名其號）。
                sp = [(num(x), num(y)) for x, y in RNG.findall(run)]
                if sp:
                    if not isc:
                        continue
                    for x, y in sp:
                        for q in range(min(x, y), max(x, y) + 1):
                            idxr.setdefault((fam, cat2, q), label)
                    for x in NUM.findall(run):      # 範圍之外常並列他號（『第150～155、157、158條』），
                        n2 = num(x)                 # 只展開範圍便漏掉並列者，故兩類俱收
                        if n2 > 0:
                            _put((fam, cat2, n2), label, isc)
                    continue
                for x in NUM.findall(run):
                    n = num(x)
                    if n > 0:
                        _put((fam, cat2, n), label, isc)
            for piece in SPLIT.split(tt):
                if len(piece) >= 5 and piece.endswith(u"戒"):
                    core = re.sub(u"^(不得|若|故|聽|得)", u"", piece)[:-1]
                    if len(core) >= 4:
                        names.append((fam, core, label))
    return idx, names, idxr


rows = []
idx, NAMES, IDXR = book_index()
BKL = io.open(BOOK, encoding="utf-8", newline="").read().split(u"\r\n")
滅諍 = mie_names()


def book_hit(fam, cat, n, txt):
    """該條於書中之位置：先查條號標記（明列者），再查戒名，最後才退到範圍所推之弱指針。
       案例標題只用傳統戒名而未註條號者（第十章案例一『不得大摶飯食戒、不得嚼飯作聲戒』屬此），
       若全篇不列即成『－』，是收而未列；其名之相符須在戒文**起句**：「惡見不捨」亦見於
       第 69 條文中段，只查含有便誤認，故截起句而比。"""
    lab = idx.get((fam, cat, n), u"")
    if lab:
        return lab
    if txt:
        head = re.sub(u"^若比丘尼?|^若|^不得|^故|^聽", u"", txt)[:10]
        for f, core, lb in NAMES:
            if f == fam and core in head:
                return lb
    return IDXR.get((fam, cat, n), u"")


for bu, stem, title, cat, exp, tag in PLAN:
    s = corpus(tag)
    rs = rules_of(s, stem, cat, exp)
    rows.append((bu, stem, title, cat, exp, rs))
    fam = u"尼" if u"尼" in bu else u"比"
    have = dict(rs)
    hit = sum(1 for n in range(1, exp + 1) if book_hit(fam, cat, n, have.get(n)))
    print(u"%-14s｜%-12s｜列 %3d／戒本 %3d｜別宣 %3d｜書中已展開 %3d" % (
        bu, stem, exp, exp, len(have), hit))


def mie_ptr(nm):
    """七滅諍之書中落點（自書中標題實算，非手打名單）：案例標題含其名者優先——案例乃現行犯之解剖；
       次取小節標題（『#### N. …』）所在之節。第十章第三節今具六小節，七條俱有落點。"""
    a = next(i for i, l in enumerate(BKL) if l.startswith(u"# 第十章"))
    z = next(i for i, l in enumerate(BKL[a + 1:], a + 1) if re.match(u"^# 第.+章", l))
    sec, weak = None, None
    for i in range(a, z):
        l = BKL[i]
        m = re.match(u"^### ([一二三四五六七八九十]+)、", l)
        if m:
            sec = m.group(1)
        if not l.startswith(u"#### "):
            continue
        # 第 167 輪：案例題或以序數指滅諍（案例四作「憶念毘尼與罪處所…（七滅諍·第二、第五）」，
        # 第五即覓罪相而題中無其名）——徒以名匹則此號漏指，退為概論之節。故並認序數。
        hitname = nm in l
        if not hitname:
            mo = re.search(u"七滅諍·第([一二三四五六七八九十、第]+)", l)
            if mo:
                hitname = any(cn2int(x.lstrip(u"第")) == 滅諍.index(nm) + 1
                              for x in mo.group(1).split(u"、") if x.lstrip(u"第"))
        if not hitname:
            continue
        if l.startswith(u"#### 案例"):
            return u"第十章" + l[5:].split(u"：")[0].strip()
        if weak is None and sec:
            weak = u"第十章第%s節" % sec
    return weak or u""


def ni_extra():
    """尼端三篇之文與名，俱自語料取（第 166 輪）：
       八提舍尼唯別宣第一條，餘七合宣；百眾學與七滅諍律自云與大僧無異而不出其文。
       名與次第一律取語料之合宣句，不手打——手打必與律異次。"""
    s = corpus(u"22-30")
    K, E = u"欲說戒者當如是說：", u"是法名悔過法。"
    e = s.find(E)
    assert e > 0, u"尼悔過法之結句不可得"
    b = s.rfind(K, 0, e)
    assert b > 0, u"尼悔過法之宣說不可得"
    first = s[b + len(K):e + len(E)]
    m = re.search(u"(乞油[^\n]*?如乞酥無異。)", s)
    assert m, u"尼悔過法之合宣句不可得"
    quote = m.group(1)
    names = [u"乞酥"] + [x.lstrip(u"若") for x in re.split(u"[，、]", quote.split(u"，如乞酥無異")[0])]
    assert len(names) == 8, names
    m2 = re.search(u"下眾學戒與大僧戒無異，故不出耳", s)
    assert m2, u"尼眾學之按語不可得"
    return first, names, quote, m2.group(0)


NI_FIRST, NI_NAMES, NI_QUOTE, NI_ZX = ni_extra()
NI_PLAN = [(u"八提舍尼（波羅提提舍尼）", 8), (u"百眾學法（式叉迦羅尼）", 100), (u"七滅諍法", 7)]


def ni_tail():
    """乙部之殿三篇（第 166 輪）：律於尼端無文可抄者，仍列其號以存戒本之全——
       甲部百眾學之未別宣者既留號，乙部自不得獨刪，否則一表兩制。"""
    out = [u"## 乙、比丘尼戒本：八提舍尼（波羅提提舍尼）（戒本 8 條，律文別宣 1 條｜其第2～8號律文合宣）", u"",
           u"律於尼端唯別宣第一條，餘七條合宣云：「%s」故第2～8號但列其名，不強造戒文。" % NI_QUOTE, u""]
    out.append(u"1. 「%s」　｜書中：－" % inner_q(disp(NI_FIRST)))
    out += [u"%d. %s（律文合見前條，未別宣）　｜書中：－" % (i, x)
            for i, x in enumerate(NI_NAMES[1:], 2)]
    out += [u"", u"## 乙、比丘尼戒本：百眾學法（式叉迦羅尼）（戒本 100 條，律文別宣 0 條｜律云與大僧戒無異）", u"",
            u"律於尼端不出其文，但云：「%s。」故本表仍列其 100 號以存戒本之全，"
            u"其文見甲部百眾學法同號；落點不另指（與前部共通之條，例同上）。" % NI_ZX, u"",
            u"1～100. （律云與大僧戒無異，故不出；其文見甲部同篇）　｜書中：－", u"",
            u"## 乙、比丘尼戒本：七滅諍法（戒本 7 條，律於尼端不出其文）", u"",
            u"七名與次第一依甲部（戒本宣告句之七番）；律於尼端既不出其文，落點亦不另指。", u""]
    out += [u"%d. %s　｜書中：－" % (i, x) for i, x in enumerate(滅諍, 1)]
    out.append(u"")
    return out


def _sum_line():
    """篇數之算式自 PLAN 算出（勿手打：手打必於改 PLAN 時滯後）。"""
    tot = sum(p[4] for p in PLAN) + len(滅諍) + sum(v for _k, v in NI_PLAN)
    out = []
    for bu, nm in ((u"甲、比丘戒本", u"比丘"), (u"乙、比丘尼戒本", u"比丘尼")):
        ns = [p[4] for p in PLAN if p[0] == bu]
        if bu.startswith(u"甲"):
            ns.append(len(滅諍))
        else:
            ns += [v for _k, v in NI_PLAN]
        out.append(u"%s %s＝%d 條" % (nm, u"＋".join(str(x) for x in ns), sum(ns)))
    return (u"%s，共 %d 號；兩部之數各合『比丘二百五十戒』（含二不定法）與『比丘尼三百四十八戒』之通數"
            % (u"、".join(out), tot), tot)


# 第 166 輪：尼端三篇（八提舍尼・百眾學・七滅諍）舊以「無句可抄」而不立號，
# 然甲部百眾學之未別宣者既留號，乙部獨刪即一表兩制（外路報告③，屬實）。今補其 115 號，
# 乙部遂 348、兩部合 598，與正文既稱之通數全同；無文者仍不強造戒文，但列號與其所依。
_sum, _TOT = _sum_line()
_ni = sum(p[4] for p in PLAN if p[0].startswith(u"乙")) + sum(v for _k, v in NI_PLAN)
_ja = sum(p[4] for p in PLAN if p[0].startswith(u"甲")) + len(滅諍)   # PLAN 之外別有一篇，與 _sum_line 同一口徑
_TONG = (u"至通數之合：比丘二百五十，本表恰合（含二不定法）；比丘尼三百四十八，本表亦恰合"
         u"（8＋17＋30＋178＋8＋100＋7＝%d）。兩部合 %d 號，與《四分律》戒本之通數全同。"
         u"惟須辨明：尼端之八提舍尼律唯別宣第一條，餘七合宣；七滅諍則律自云與大僧無異而不出其文——"
         u"本表仍列其號以存戒本之全，非強造戒文，亦不以無文而刪號。凡無別宣者，其欄但記所依，"
         u"讀者按號求文，請回甲部同篇或該篇之首條。") % (_ni, _TOT)
md = [u"# 附錄　全戒本歷條總表", u"",
      # 附錄扉頁（第 78 輪・外路第廿八報之裝幀案）：H1 照為卷首之題（目錄條・書籤・印面反查俱指此頁，
      # 故其位不動），唯於產物層升作整頁封面（見 `_print/build_hulan.py` 之 `h1.apx-open`）；
      # 此處只補副題兩行，其號數一依本表自算之 _ja・_ni・_TOT，不另手打（手打即來日必漂移）。
      u"<div class=\"apxcover\">",
      u"<div class=\"arule\"></div>",
      u"<p class=\"ac2\">甲、比丘戒本 %d 號　乙、比丘尼戒本 %d 號　合 %d 號</p>"
      % (_ja, _ni, _TOT),
      u"<p class=\"ac3\">逐條登其結戒原句，並標本書解剖此條之處</p>",
      u"</div>",
      u"",
      u"本表**列盡兩部戒本之每一條**（%s；連段全同者以號段列一行，如『1～69.』，其間逐號之狀態即該行所云，"
      u"非省號、非漏號），"
      u"故任何一號有無收入、收入何章何案，一望可核。戒文一律取該條「欲說戒者當如是說」之後所宣"
      u"的原句（無別宣者取其結戒句或犯相句），不從後人科判轉抄，故任何一行都可回到律文對照。"
      u"其後經佛重制者，本表仍錄初制原句而不代之以重制——代則兩部通數與本地戒本之文俱亂；"
      u"已識別而可明確配對之重制文全數具列於本篇末《廣律初制重制對照》一節，正文則於分析用到該條開緣處"
      u"標【重制戒文】，不以初制之嚴語冒充久定之制。二者之別不在此表，在彼表。"
      u"又，本書以《四分律》為骨架，凡引《五分律》者別立【化地部鏡像】一欄，其文以彼典自證，"
      u"不與本表之四分律語料相混——兩典異譯，形不可互冒。"
      u"電子檔之缺字組字碼能定字者已折為正字（如『[真/心]』作『瞋』），無正字可折者"
      # 第 78 輪・外路第廿七報曾建議以『造字碼位』代此缺字，實測不取：所擬之 U+27655 於
      # Ext-B 字圖中現形為『衣＋末』，與此字之構形不合；且全冊內非 BMP 之字實測 0 枚
      # （`_work/hlnonbmp78.py`），故亦不附加 Ext-B 之伴字體——無靶之刀，來日徒亂字級之量。
      # 此處唯如實述其為 CBETA 述字之法。
      u"（如『[袖-由+宁]』）姑存其形，非排印之誤——此記乃 CBETA 述字之法，以其字之左右構件序於"
      u"括號之內（上例即衣旁加一構件），其碼位未得，故存其記最誠，不以形近之字冒充。" % _sum, u"",
      u"「書中」欄給出本書解剖此條之位置——『第N章案例M』為案例現行犯之解剖，『第N章第X節』為該條於小節內"
      u"具列其名或其號者。**此兩級之別須先說明**：具列者，其條以號（『第N條』『（N）』）或以圈序（①②③…）"
      u"列於該節之表或圖中，讀者可按號求得，然該節未必逐一解剖；解剖之任全在『案例M』一級。"
      u"此級指針已逐處校其具列，不合者由校核逐處點名；指針自此不可空掛；"
      u"其故正在兩級未先說明，致『具列』被讀作『解剖』——口徑之債，與指針之債，此處俱清。"
      u"律文常將數條合為"
      u"一宣（尼戒諸篇尤多），無別宣之號只列號與對應，不強造戒文，故標『律文合見前條』；"
      u"百眾學法一篇之本地尾標重起且重複，不能逐字充當號碼，然全篇實有 100 個先後獨立的宣說單元，"
      u"其首條即「當齊整著涅槃僧」，末條即「人持蓋，不應為說法」，故本表依源序回切並繫為 1～100。"
      u"其中五條只云「坐亦如上／如是」，亦各佔一號而不補造原文；罪級在本地又作「式叉迦羅尼／式叉伽羅尼／尸叉罽賴尼」，"
      u"三者同義異形，皆保留語料實字。"
      u"另須辨明：『－』者謂本表不指落點，其故有三——一者與前部共通之條，律但云「義如上」而不別宣，"
      u"其義見前部同篇，不可於此部另指；二者律於尼端合宣數條，或明云與大僧戒無異而不出其文，"
      u"本表但列其號以存戒本之全，不強造戒文；三者其條本書尚未別立解剖（尼端八提舍尼是也）。"
      u"今作『－』者凡@@DASHR@@行，其號計@@DASHN@@（@@DASHL@@），非缺漏、非刪削。"
      u"除上數處外，諸號悉有落點。", u"",
      _TONG, u""]
for bu, stem, title, cat, exp, rs in rows:
    fam = u"尼" if u"尼" in bu else u"比"
    got = dict(rs)
    # 篇首若干號乃與前部共通之條，律文但云「義如上」而不別宣（乙部尤多）——此非抽取之失，亦非書中之缺。
    # 篇中之散缺者另報其數（舊口徑只報篇首之連段，遂使百眾學法之表頭作「其第1～1號」此等病句）。
    first = min(got) if got else 1
    np_ = [x for x in range(1, exp + 1) if x not in got]
    sc = [y for y in np_ if y >= first]
    parts = []
    if first > 1:
        parts.append(u"其第1號與前部共戒，律文不別宣" if first == 2
                     else u"其第1～%d號與前部共戒，律文不別宣" % (first - 1))
    if sc:
        parts.append(u"另有第%s號律文未別宣" % u"、".join(str(y) for y in sc) if len(sc) <= 12
                     else u"另有 %d 號律文未別宣" % len(sc))
    note = (u"｜" + u"；".join(parts)) if parts else u""
    md += [u"## %s：%s（戒本 %d 條，律文別宣 %d 條%s）" % (bu, title, exp, len(got), note), u""]
    prev = u""
    lines = []
    for n in range(1, exp + 1):
        txt = got.get(n)
        hit = book_hit(fam, cat, n, txt)
        if txt:
            prev = hit
        elif not hit and prev:
            hit = prev            # 律文既合宣，書中亦無從另指——其落點即其所合見之前條之落點
        if txt:
            cell = u"「%s」" % inner_q(disp(txt))
        else:
            cell = (u"（與前部共戒，律文但云義如上，不別宣）" if n < first
                    else u"（律文合見前條，未別宣）")
        lines.append((cell, hit if hit else u"－"))
    # 連段全同者以號段列一行（如「1～69.」）：此類行除號以外別無異文，逐行重出徒費印面（69 行≈2.6 頁）。
    # 唯長段方合（RUN_MIN），小段仍逐號立行以存「某號是否有落點」一望可核之便；稽核之尺（apxchk）自展開。
    k = 0
    while k < len(lines):
        j = k
        while j + 1 < len(lines) and lines[j + 1] == lines[k]:
            j += 1
        if (j - k + 1) >= RUN_MIN:
            md.append(u"%d～%d. %s　｜書中：%s" % (k + 1, j + 1, lines[k][0], lines[k][1]))
        else:                           # 短段不合——一合則連段之內佚號（apxchk 之歷號核即報缺）
            for q in range(k, j + 1):
                md.append(u"%d. %s　｜書中：%s" % (q + 1, lines[q][0], lines[q][1]))
        k = j + 1
    md.append(u"")
    if bu.startswith(u"甲") and u"百眾學法" in title:
        # 七滅諍法乃甲部之殿（戒本次第：波羅夷→僧殘→不定→捨墮→單提→提舍尼→眾學→七滅諍）。
        # 舊版因抽取之便把它甩在全表之最末，遂成『甲未卒業而乙部插在其前、甲之尾條另擱書尾』之倒裝
        # （外路第廿八報指為結構大病，屬實）。今隨甲部百眾學法之後如次 emit，兩部各自完整。
        md += [u"## 甲、比丘戒本：七滅諍法（戒本 7 條）", u"",
               u"七滅諍法不以「若比丘…」之禁語立文，而以七種滅諍之程序為戒；律文結云：「若有諍事起，即應除滅。」",
               u""]
        md += [u"%d. %s　｜書中：%s" % (mi, x, mie_ptr(x) or u"－") for mi, x in enumerate(滅諍, 1)]
        md.append(u"")
    if bu.startswith(u"乙") and u"一百七十八單提" in title:
        md += ni_tail()          # 乙部之殿三篇（第 166 輪補，體例與甲部齊）
# 『－』之數須自算：篇首共戒之號本無別宣之文，故不指落點。舊帳只舉乙部（尼單提前 69 號），
# 而甲部百眾學法首號亦屬此類，遂成「作『－』者其條尚未展開」之誤說——今由本表之實形取數，不復手抄。
_dr, _dn, _seg, _pian = 0, 0, [], u""
for _s in md:
    if _s.startswith(u"## "):
        _pian = _s[3:]
        continue
    if _s.endswith(u"｜書中：－"):
        mm = re.match(u"^(\\d+)(?:～(\\d+))?\\. ", _s)
        a, b = int(mm.group(1)), int(mm.group(2) or mm.group(1))
        _dr += 1
        _dn += b - a + 1
        # 第 166 輪：乙部補三篇後，甲乙兩部同有「百眾學法」「七滅諍法」——不辨部則兩帳相混。
        _bu = _pian[0]
        nm = _pian.split(u"：")[-1].split(u"（")[0]
        if _seg and _seg[-1][0] == _bu and _seg[-1][1] == nm and _seg[-1][3] + 1 == a:
            _seg[-1][3] = b
        else:
            _seg.append([_bu, nm, a, b])
_dl = [u"%s·%s第%d%s號" % (bu, nm, a, (u"～%d" % b) if b > a else u"")
       for bu, nm, a, b in _seg]
md = [s.replace(u"@@DASHR@@", str(_dr)).replace(u"@@DASHN@@", str(_dn))
        .replace(u"@@DASHL@@", u"，".join(_dl)) for s in md]
print(u"『－』自算：%d 行・%d 號（%s）" % (_dr, _dn, u"，".join(_dl)))
# ── 附·本書題記與自撰之登記（第 143 輪，收舊版《修訂版》附錄二之意）──────
# 算在 `_work/hlregister.py`，只登書中已有自稱者；題記與自撰分欄，不把本律原文誤判為非律文。
sys.path.insert(0, os.path.join(ROOT, u"_work"))
import hlregister
# ── 附・本書所稱現代著作之登記（第 171 輪：前報指全書無參考書目）──────────
# 錨取羅馬轉寫（穩定），中文稱與作者自該行取出；唯《原子習慣》只見於對照圖，
# 故另認圖中之【作者：著作】式。版本年份出版社本地未覆核，不標（凡例：未查不掛）。
# 每條：(原文名, 人名之錨, 書名之鰨)。人名取「X·Y（Latin）」之定形，
# 不取括號前之任意中文——泛式會把「美國心理學家」一類上下文吞入人名（第 171 輪首版之病）。
MODERN = [
    (u"Nudge", u"理查·塞勒（Richard Thaler）", u"《助推（Nudge）》", u"理查·塞勒、卡斯·桑斯坦"),
    (u"Fogg Behavior Model", u"BJ·福格（BJ Fogg）", u"福格行為模型（Fogg Behavior Model）", u"BJ·福格"),
    (u"Atomic Habits", None, None, u"詹姆斯·克利爾"),
    (u"Ego Depletion", u"羅伊·鮑邁斯特（Roy Baumeister）", u"「自我耗損理論（Ego Depletion）」", u"羅伊·鮑邁斯特"),
    (u"The Buddhist Monastic Code", u"坦尼沙羅尊者（Thanissaro Bhikkhu）",
     u"《佛教僧伽法典》（The Buddhist Monastic Code）", u"坦尼沙羅尊者"),
    (u"Broken Windows Theory", u"詹姆斯·威爾遜（James Q. Wilson）",
     u"「破窗效應」（Broken Windows Theory）", u"喬治·凱林、詹姆斯·威爾遜"),
]
AUTHOR_ANCHORS = {
    u"Nudge": (u"理查·塞勒（Richard Thaler）", u"卡斯·桑斯坦（Cass Sunstein"),
    u"Fogg Behavior Model": (u"BJ·福格（BJ Fogg）",),
    u"Atomic Habits": (u"詹姆斯·克利爾",),
    u"Ego Depletion": (u"羅伊·鮑邁斯特（Roy Baumeister）",),
    u"The Buddhist Monastic Code": (u"坦尼沙羅尊者（Thanissaro Bhikkhu）",),
    u"Broken Windows Theory": (u"喬治·凱林（George L. Kelling）", u"詹姆斯·威爾遜（James Q. Wilson）"),
}


def modern_section():
    ap = next((i for i, s in enumerate(BKL) if s.startswith(u"# 附錄")), len(BKL))
    body = BKL[:ap]

    def chap_of(i):
        for k in range(i, -1, -1):
            mm = re.match(u"^# 第([一二三四五六七八九十]+)章", body[k])
            if mm:
                return mm.group(1)
        return u"？"

    rows = []
    for key, person, title, who in MODERN:
        # 人名與書名之錨俱須於書中實見（不見即紅，不靜默略過）；合著者亦逐枚驗。
        for anchor in AUTHOR_ANCHORS[key]:
            assert any(anchor in s for s in body), u"作者錨查無：%s｜%s" % (key, anchor)
        if person is not None:
            assert any(person in s for s in body), u"人名錨查無：%s" % person
        if title is not None:
            hit = [i for i, s in enumerate(body) if title in s]
            assert hit, u"書名錨查無：%s" % title
            # 書名之形有三：《X（Latin）》・《X》（Latin）・「X」（Latin）（第 182 輪增末一式：
            # 「破窗效應」在書中是「理論名」而非書名，故以引號出之，抽取式舊只認書名號）
            m0 = (re.search(u"《([^》（]{2,16})》", title)
                  or re.search(u"[《「]?([^》」《「（]{2,16})（", title)
                  or re.search(u"「([^」]{2,16})」（", title))
            assert m0, u"書名無法抽取：%s" % title
            what = m0.group(1)
            loc = chap_of(hit[0])
        else:
            # 《原子習慣》唯見於對照圖之【作者：著作】式
            hit = [i for i, s in enumerate(body) if key in s]
            assert hit, u"原文名查無：%s" % key
            # 圖之【作者：著作】與原文名分居兩行（三欄對照圖），故須全段掃，不可只掃命中行
            what = None
            for s2 in body:
                for a, b in re.findall(u"【([^】：]{2,14})：([^】]{2,14})】", s2):
                    if a == who:
                        what = b
                        break
                if what:
                    break
            assert what, u"圖中查無【%s：…】" % who
            loc = chap_of(hit[0])
        rows.append((who, what, key, u"第%s章" % loc))
    out = [u"## 附·本書所稱現代著作之登記", u"",
           u"本節自正文實算：凡本書點名之現代學者與其著作、理論，登其作者、中文稱、原文名與見於何章，"
           u"以備檢索。**凡例既約「不引研究、不報數據」，此表但識所出，非引其數據為證**；"
           u"諸書之版本、年份與出版社未在本地覆核，故不標——不標者非漏，乃不以未查之目冒充已查。"
           u"書中凡涉此諸說者，一律以假說待之，其可取與否在能否指出一樁罪的作案條件。", u"",
           u"| 學者 | 中文稱 | 原文名 | 見於 |", u"| --- | --- | --- | --- |"]
    out += [u"| %s | %s | %s | %s |" % r for r in rows]
    out.append(u"")
    print(u"現代著作登記｜自正文實算 %d 條" % len(rows))
    assert len(rows) == len(MODERN), u"現代著作登記條數不符"
    return out


def chongzhi_section():
    """附·廣律初制重制對照——全由 `_work/chongzhi.py` 自語料算出，不手抄（第 180 輪）。"""
    import chongzhi as CZ
    rows, acct = CZ.table()
    out = [u"## 附·廣律初制重制對照（本地語料自算）", u"",
           u"律文之宣說常有兩層。第一層名**初制**：佛『集十句義乃至正法久住，欲說戒者當如是說』"
           u"雲雲，其文最嚴。行之未久，邊事生出——老病不能步者、遭賊須逃者、不知而誤犯者、"
           u"事出有因不得不夜出者——佛陀再下第二層宣說，名**重制**：『自今已去當如是說戒』"
           u"（律文亦有作『當如是結戒』者），其文或增開緣，或增主觀要件，或收其範圍。"
           u"凡例既約本書所引戒文『一律取該條「欲說戒者當如是說」之後所宣的原句』，"
           u"則書中所見者皆初制之形；此表即該口徑之反面帳，把已識別而可明確配對的%d組第二宣說全數列出，"
           u"使讀者不見表則已，見則知所出。自動配對未能涵蓋者，不以『全數』自稱。" % acct[u"總配對"],
           u"",
           u"**口徑三則**（配對之規矩，亦是本表之豁免，故如實記於此）：",
           u"一、同部始配：初制與重制須同為『若比丘』或同為『若比丘尼』，且兩者最長共段子"
           u"在六字以上——窗口若切過頭，會把鄰條之重制配給此條，此閘即其防。",
           u"二、字面全同者不列：那不是重制，是別處之重申。",
           u"三、篇與號取本書附錄甲乙兩部之歷條（同一法源），不另立第二套編號；"
           u"本地檔名標卷段（如『22-30』即第二十二至三十卷之檔），非大正藏之頁欄。",
           u"",
           u"**讀法一句**：重制未必皆寬。加『除時因緣』『不囑授』『先不被喚』『無病』者是其出口；"
           u"加『知』『非親里』者是其閾——前者免形式之拘，後者定主觀之責。"
           u"故『初制重制之別』之義不在寬嚴，而在**同一條文曾有兩宣**："
           u"只讀初制而不知有重制者，會把一時之嚴語視作久定之制，"
           u"於是有『比丘尼傍晚後出門即無餘地』一類誤讀（說詳第十五章案例四）。",
           u"",
           u"| 部 | 篇 | 號 | 初制（書中與附錄所引） | 重制（廣律後宣） | 本地檔 |",
           u"| --- | --- | --- | --- | --- | --- |"]
    for r in rows:
        out.append(u"| %s | %s | %s | 「**%s**」 | 「**%s**」 | %s |" % (
            r[0], r[1], r[2], inner_q(disp(r[3])), inner_q(disp(r[4])), r[5]))
    out += [u"",
            u"右列%d條，其中%d條之初制即書中所引之文（另%d條書中未引其初制，列此以備全數）。"
            u"本表由語料就地配對並補配算出，語料如有重制而此表未列，是表之病，非律之無文。"
            % (acct[u"總配對"], acct[u"書中引其初制"], acct[u"書中未引"]), u""]
    print(u"初制重制對照｜自算 %d 條（尼 %d・比 %d）・書中引其初制 %d・附錄定位中 %d" % (
        acct[u"總配對"], acct[u"尼"], acct[u"比"], acct[u"書中引其初制"], acct[u"附錄定位中"]))
    assert len(rows) >= 40, u"初制重制對照管轄 <40，尺啞非綠"
    assert acct[u"附錄定位中"] == acct[u"總配對"], u"有配對未能在附錄定位，號數不可印"
    assert acct[u"書中未引"] <= 2, u"書中未引之配對 >2，須先查是否配錯"
    return out


# 第 211 輪：新稿已移除附錄，rows／指針仍供各尺對勘，惟不產生附錄本文。
HAS_APX = any(s.startswith(u'# 附錄') for s in BKL)
if HAS_APX:
    md += modern_section()
    md += hlregister.section(HP.SRC)
    md += chongzhi_section()
    # 終筆（第 89 輪・終審 A3）：末條之下居中一行小字，收束兩部歷條。其數取 _TOT（＝_ja＋_ni），
    # 與扉頁之「合 %d 號」同一法源；樣式在 `_print/build_hulan.py` 之 p.apx-end。
    md += [u"", u"<p class=\"apx-end\">兩部戒本歷條%s號，登記畢。</p>" % num_cn(_TOT), u""]
    print(u"附錄終筆：兩部戒本歷條%s號（_TOT=%d）" % (num_cn(_TOT), _TOT))
    # ── 附・部派律典對勘專題（第 163 輪：自卷首第十一線抽出，屬文獻異文比對，不與檢索線混）──
    DUIJIAN = u'''\n## 部派律典對勘專題　四分與五分之鏡（原卷首第十一線，今抽入附錄）

    【化地部鏡像】散在各章，是一面一面隨文而立的鏡；這一線把它們收成一張索引：同一個題目，本律怎麼寫，化地部怎麼寫。兩典是異部異譯，不是正誤之別——並讀之益，在於看清哪些地方是戒律非說不可的硬核，哪些地方只是某一部派落筆時多寫的一筆。下表依書中次序，取差異最清楚者；其餘各章之鏡，各隨文自見。另有【五部多棱鏡】四面，一面並列數部，其索引列於本專題之末。

    | 書中位置 | 《五分律》 | 兩典之差 |
    | --- | --- | --- |
    | 第五章案例一 | 卷第二十八·波羅夷羯磨 | 兩典俱立此羯磨，名異而制同：化地部作「波羅夷羯磨」，本律作「波羅夷戒」 |
    | 第五章案例三 | 卷第二·似人與人 | 本律只言「人」；化地部以四十九日為界，未滿名「似人」 |
    | 第五章案例四 | 卷第二·五賊之最 | 兩典同以妄語為「最大賊」；化地部把它排進五賊之末而論罪最上 |
    | 第六章案例五 | 卷第二十五·反教調象 | 本律不記此本生；化地部以七日反教調象，示奪權者借用正統之技術 |
    | 第七章案例十七 | 卷第五·四種含消藥 | 本律七日藥五種，化地部四種——少一生酥，名相之差先於教義之差 |
    | 第八章案例十 | 卷第二十七·澤枯羹 | 本律不記此段；化地部以酥、油、澤枯三等分席，座位即組織圖 |
    | 第十一章案例十三 | 卷第十七·身與人的兩道門檻 | 本律無明文；化地部量身分四等、量人以七日試看 |
    | 第十二章案例一 | 卷第二十·九種得施 | 本律只給原則；化地部析為界、要、限、僧、現前、安居、二部、教、人九門 |
    | 第十二章案例十 | 卷第二十·孝養父母 | 本律六十卷無此明文；化地部以「重罪」把孝養納入僧制 |
    | 第十五章案例六 | 卷第二十九·廁坑一肘 | 本律管生草與看牆外；化地部管到土木規格——深不過一肘、口須小 |

    **他部之一瞥。** 此十題皆取五分與本律可對者而列。他部四典，同詞而異指者多——十誦「得施」見於「行道中得施羊毛」之文，「五賊」則指賊家等五不應行處——故不強配。可先記一事：四波羅夷之目與「不共住」之罰，五部俱有；而多羅樹頭斷則不復生之喻，五部亦俱見：四分、五分繫於波羅夷之釋，十誦繫於四墮法之說，根有直以之釋「波羅市迦」之名，僧祇則以喻五無間罪。同一喻而五處安放不同——**共者在意，不共者在位。**

    **五部多棱鏡四面。** 鏡以一對一，面則一面並列數部，同題而校其異：五錢（第五章案例二·盜戒的死線）、人之始（第五章案例三·人從何時算起）、四藥（第七章案例十七·藥之四限）、屏處（第八章案例九·私密的界定）。四面共引他部五典（根有於四藥一面仍俟考），其引文各與本部語料逐字對過，其卷次俱由卷別索引自該部本文反查而得；卷次不可核之部（四分·巴利）於面內不標卷次。

    **現代維度**：比較兩套制度，先分清「硬核」與「筆法」。硬核是兩個傳統都不敢不寫的（妄語為大賊、斷頭不可回）；筆法是某一方多寫的一筆（四十九日、一肘、七日試看）。比較研究最常見的錯，是把筆法當硬核，再拿異文去斷正邪。\n'''
    def mirror_index():
        """【化地部鏡像】之索引，自正文實算（第 169 輪）。
           病源：此表原為第十一線時代之手抄十列，其後諸章新立之鏡皆不入表，
           正文 23 面而索引只 10——宣稱「收成一張索引」而漏其半。
           今逐面掃標記，章案由所在標題實算，卷次取該面本文之「卷第N」；
           舊有之「兩典之差」按題名自舊表承接（題名不在書中者即棄，不留幽靈），
           新面之差取其本文首句（逐字取自書，不新撰）。"""
        old = {}
        for _s in DUIJIAN.split(u"\n"):
            _c = [x.strip() for x in _s.strip().strip(u"|").split(u"|")]
            if len(_c) == 3 and u"·" in _c[1] and not _c[1].startswith(u"《五分律》卷次"):
                old[_c[1].split(u"·")[-1]] = _c[2]
        ch = sec = case = None
        out = []
        for _s in BKL:
            _m = re.match(u"^# 第([一二三四五六七八九十]+)章", _s)
            if _m:
                ch, sec, case = _m.group(1), None, None
            _m = re.match(u"^### ([一二三四五六七八九十]+)、", _s)
            if _m:
                sec, case = _m.group(1), None
            _m = re.match(u"^#### (案例[一二三四五六七八九十]+)", _s)
            if _m:
                case = _m.group(1)
            if u"【化地部鏡像·" not in _s or ch is None:
                continue
            t = re.search(u"【化地部鏡像·([^】]+)】", _s).group(1)
            body = _s.split(u"】", 1)[1].strip().strip(u"*").strip()
            mv = re.search(u"卷第[一二三四五六七八九十百]+", body)
            loc = u"第%s章%s" % (ch, case or (u"第%s節" % sec if sec else u""))
            if t in old:
                diff = old[t]
            else:
                diff = re.split(u"[。：]", body)[0].strip()
                if len(diff) > 46:
                    diff = diff[:46] + u"…"
            out.append((loc, u"%s·%s" % (mv.group(0) if mv else u"卷次未標", t), diff))
        return out


    MI = mirror_index()
    _dj = DUIJIAN.split(u"\n")
    _a = next(i for i, s in enumerate(_dj) if s.startswith(u"| 書中位置"))
    _b = _a
    while _b < len(_dj) and _dj[_b].startswith(u"|"):
        _b += 1
    _dj[_a:_b] = ([u"| 書中位置 | 《五分律》 | 兩典之差 |", u"| --- | --- | --- |"]
                  + [u"| %s | %s | %s |" % r for r in MI])
    DUIJIAN = u"\n".join(_dj)
    DUIJIAN = DUIJIAN.replace(u"下表依書中次序，取差異最清楚者；其餘各章之鏡，各隨文自見。",
                              u"下表依書中次序，盡列書中諸鏡，凡%d面，各標其所在之章案與《五分律》卷次。" % len(MI))
    DUIJIAN = DUIJIAN.replace(u"此十題皆取五分與本律可對者而列。",
                              u"此%d題皆取五分與本律可對者而列。" % len(MI))
    print(u"化地部鏡像索引｜自正文實算 %d 面（舊表手抄 10 列）" % len(MI))
    assert len(MI) >= 20, u"鏡像索引面數異常，疑掃描失效"
    md += DUIJIAN.split(u"\n") + [u""]
txt = u"\r\n".join(md) + u"\r\n"
OUT = os.path.join(ROOT, u"_work", u"appendix_jieben.md")
if u"--go" in sys.argv:
    io.open(OUT, "w", encoding="utf-8", newline=u"").write(txt)
    print(u"已出附錄草稿：%s｜%d 行｜%d 條戒文" % (OUT, len(md), sum(len(r[5]) for r in rows) + 7))
else:
    print(u"（覆核模式，未寫檔；加 --go 即寫 _work/appendix_jieben.md）")
