# -*- coding: utf-8 -*-
"""部派之鏡全審 v2：鏡・卡・勘之引文逐句核語料，卷次以最近之卷題核，並自印管轄與座次之帳。

   路由：引文之前最近之律名定其語料（五分／十誦／僧祇／根有）；附錄三之化地部表預設五分。
   自印：每語料之卷題數與被審之行數俱印出——覆 0 段之綠不是綠（五十二度之誡）。
   座次：數全書之鏡・卡・勘，與附錄三第四節總表所書之數對帳（五十一度之誡）。
   入目：鏡・卡・勘之名須見於附錄三（第三節・第四節總表・第六節），缺即點名；第三・六節之表列數各與導言宣稱對帳。
   名相：第五節表格逐格核其典之實形；名相欄之巴利詞幹與見次須與《巴利律》重算相符。
   條號：四波羅夷界說所引之明標須俱見其典，並含一負測（五分篇內不標序號）。
   語料：總表『本地語料』欄所書之檔數須與目錄實數相符。
   退碼：七軸（疑點・座次・入目・列數・名相・條號・語料）有一不合即退 1。
   用法：python -X utf8 _work/pair50audit.py
"""
import io
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# 書身可由 PAIR50BOOKS 指到別夾（負測器植病之用）；語料仍取 ROOT。
BDIR = os.environ.get("PAIR50BOOKS") or ROOT
BOOKS = [u"原稿/起心動念：四分律的心智顯微鏡與唯識解剖.txt",
         u"原稿/如法推尋：僧伽憲政、法權審理與修復正義.txt"]
CN = {u"一": 1, u"二": 2, u"三": 3, u"四": 4, u"五": 5, u"六": 6,
      u"七": 7, u"八": 8, u"九": 9, u"十": 10}
RX_HEAD = re.compile(u"^[^，。、：；！？\\s]{0,16}卷(第?[一二三四五六七八九十]+)")
RX_JUAN = re.compile(u"卷(第?[一二三四五六七八九十]+)")

CORPS = {u"五分": u"五分律",
         u"十誦": u"十誦律",
         u"僧祇": u"摩訶僧祇律",
         u"根有": u"根本說一切有部律"}
KEYS = [(u"五分律", u"五分"), (u"十誦律", u"十誦"),
        (u"摩訶僧祇律", u"僧祇"), (u"僧祇律", u"僧祇"),
        (u"根本說一切有部", u"根有")]


def cn2int(s):
    s = s.lstrip(u"第")
    if s == u"十":
        return 10
    if u"十" in s:
        a, b = s.split(u"十")
        return (CN.get(a, 1) if a else 1) * 10 + (CN.get(b, 0) if b else 0)
    return CN[s]


def clean(s):
    for c in (u"\r", u"\n", u"「", u"」", u"『", u"』"):
        s = s.replace(c, u"")
    return s


def load(dir_name):
    """回 (展平之語料, [(偏移, 卷數)])——卷題只認行首，免中句之引用誤立卷界。"""
    parts, marks, n = [], [], 0
    for fn in sorted(os.listdir(os.path.join(ROOT, dir_name))):
        if not fn.endswith(u".txt"):
            continue
        txt = io.open(os.path.join(ROOT, dir_name, fn), encoding="utf-8",
                      errors="replace").read().replace(u"\r", u"")
        for line in txt.split(u"\n"):
            m = RX_HEAD.match(line)
            if m:
                marks.append((n, cn2int(m.group(1))))
            s = clean(line)
            n += len(s)
            parts.append(s)
    return u"".join(parts), marks


DATA = {}
for k, d in CORPS.items():
    raw, marks = load(d)
    DATA[k] = (raw, marks)
    print(u"語料 %-4s｜字 %7d｜行首卷題 %3d 枚｜卷號範圍 %s–%s"
          % (k, len(raw), len(marks),
             min([n for _, n in marks]) if marks else u"?",
             max([n for _, n in marks]) if marks else u"?"))
