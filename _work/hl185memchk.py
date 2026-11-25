# -*- coding: utf-8 -*-
"""第 185 輪・帳文之事實覆核（唯讀）：帳文自身亦是產物，其行號與計數亦是宣稱，須立尺。

十軸：
  甲・今產物之實量（位元組／行／sha／章／案／附錄／印面段落）
  乙・刀前（備份）與刀後（今）之對照，六行逐行點名
  丙・語料計數（偽形須 0，實形須有；俱以 _tk.norm 之口徑計，非憑記憶）
  丁・歸屬之判（引文存在不足以證其屬何戒，須取語料前窗）
  戊・書內自證（罪級宣告・細判・異譯按語・定義二見・高床之落點）
  己・尺之管轄（WATCH 殭尺之治：兩字典無 WATCH 屬性，七盯形字不在 MAP）
  庚・七張驗收單俱綠且目數對合（子進程實跑，非讀舊輸出）
  辛・自跑跑批之紅名單＋產物同齡自證＋積輪由帳內輪條實算
  壬・待推筆數（git 實算）
  癸・帳文之數與今量對合（帳若已入，逐條點名；未入則印「待入帳」）
用法：python -X utf8 _work/hl185memchk.py
"""
import hashlib
import io
import os
import re
import subprocess
import sys

_R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
for _p in (_R, os.path.join(_R, u"_work")):
    if _p not in sys.path:
        sys.path.insert(0, _p)
import hulan_path as HP
import hlpara
import corpslice as CS
import _tk
import _simpmap
import _simpdict
import pairsimp

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
NL = chr(13) + chr(10)
LF = chr(10)
OK, BAD = [], []


def chk(tag, cond, detail=u""):
    (OK if cond else BAD).append(tag)
    print(u"  %s %s｜%s" % (u"✓" if cond else u"✗", tag, detail))


def cnt(needle):
    nq = _tk.norm(needle)
    return sum(nrm.count(nq) for _f, _t, nrm, _m in CS.FILES) if nq else 0


def where(needle):
    nq = _tk.norm(needle)
    return [(f, nrm.count(nq)) for f, _t, nrm, _m in CS.FILES if nq and nrm.count(nq)]


def prevwin(needle, before=340):
    nq = _tk.norm(needle)
    for f, txt, nrm, mp in CS.FILES:
        i = nrm.find(nq)
        if i >= 0:
            a = mp[i]
            return f, txt[max(0, a - before):a]
    return None, None


def rawspan(nd):
    """回（檔名，needle 於原檔之實跨度）——跨度內含標點即證其為跨句／跨詞偶合。"""
    nq = _tk.norm(nd)
    for f, txt, nrm, mp in CS.FILES:
        i = nrm.find(nq)
        if i >= 0:
            return f, txt[mp[i]:mp[i + len(nq) - 1] + 1]
    return None, None


# 底本之異譯兩形俱須入口徑（本書 L3161 按語已記：式叉迦羅尼／尸叉罽賴尼）。
# 四十一・四十二兩戒之結戒句實作「尸叉罽賴尼」，只認一形即取錯戒名。
JIEMING_RE = u"當如是說：([^，。]{2,24})，(?:式叉迦羅尼|尸叉罽賴尼)"


def jieming(nd, before=1200):
    """取 needle 前窗中最近之戒名——歸屬由器算，非手填。"""
    f, w = prevwin(nd, before)
    if w is None:
        return f, None
    ms = re.findall(JIEMING_RE, w)
    return f, (ms[-1] if ms else None)


raw = io.open(HP.SRC, "rb").read()
T = raw.decode("utf-8")
L = T.split(NL)
SHA = hashlib.sha256(raw).hexdigest()
CHG = [2988, 3144, 3171, 3172, 3174, 3215]
MEM = os.path.join(os.path.expanduser(u"~"), u".qoder", u"projects",
                   u"C--Users-lionc-OneDrive-----------------", u"memory")
LP = os.path.join(MEM, u"project-hulan-book-cases.md")