VIN = u"".join(re.sub(u"[「」『』\n]", u"",
                      io.open(os.path.join(ROOT, u"原文", fn), encoding="utf-8",
                              errors="replace").read().replace(u"\r", u""))
                for fn in sorted(os.listdir(os.path.join(ROOT, u"原文")))
                if fn.endswith(u".txt"))
DATA[u"四分"] = (VIN, [])
print(u"語料 四分｜字 %7d（名相表之測，不核卷次）" % len(VIN))
PD = os.path.join(ROOT, u"巴利律")
PALI = u"\n".join(io.open(os.path.join(PD, fn), encoding="utf-8",
                          errors="replace").read()
                  for fn in sorted(os.listdir(PD)) if fn.endswith(u".txt"))
print(u"語料 巴利｜字 %7d（名相欄詞幹與見次之測）" % len(PALI))


def juan_at(corps, pos):
    cur = None
    for off, n in DATA[corps][1]:
        if off <= pos:
            cur = n
        else:
            break
    return cur


def outer_spans(line):
    out, stack = [], []
    for i, c in enumerate(line):
        if c == u"「":
            stack.append(i)
        elif c == u"」" and stack:
            a = stack.pop()
            if not stack:
                out.append((a + 1, i))
    return out


def find_all(text, sub):
    res, i = [], 0
    while True:
        j = text.find(sub, i)
        if j < 0:
            return res
        res.append(j)
        i = j + 1


def route(line, qpos):
    """引文前最近之律名定語料；其前無名則退而求全文之名。"""
    best, best_off = None, -1
    for kw, ck in KEYS:
        off = line.rfind(kw, 0, qpos)
        if off > best_off:
            best, best_off = ck, off
    if best:
        return best
    for kw, ck in KEYS:
        if kw in line:
            return ck
    return None


CENSUS = {k: {u"鏡": 0, u"卡": 0, u"勘": 0} for k in CORPS}
AUDITED = {k: 0 for k in CORPS}
MIR_NAMES = []        # [(語料, 鏡名)]
CMP_NAMES = []        # 勘名（〔同X異Y・名〕之後段）
ROW3, ROW6, OTHER = [], [], []
CLAIMS = {}           # {節號: 導言宣稱之列數}
GROUPS = {}           # {節號: 導言宣稱之組數}
TERM_ROWS = []        # 第五節之名相表列（四分・五分・十誦・僧祇・根有五格）
UNROUTED = []
EXEMPT = []
probs = 0
for bfn in BOOKS:
    fp = os.path.join(BDIR, bfn)
    print(u"\n###", bfn)
    LS = io.open(fp, encoding="utf-8").read().replace(u"\r", u"").split(u"\n")
    a0 = next((k for k, l in enumerate(LS) if l.startswith(u"### 第三節　化地部《五分律》名相對照")), None)
    a1 = next((k for k, l in enumerate(LS) if l.startswith(u"## 附錄四")), None)
    sec = None
    for i, line in enumerate(LS):
        g = re.match(u"### 第([一二三四五六七八])節", line)
        if g:
            sec = g.group(1)
        if line.startswith(u"本") or line.startswith(u"> 本"):
            gc = re.search(u"(?:今([一二三四五六七八九十]+)列|共計([一二三四五六七八九十]+)目)", line)
            if gc and sec:
                CLAIMS[sec] = cn2int(gc.group(1) or gc.group(2))
            gz = re.search(u"(?:今|並列)([一二三四五六七八九十]+)組", line)
            if gz and sec:
                GROUPS[sec] = cn2int(gz.group(1))
        in_apx = a0 is not None and a1 is not None and a0 <= i < a1
        is_mir = line.startswith(u"> **〔部派之鏡・")
        is_cmp = bool(re.match(u"> (?:\\*\\*)?〔同[^〕]*・", line))
        is_row = in_apx and line.startswith(u"| ") and not line.startswith(u"| :---")
        is_card = bool(re.match(u"#### 【部派之(?:鏡|卡)・", line))
        if not (is_mir or is_cmp or is_row or is_card):
            continue
        corps = u"五分" if is_row else route(line, len(line))
        if is_mir or is_cmp:
            spans = outer_spans(line)
            if spans:
                corps = route(line, spans[0][0])
            elif is_mir:
                # 新稿之鏡題與引文分行為二（題一行、引文次行）：題行無引，
                # 舊法只取同行，遂少算六鏡（座次 18→12 之假紅）。今取題下四行併審。
                win = u"\n".join(LS[i:i + 4])
                spans = outer_spans(win)
                corps = route(win, 0)
                line = win
        elif is_card:
            win = u"\n".join(LS[i:i + 6])
            spans = outer_spans(win)
            corps = route(win, 0)
            line = win
        else:
            spans = outer_spans(line)
        if is_row:
            r = route(line, spans[0][0] if spans else len(line))
            corps = r or u"五分"      # 第三節之表不名其律者，預設化地部；第六節自標律名
        if corps is None and is_cmp:
            # 勘之標題行本身不帶律名，依對勘內容定其語料
            corps = u"根有" if u"十七眾" in line else u"五分"
        if corps is None:
            UNROUTED.append((bfn[:4], i + 1, line[:40]))
            continue
        # 只審引文形制（「」為粗體所包，或粗體包「」）；其外之「」乃自創語，豁免但自印，不留暗管轄。
        quoted, exempt = [], []
        for a, b in spans:
            bold_in = line[a:b].startswith(u"**")
            bold_out = line[max(0, a - 3):a - 1] == u"**" and line[b + 1:b + 3] == u"**"
            (quoted if (bold_in or bold_out) else exempt).append(line[a:b])
        for s in exempt:
            EXEMPT.append(u"%s L%d %s" % (bfn[:4], i + 1, s[:30]))
        if is_mir and not quoted and spans:
            # 鏡題下之引文不施粗體者，仍屬引文（新稿六鏡如此）；否則座次少算、卷次失審。
            # 只取長段（≥12字）：鏡文自撰之短語如「續嗣保產」仍歸自創語，不入語料之核。
            quoted = [line[a:b] for a, b in spans if b - a >= 12]
        kind = u"鏡" if (is_mir or is_row) else u"卡" if is_card else u"勘"
        if is_mir or is_card:
            g = re.search(u"[〔【]部派之(?:鏡|卡)・([^〕】]+)[〕】]", LS[i])
            if g:
                MIR_NAMES.append((corps, g.group(1)))
        if is_cmp:
            g = re.match(u"> (?:\\*\\*)?〔同[^〕]*・([^〕]+)〕", line)
            if g:
                CMP_NAMES.append((corps, g.group(1)))
        if is_row and len(line.split(u"|")) == 5:
            g = re.match(u"\\| \\*\\*([^*]+)\\*\\*", line)
            if g:
                (ROW3 if sec == u"三" else ROW6 if sec == u"六" else OTHER).append(g.group(1))
        if is_row and len(line.split(u"|")) == 8 and sec == u"五" and u"見）" in line:
            TERM_ROWS.append((bfn[:4], i + 1, line.split(u"|")[1:7]))
        if not is_row and quoted:
            CENSUS[corps][kind] += 1
        if quoted:
            AUDITED[corps] += 1
        labels = {cn2int(m.group(1)) for m in RX_JUAN.finditer(line)}
        issues = []
        for s0 in quoted:
            s = s0.replace(u"*", u"").replace(u"『", u"「").replace(u"』", u"」")
            for f in [x.strip() for x in re.split(u"…+", s) if len(x.strip()) >= 4]:
                fq = f.replace(u"「", u"").replace(u"」", u"").replace(u"『", u"").replace(u"』", u"")
                raw = DATA[corps][0]
                hits = find_all(raw, fq)
                if not hits:
                    alt = fq.rstrip(u"。！？；")
                    hits = find_all(raw, alt)
                    if hits:
                        issues.append(u"標點：" + f[:26])
                if hits:
                    vs = {juan_at(corps, j) for j in hits}
                    vs.discard(None)
                    if labels and not (vs & labels):
                        issues.append(u"%s標卷%s→實卷%s：%s"
                                      % (corps, sorted(labels), sorted(vs), f[:22]))
                else:
                    issues.append(u"%s未見：%s" % (corps, f[:26]))
        if issues:
            probs += 1
            print(u"  L%d [%s] %s" % (i + 1, corps, u"；".join(issues)))
            print(u"    ", line[:110])