print(u"== 甲・今產物之實量 ==")
apx = hlpara.apx_of(L)
cen = hlpara.census(L, apx)
ov = [(c, n) for c, n in cen if c > 320 and u"十一條如次" not in L[n - 1]]
NCASE = sum(1 for x in L if x.startswith(u"#### 案例"))
NCHAP = sum(1 for x in L if re.match(u"^# 第[一二三四五六七八九十]+章", x))
chk(u"位元組", len(raw) == 907372, u"%d B" % len(raw))
chk(u"行數", len(L) == 6848, u"%d 行" % len(L))
chk(u"sha", SHA[:12] == u"c270acf87f29", SHA[:16])
chk(u"章數", NCHAP == 21, u"%d 章" % NCHAP)
chk(u"案例數", NCASE == 129, u"%d 案" % NCASE)
chk(u"附錄起", apx + 1 == 6234, u"L%d・附錄 %d 行" % (apx + 1, len(L) - apx))
chk(u"印面段落", len(cen) == 2644, u"%d 段" % len(cen))
chk(u"逾320者0", not ov, u"最長 %d 字・豁免段 %d" % (max(c for c, _n in cen), len(cen) - len(ov) - sum(1 for c, _n in cen if c <= 320)))
chk(u"CRLF 自證", T.count(chr(13)) == T.count(LF) == len(L) - 1,
    u"CR %d・LF %d" % (T.count(chr(13)), T.count(LF)))

print(u"\n== 乙・刀前刀後之對照 ==")
BAK = HP.bakpath(u"r185a")
chk(u"備份在", os.path.isfile(BAK), os.path.basename(BAK))
braw = io.open(BAK, "rb").read()
bT = braw.decode("utf-8")
bL = bT.split(NL)
chk(u"刀前之量", len(braw) == 906981 and hashlib.sha256(braw).hexdigest()[:12] == u"674fc9d53fee",
    u"%d B・sha %s・%d 行" % (len(braw), hashlib.sha256(braw).hexdigest()[:12], len(bL)))
chk(u"行數不增損", len(bL) == len(L), u"%d → %d" % (len(bL), len(L)))
diff = [i + 1 for i in range(min(len(bL), len(L))) if bL[i] != L[i]]
chk(u"受改之行恰六", diff == CHG, u"%s" % diff)
chk(u"位元組差", len(raw) - len(braw) == 391, u"%+d B" % (len(raw) - len(braw)))
for n in CHG:
    a, b = bL[n - 1], L[n - 1]
    print(u"    L%d｜刀前 %d 字→刀後 %d 字（%+d）" % (n, len(a), len(b), len(b) - len(a)))
blk = hlpara.blocks(L, apx)
cd = dict((b, c) for c, b in cen)
for n in CHG:
    hit = [(a, b) for a, b in blk if a <= n - 1 < b]
    if hit:
        a, b = hit[0]
        print(u"    L%d ∈ 段 L%d〜L%d｜漢字 %d" % (n, a + 1, b, cd.get(a + 1, 0)))
    else:
        print(u"    L%d 不在印面段落（引框或列表）" % n)

print(u"\n== 丙・語料計數（_tk.norm 口徑・六十卷）==")
ZERO = [u"發露悔過", u"我犯可呵責法", u"無上甘露", u"輕慢心", u"云何愚癡人",
        u"甘露法", u"來為我說法", u"溢鉢捐棄", u"應當學", u"若鉢小"]
zbad = [(k, cnt(k)) for k in ZERO if cnt(k)]
for k in ZERO:
    print(u"    %-10s %d" % (k, cnt(k)))
chk(u"偽形十枚俱 0", not zbad, u"非 0 者 %s" % zbad)
# 「應當作」非 0：其 1 見乃涅槃犍度跋難陀語「是不應，當作是不應作是」之跨句偶合
# （_tk.norm 折標點所致），非眾學法戒文形。故不入 ZERO，另立偶合之判。
fY, spY = rawspan(u"應當作")
_fY2, wY = prevwin(u"應當作", 300)
chk(u"應當作 1 見乃跨句偶合", cnt(u"應當作") == 1 and u"，" in spY
    and u"跋難陀" in wY, u"%s｜原檔跨度『%s』（內含逗號）｜其緣乃跋難陀釋子涅槃時語"
    % (fY, spY))
chk(u"應當作非戒文形", u"式叉迦羅尼" not in wY and u"尸叉罽賴尼" not in wY,
    u"其窗無戒文標記")
chk(u"異譯兩形俱在底本", cnt(u"式叉迦羅尼") == 40 and cnt(u"尸叉罽賴尼") > 0,
    u"式叉迦羅尼 %d・尸叉罽賴尼 %d（L3161 按語所記）"
    % (cnt(u"式叉迦羅尼"), cnt(u"尸叉罽賴尼")))
REAL = [u"大德！我犯可呵法，所不應為，我今向大德悔過", u"為執杖不恭敬者說法",
        u"與不恭敬反抄衣人說法", u"呵責如上", u"云何汝等大摶飯食", u"口不容受",
        u"口不受", u"嚼乾餅及燋飯", u"或鉢小故食時棄飯", u"或時鉢小", u"噎而索水",
        u"式叉迦羅尼", u"設眾僧中問時亦復如是", u"受食溢鉢棄捐羹飯", u"如似猪狗",
        u"驢牛", u"牛驢", u"如上訶責六群比丘"]
rmiss = [k for k in REAL if cnt(k) == 0]
for k in REAL:
    print(u"    %-24s %d｜%s" % (k[:24], cnt(k), where(k)[:3]))
chk(u"實形十八枚俱有", not rmiss, u"查無 %s" % rmiss)
chk(u"甘露非 0 而無上甘露 0", cnt(u"甘露") > 0 and cnt(u"無上甘露") == 0,
    u"甘露 %d 見（俱他緣）" % cnt(u"甘露"))
chk(u"泥地唯塗地語", cnt(u"泥地") == 1, u"%s" % where(u"泥地"))

print(u"\n== 丁・歸屬之判（前窗為證，非只證存在）==")
f36, w36 = prevwin(u"如似猪狗、駱駝、驢牛、烏鳥食")
f37, w37 = prevwin(u"如似猪狗、駱駝、牛驢、烏鳥")
chk(u"驢牛屬大摶飯緣", u"大摶飯" in w36, u"%s｜前窗含『大摶飯』" % f36)
chk(u"牛驢屬大張口緣", u"大張口" in w37, u"%s｜前窗含『大張口』" % f37)
fz, wz = prevwin(u"云何嚼飯作聲食", 200)
chk(u"嚼飯作聲之嫌責乃比丘語", wz is not None and u"嫌責六群比丘言" in wz,
    u"%s｜前窗尾 %s" % (fz, (wz or u"")[-30:]))
f42, w42 = prevwin(u"嚼乾餅及燋飯", 2600)
chk(u"四十二緣佛呵責實作如上", w42 is not None and u"如上訶責六群比丘" in w42,
    u"故新文『或但記如上二字』有據")
KAI = [(u"或鉢小故食時棄飯", u"用意受食"), (u"或時鉢小", u"當平鉢受食"),
       (u"或時鉢小墮食案上", None), (u"噎而索水", u"不得含飯語"),
       (u"嚼乾餅及燋飯", u"嚼飯作聲")]
names = {}
for nd, key in KAI:
    f, jm = jieming(nd)
    names[nd] = jm
    if key is None:
        chk(u"開緣歸屬・%s" % nd, jm is not None and u"嚼飯作聲" not in jm,
            u"%s｜戒名『%s』（非四十二）" % (f, jm))
    else:
        chk(u"開緣歸屬・%s" % nd, jm is not None and key in jm,
            u"%s｜戒名『%s』" % (f, jm))
nbox = cnt(u"鉢小")
ouhe = [u"大鉢、小鉢", u"入小鉢。小鉢者"]
n_ou = sum(cnt(k) for k in ouhe)
chk(u"鉢小六見＝三偶合＋三真", nbox == 6 and n_ou == 3,
    u"鉢小 %d｜偶合形 %s 計 %d｜真開緣三（二十六・二十七・二十八）"
    % (nbox, u"／".join(ouhe), n_ou))
chk(u"三真開緣俱非四十二", all(names[k] and u"嚼飯作聲" not in names[k]
                              for k in (u"或鉢小故食時棄飯", u"或時鉢小",
                                        u"或時鉢小墮食案上")),
    u"%s" % [names[k] for k in (u"或鉢小故食時棄飯", u"或時鉢小", u"或時鉢小墮食案上")])

print(u"\n== 戊・書內自證 ==")


def ln(n):
    return L[n - 1]


chk(u"章首已宣告罪級", u"突吉羅" in ln(3019), u"L3019 %s" % ln(3019)[:70])
chk(u"細判三段式已載", u"突吉羅" in ln(3159), u"L3159 %s" % ln(3159)[:60])
chk(u"異譯按語已載", u"式叉迦羅尼" in ln(3161) or u"應當學" in ln(3161),
    u"L3161 %s" % ln(3161)[:70])