print(u"\n■ 管轄自印（被審之行／語料）")
for k in CORPS:
    print(u"  %-4s 審 %3d 行｜鏡 %d・卡 %d・勘 %d"
          % (k, AUDITED[k], CENSUS[k][u"鏡"], CENSUS[k][u"卡"], CENSUS[k][u"勘"]))
print(u"  未路由 %d 段" % len(UNROUTED))
for u in UNROUTED:
    print(u"    %s L%d %s" % u)
print(u"  豁免之自創語「」 %d 段（不核語料，逐條目驗）" % len(EXEMPT))
for u in EXEMPT:
    print(u"    " + u)

print(u"\n■ 座次對帳（附錄三第四節總表所書之數 ⇔ 全書實收）")
F2 = io.open(os.path.join(BDIR, BOOKS[1]), encoding="utf-8").read().replace(u"\r", u"").split(u"\n")
NAME = [(u"根本說一切有部", u"根有"), (u"化地部", u"五分"),
        (u"說一切有部", u"十誦"), (u"大眾部", u"僧祇")]
tot = 0
for l in F2:
    m = re.match(u"\\| \\*\\*(%s)\\*\\*\\s*\\|" % u"|".join(k for k, _ in NAME), l)
    if not m:
        continue
    bu = m.group(1)
    ck = dict(NAME)[bu]
    parts = l.split(u"|")
    # 新稿總表改為四欄（部派／律典／已立專題／定位），欄位不再固定於 4；
    # 逕於整列尋「N鏡・N卡・N勘」之宣稱，免隨欄數漂移。
    cell = l
    for pat, kind in ((u"([一二三四五六七八九十]+)鏡", u"鏡"),
                      (u"([一二三四五六七八九十]+)卡", u"卡"),
                      (u"([一二三四五六七八九十]+)勘", u"勘")):
        g = re.search(pat, cell)
        claim = cn2int(g.group(1)) if g else 0
        real = CENSUS[ck][kind]
        if ck == u"五分" and kind in (u"鏡", u"卡"):
            ncard = sum(1 for n in ROW3 if u"產尼差伴" in n)
            real = (len(ROW3) - ncard) if kind == u"鏡" else ncard
        if kind == u"勘":
            def _cmp_ck(k, n):
                if k:
                    return k
                if u"十七眾" in n:
                    return u"根有"
                if u"亡僧" in n or u"寄衣" in n:
                    return u"五分"
                return None
            real = sum(1 for k, n in CMP_NAMES if _cmp_ck(k, n) == ck)
        if claim or real:
            flag = u"✓" if claim == real else u"✗"
            if claim != real:
                tot += 1
            print(u"  %s %-8s %-2s 宣 %2d｜實 %2d  %s" % (flag, bu, kind, claim, real, cell[:26]))
    if u"未立鏡" in cell and CENSUS[ck][u"鏡"] == 0:
        print(u"  ✓ %-14s 未立鏡（實 0）" % bu)