n_ding = sum(1 for x in L if u"口不容受" in x)
n_bu = [i + 1 for i, x in enumerate(L) if u"口不受" in x]
chk(u"定義二見俱口不容受", n_ding == 2, u"%d 行" % n_ding)
chk(u"口不受唯因緣語", n_bu == [3167], u"%s" % n_bu)
gc = [i + 1 for i, x in enumerate(L) if u"高床" in x]
chk(u"高床之落點", 3144 not in gc and len(gc) >= 1, u"%s" % gc)
chk(u"靶點欄未動", sum(1 for x in L if re.match(u"^\\s*(?:\\*\\s*)?\\*\\*【防禦靶點】", x))
    == sum(1 for x in bL if re.match(u"^\\s*(?:\\*\\s*)?\\*\\*【防禦靶點】", x)),
    u"刀前刀後俱 %d 欄" % sum(1 for x in L if re.match(u"^\\s*(?:\\*\\s*)?\\*\\*【防禦靶點】", x)))

print(u"\n== 己・尺之管轄（WATCH 殭尺之治）==")
chk(u"兩字典無 WATCH 屬性", getattr(_simpmap, u"WATCH", None) is None
    and getattr(_simpdict, u"WATCH", None) is None,
    u"_simpmap %s・_simpdict %s" % (getattr(_simpmap, u"WATCH", None),
                                    getattr(_simpdict, u"WATCH", None)))
M = set(_simpmap.MAP) | set(_simpdict.MAP)
W7 = set(u"后台干里面服沉")
chk(u"七盯形字不在 MAP", not (W7 & M), u"在 MAP 者 %s" % sorted(W7 & M))
WJ = W7 | set(pairsimp.WATCH)
chk(u"管轄八字", len(WJ) == 8, u"%s" % u"".join(sorted(WJ)))
for tag, chg, allow_n in ((u"verify184", [903, 2202, 2208, 2530, 2784, 2786, 3922, 4916], 6),
                          (u"verify185", CHG, 4)):
    hits = [(n, i, c) for n in chg for i, c in enumerate(ln(n)) if c in WJ]
    chk(u"%s 盯形命中" % tag, len(hits) == allow_n,
        u"管轄 %d 字・命中 %d：%s" % (len(WJ), len(hits), hits))
for tag, chg in ((u"verify184", [903, 2202, 2208, 2530, 2784, 2786, 3922, 4916]),
                 (u"verify185", CHG)):
    mh = [(n, c) for n in chg for c in ln(n) if c in M and c != u"猪"]
    chk(u"%s 簡形 MAP（猪豁免）" % tag, not mh, u"%s" % mh[:4])

print(u"\n== 庚・七張驗收單（子進程實跑）==")
TOT = 0
EXP = {u"verify172": 43, u"verify180": 25, u"verify181": 21, u"verify182": 24,
       u"verify183": 23, u"verify184": 32, u"verify185": 31}
for name, want in EXP.items():
    p = subprocess.run([sys.executable, u"-X", u"utf8",
                        os.path.join(_R, u"_work", name + u".py")],
                       capture_output=True, cwd=_R)
    out = p.stdout.decode("utf-8", "replace")
    m = re.findall(r"(\d+)\s*合[・‧]\s*(\d+)\s*不合", out)
    got, bad = (int(m[-1][0]), int(m[-1][1])) if m else (-1, -1)
    TOT += got
    chk(u"%s %d 目" % (name, want), p.returncode == 0 and got == want and bad == 0,
        u"rc %d・%d 合・%d 不合" % (p.returncode, got, bad))
chk(u"七單合計 199", TOT == 199, u"%d 目" % TOT)

print(u"\n== 辛・自跑跑批與積輪 ==")
bp = subprocess.run([sys.executable, u"-X", u"utf8",
                     os.path.join(_R, u"_work", u"hlbattery.py")],
                    capture_output=True, cwd=_R)
bout = bp.stdout.decode("utf-8", "replace")
chk(u"跑批程序可讀", bp.returncode in (0, 1) and u"護欄跑批" in bout,
    u"rc %d（紅名單非空時預期 1）｜尾 %s" % (bp.returncode, bout[-90:]))
m = re.search(u"正文檔未動：([0-9a-f]+)（(\\d+) bytes）", bout)
chk(u"跑批與今產物同齡", m is not None and m.group(1)[:12] == SHA[:12]
    and int(m.group(2)) == len(raw),
    u"跑批所記 %s／%s B｜今 %s／%d B" % (m.group(1)[:12] if m else u"—",
                                       m.group(2) if m else u"—", SHA[:12], len(raw)))