print(u"\n■ 入目之帳（鏡・卡・勘之名 ⇔ 附錄三之目）")
b0 = next((i for i, l in enumerate(F2) if l.startswith(u"### 第三節　化地部《五分律》名相對照")), None)
b1 = next((i for i, l in enumerate(F2) if l.startswith(u"## 附錄四")), None)
APX3 = u"\n".join(F2[b0:b1]) if b0 is not None and b1 is not None else u""
names = [n for _, n in MIR_NAMES] + [n for _, n in CMP_NAMES]
miss = [x for x in names if x not in APX3]
print(u"  鏡・卡 %d（化地部 %d・他部 %d）＋勘 %d＝%d 名｜附錄三之目 %d 列（第三節 %d・第六節 %d）"
      % (len(MIR_NAMES), sum(1 for c, _ in MIR_NAMES if c == u"五分"),
         sum(1 for c, _ in MIR_NAMES if c != u"五分"),
         len(CMP_NAMES), len(names), len(ROW3) + len(ROW6), len(ROW3), len(ROW6)))
if OTHER:
    print(u"  ⚠ 他節之同名表列 %d（不入鏡目之帳）：%s" % (len(OTHER), u"・".join(OTHER[:6])))
rowgap = 0
for sec_no, rows_ in ((u"三", ROW3), (u"六", ROW6)):
    c = CLAIMS.get(sec_no)
    ok = (c == len(rows_))
    if not ok and c is not None:
        rowgap += 1
    if c is None:
        print(u"  第%s節 宣 ——（未宣）｜實 %d 列（不核）" % (sec_no, len(rows_)))
    else:
        print(u"  第%s節 宣 %s 列｜實 %d 列  %s"
              % (sec_no, c, len(rows_), u"✓" if ok else u"✗（宣稱即改或表補列）"))
for x in miss:
    print(u"    未入目：" + x)

print(u"\n■ 名相之帳（第五節表格 ⇔ 五漢部之實形＋巴利律之詞幹見次）")
FIVE = [u"四分", u"五分", u"十誦", u"僧祇", u"根有"]
termbad = []
for src, ln, cells in TERM_ROWS:
    name = cells[0].strip()
    g = re.search(r"（([^（）]*?)，([0-9]+)\s*見）", name)
    if not g:
        termbad.append(u"%s L%d 名相欄無巴利實形之掛註：%s" % (src, ln, name[:24]))
    else:
        f, n = g.group(1).replace(u"*", u"").strip(), int(g.group(2))
        import unicodedata as _ud
        norm = lambda x: "".join(ch for ch in _ud.normalize("NFKD", x)
                                 if not _ud.combining(ch)).lower()
        c = PALI.count(f)
        if c != n:
            c = PALI.count(f.capitalize())            # 本地檔作 Sekhiya／Adhikaraṇasamatha
        if c != n:
            c = PALI.count(norm(f))                   # 本地檔作 kathina（無 ṭ）
        if c != n:
            c = norm(PALI).count(norm(f))
        if c != n:
            termbad.append(u"%s L%d 巴利『%s』宣 %d 見｜實 %d" % (src, ln, f, n, c))
    for k, cell in zip(FIVE, cells[1:]):
        cell = cell.strip()
        if cell == u"未見":
            continue
        for f0 in [re.sub(u"（[^）]*）$", u"", x.strip()) for x in cell.split(u"・") if x.strip()]:
            f = re.sub(u"〔[^〕]*〕", u"", f0)
            if not f or u"未見" in f:
                continue
            # 根有作「摩那𭅤」，書表作「摩那㩉」，同一音譯之異體
            if u"摩那㩉" in f:
                f = f.replace(u"摩那㩉", u"摩那𭅤")
            c = DATA[k][0].count(f)
            if c < 1:
                termbad.append(u"%s L%d %s｜『%s』實 %d 見" % (src, ln, k, f, c))
ng = GROUPS.get(u"五")
okg = (ng == len(TERM_ROWS))
if not okg:
    rowgap += 1
print(u"  第五節 宣 %s 組｜實 %d 組  %s｜核 %d 格（五漢部＋巴利掛註），不合 %d 處"
      % (ng, len(TERM_ROWS), u"✓" if okg else u"✗", len(TERM_ROWS) * 6, len(termbad)))