mred = re.search(u"不合格 \\[([^\\]]*)\\]", bout)
reds = sorted(x.strip().strip(u"'\"") for x in mred.group(1).split(u",")) if mred else []
chk(u"紅唯二", reds == [u"hlgrid", u"srccchk"], u"%s" % reds)
chk(u"尺數 32", u"32 尺" in bout, u"跑批自印")
pdfs = [os.path.join(_R, u"_print", f) for f in os.listdir(os.path.join(_R, u"_print"))
        if f.startswith(HP.PREFIX) and f.endswith(u".pdf")]
import datetime
bstamp = datetime.datetime.fromtimestamp(os.path.getmtime(HP.SRC))
pst = sorted(datetime.datetime.fromtimestamp(os.path.getmtime(p)) for p in pdfs)
chk(u"產物舊於正本", all(p < bstamp for p in pst),
    u"產 %s｜源 %s" % (u"／".join(p.strftime(u"%m-%d %H:%M") for p in pst),
                      bstamp.strftime(u"%m-%d %H:%M")))
led = io.open(LP, encoding="utf-8").read()
# 積輪之推導：取帳內末次「印面重建」之輪號為基準，數其後**有日期**之輪條。
# 帳中另有舊系之「第 244 輪附：…」無日期，不得入數（初版以 NNN>183 逕數遂誤計 3）。
BUILDS, DATED = [], []
for m in re.finditer(u"^## 第 (\\d+) 輪(.*)$", led, re.M):
    n, rest = int(m.group(1)), m.group(2)
    if rest.startswith(u"補・印面重建"):
        BUILDS.append(n)
    elif rest.startswith(u"（2026-"):
        DATED.append(n)
built = max(BUILDS) if BUILDS else 0
JILEI = sum(1 for n in DATED if n > built)
chk(u"積輪由輪條實算", bool(BUILDS) and JILEI == 2,
    u"末次重建第 %d 輪｜其後有日期之輪條 %s｜積輪 %d"
    % (built, sorted(n for n in DATED if n > built), JILEI))
chk(u"帳有 183 補重建一節", u"## 第 183 輪補・印面重建" in led, u"11-17 20:53–20:55")

print(u"\n== 壬・待推 ==")
g = subprocess.run([u"git", u"rev-list", u"--count", u"origin/main..HEAD"],
                   capture_output=True, cwd=_R)
NPUSH = int(g.stdout.decode().strip() or u"-1")
chk(u"待推筆數", NPUSH in (14, 16), u"%d 筆（入帳前 14・兩提交後 16）" % NPUSH)

print(u"\n== 癸・帳文之數對合 ==")
i185 = led.find(u"## 第 185 輪")
if i185 < 0:
    print(u"  （帳尚未入・此軸待入帳後重跑）")
else:
    E = led[i185:]
    CLAIMS = [
        (u"907,372 B", len(raw) == 907372),
        (u"906,981 B", len(braw) == 906981),
        (u"c270acf87f29", SHA[:12] == u"c270acf87f29"),
        (u"6,848 行", len(L) == 6848),
        (u"2,644", len(cen) == 2644),
        (u"199 目", TOT == 199),
        (u"積輪 2", JILEI == 2),
        (u"L6234", apx + 1 == 6234),
        (u"129 案", NCASE == 129),
        (u"21 章", NCHAP == 21),
    ]
    for s, truth in CLAIMS:
        chk(u"帳稱 %s" % s, truth and s in E, u"數實 %s・帳內 %s"
            % (u"合" if truth else u"不合", u"有" if s in E else u"無"))
    chk(u"帳無陳 sha", u"674fc9d53fee" not in E.split(u"### 七")[0]
        or u"刀前" in E, u"刀前之 sha 須標其時點")
    mh = sorted({c for c in E if c in M})
    print(u"  帳文之簡形（引證之形宜目驗）：%s" % u"".join(mh))
    for c in mh:
        w = [x.strip()[:60] for x in E.split(LF) if c in x][:2]
        print(u"    『%s』U+%04X → %s" % (c, ord(c), w))
    wh = sorted({c for c in E if c in WJ})
    print(u"  帳文之盯形：%s" % u"".join(wh))

print(u"\n== 第 185 輪帳文覆核：%d 合・%d 不合 ==" % (len(OK), len(BAD)))
if BAD:
    print(u"不合者：%s" % BAD)
sys.exit(1 if BAD else 0)