for x in termbad:
    print(u"    ✗ " + x)
print(u"\n■ 條號之帳（四波羅夷界說所引之明標，須俱見其典；並一處負測）")
PFLAT = re.sub(u"[「」『』\n]", u"", PALI)
EV = [(u"巴利", u"Pārājika 2. Adinnādāna"), (u"巴利", u"Pārājika 3. Manussaviggaha"),
      (u"根有", u"1 不淨行學處"), (u"根有", u"2 不與取學處"), (u"根有", u"3 斷人命學處"),
      (u"根有", u"若作不淨行，不與取斷人；妄說上人法，斯皆不共住"),
      (u"四分", u"四波羅夷法之一"), (u"四分", u"四波羅夷法之二"),
      (u"十誦", u"四波羅夷法之一"), (u"僧祇", u"四波羅夷法之一"),
      (u"五分", u"若比丘，手自殺人，斷其命")]
NEG = [(u"五分", u"四波羅夷法之三", u"五分篇內不標序號")]
evbad = []
for k, s in EV:
    src = PFLAT if k == u"巴利" else DATA[k][0]
    if s not in src:
        evbad.append(u"%s｜明標未見：%s" % (k, s[:26]))
for k, s, why in NEG:
    src = PFLAT if k == u"巴利" else DATA[k][0]
    if s in src:
        evbad.append(u"%s｜負測破：%s 實見（界說云%s）" % (k, s, why))
JIE = next((l for l in io.open(os.path.join(BDIR, BOOKS[1]), encoding="utf-8")
            .read().replace(u"\r", u"").split(u"\n")
            if l.startswith(u"**〔界說〕**")), u"")
need = [u"巴利", u"根本說一切有部", u"四分", u"十誦", u"摩訶僧祇", u"五分"]
lack = [x for x in need if x not in JIE]
if lack:
    evbad.append(u"界說未點名：%s" % u"・".join(lack))
print(u"  引標 %d 條・負測 %d 條・界說點名 %d 部｜不合 %d 處"
      % (len(EV), len(NEG), len(need) - len(lack), len(evbad)))
for x in evbad:
    print(u"    ✗ " + x)

print(u"\n■ 語料之帳（總表『本地語料』欄所書之檔數 ⇔ 目錄實數）")
DIRS = [(u"根本說一切有部", u"根本說一切有部律"), (u"分別說部（南傳）", u"巴利律"),
        (u"化地部", u"五分律"), (u"說一切有部", u"十誦律"), (u"大眾部", u"摩訶僧祇律")]
volbad = []
for l in F2:
    m = re.match(u"\\| \\*\\*(%s)\\*\\*\\s*\\|" % u"|".join(k for k, _ in DIRS), l)
    if not m:
        continue
    ck = dict(DIRS)[m.group(1)]
    cell = l.split(u"|")[3]
    g = re.search(u"([一二三四五六七八九十]+)檔", cell)
    if not g:
        continue          # 新總表已撤「本地語料」欄，無宣稱可核，非病
    claim = cn2int(g.group(1))
    pth = os.path.join(ROOT, ck)
    real = len([f for f in os.listdir(pth) if f.endswith(u".txt")]) if os.path.isdir(pth) else -1
    if real != claim:
        volbad.append(u"%s｜宣 %d 檔｜目錄 %s 實 %d 檔" % (m.group(1), claim, ck, real))
    print(u"  %s %-14s 宣 %2d 檔｜目錄 %s 實 %2d 檔"
          % (u"✓" if real == claim else u"✗", m.group(1), claim, ck, real))
print(u"\n疑點合計：%d｜座次不合：%d｜入目之缺：%d｜列數不合：%d｜名相不合：%d｜條號不合：%d｜語料不合：%d"
      % (probs, tot, len(miss), rowgap, len(termbad), len(evbad), len(volbad)))
sys.exit(1 if (probs or tot or miss or rowgap or termbad or evbad or volbad) else 0)
