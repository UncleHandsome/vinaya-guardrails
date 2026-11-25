# -*- coding: utf-8 -*-
"""第 185 輪·刀甲：眾學法／提舍尼二區之引文歸真（六事）。

病灶（俱由探針丙丁戊以語料實窗量得，非據外來報告）：
  ① L2988 悔過語偽託：書作「長老，我犯了可呵責法，我今發露悔過」；
     律實作「大德！我犯可呵法，所不應為，我今向大德悔過。」（11-21・提舍尼第一戒）
     稱語誤（長老→大德）・罪名誤（可呵責法→可呵法）・句式誤（發露悔過，全語料 0 見）。
  ② L3144 佛呵責全句偽託＋因緣誤置：「無上甘露」「輕慢心」「云何愚癡人」「甘露法」
     「傲慢」「高床」於全語料俱 0 見；「來為我說法」「呼喚」「招手」俱 0；
     「泥地」1 見乃 50-60 塗地語，非此緣。律於說法諸戒但記「如上」／「呵責如上」，
     無獨有之呵責辭。唯「人坐己立」一語真。今以律實有之因緣（為執杖不恭敬者說法・
     與不恭敬反抄衣人說法）＋「如上」之實況＋通用呵責辭代之。
  ③ L3171 跨緣拼接為一居士語：首二段出二十七（溢鉢受食／當平鉢受食）緣，
     末段出三十六（大摶飯）緣。今拆為兩引，各冠其緣。
     【字序非病】「驢牛」實合三十六緣（「牛驢」乃三十七・四十二・四十三・四十四緣），
     故仍其舊，不改一字。
  ④ L3172 跨緣拼接為一世尊呵責：「云何汝等大摶飯食」出三十六緣之佛呵責（真）；
     「嚼飯作聲」出四十二緣之**比丘嫌責**（非佛語）；「溢鉢捐棄」查無
     （二十七緣佛呵責作「云何汝等受食溢鉢棄捐羹飯？」）。
     又「口不受」乃因緣語，律之**定義**作「口不容受」——本書 L3181 已正作「口不容受」，
     是書內自相矛盾。今歸真。
  ⑤ L3174 開緣誤置（三戒拼接）：「若鉢小、或還墮案上」出二十六（用意受食）／
     二十七（當平鉢受食）／二十八（平鉢受羹）；「或噎而索水、或命難梵行難，作聲食不犯」
     出三十八（含飯語，律實作「作聲食無犯」）。
     【185 校】「若鉢小」乃本書舊稿之形，語料 0 見；律實作「或鉢小故食時棄飯」（二十六）／
     「或時鉢小」（二十七・二十八）。「鉢小」六見＝三真開緣＋三跨詞偶合
     （大鉢、小鉢×2／入小鉢。小鉢者），故「查無」須連偶合形一併點名。
     嚼飯作聲（四十二）之開緣實作「不犯者，或時有如是病，嚼乾餅及燋飯、肉苷𧀹苽果、
     菴婆羅果、閻蔔果、蒲萄、胡桃、椑桃、梨、風梨，無犯。」今歸真；
     其中以省略號略去底本難字「肉苷𧀹苽果」一段（恐印面字型不覆），另引常見果名。
  ⑥ L3215 未標削語：白文實作「汝象力！無利不善得。汝得切問時，前後言語相違；
     設眾僧中問時亦復如是，在眾中故作妄語。」書刪「；設眾僧中問時亦復如是」而未加省略號。
     今回補全句（＋12 字）。

【債④本身判偽病灶】眾學法戒文行未標「突吉羅」非病：L3019 章首已宣告罪級；
  「式叉迦羅尼」乃底本實形（40 見），另有異譯「尸叉罽賴尼」72 見
  （四十一・四十二之結戒句即用此形，故歸屬之器須兩形俱收）；
  「應當學」全語料 0；「應當作」1 見乃涅槃犍度跋難陀語「是不應，當作是不應作是」之
  跨句偶合（原檔跨度作「應，當作」，_tk.norm 折標點所致），非戒文形；
  L3159 已載細判三段式、L3161 已載異譯按語。加罪級入戒文行即改正底本，依前裁不可。
【高床非病】第84條之「高床」乃案題通俗簡稱，律作「床脚」「足高八指」（如來八指），
  非逐字宣稱，故不入刀。

管轄：唯 L2988／L3144／L3171／L3172／L3174／L3215 六行；行數 6848 不得增損。
用法：python -X utf8 _work/fix185a.py [--go]
"""
import hashlib
import io
import os
import sys

_R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, _R)
sys.path.insert(1, os.path.join(_R, "_work"))
import hulan_path as HP
import hlpara
import corpslice as CS
import _simpmap
import _simpdict

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
GO = u"--go" in sys.argv
CR = chr(13)
LF = chr(10)
MAP = dict(_simpmap.MAP)
MAP.update(_simpdict.MAP)
# 「猪」乃底本實形（語料「如似猪狗」），入引文非病，故豁免一枚並明記其由。
EXEMPT = {u"猪": u"底本實形・語料「如似猪狗」40 見所在之列表"}

Q = CS.Q
raw = io.open(HP.SRC, "rb").read()
h0 = hashlib.sha256(raw).hexdigest()
t = raw.decode("utf-8")
parts = t.split(LF)
NLN = len(parts)   # 與帳文同口徑：split 之元素數（含末空元素）
print(u"原檔 %d B・%d 行・sha %s" % (len(raw), NLN, h0[:12]))
assert NLN == 6848, u"行數非 6848"


def content(i):
    s = parts[i - 1]
    return s[:-1] if s.endswith(CR) else s


def setline(i, new):
    s = parts[i - 1]
    parts[i - 1] = new + (CR if s.endswith(CR) else u"")


# ── 逐字引文（一律由語料取，不重打）──────────────────────────────
S2988 = Q(u"大德！我犯可呵法，所不應為，我今向大德悔過")
S_ZHANG = Q(u"為執杖不恭敬者說法")
S_FANCHAO = Q(u"與不恭敬反抄衣人說法")
S_HEZE = Q(u"汝所為非，非威儀、非沙門法、非淨行、非隨順行，所不應為", tail=True)
S_FULL27 = Q(u"此沙門釋子無有慚愧、受取無厭。外自稱言：『我知正法。』如是何有正法？"
             u"受食溢鉢，似如飢餓之人貪多", tail=True)
MID27 = u"外自稱言：『我知正法。』如是何有正法？"
assert S_FULL27.count(MID27) == 1
S27 = S_FULL27.replace(MID27, u"……", 1)
S36 = Q(u"沙門釋子不知慚愧、受取無厭，如似猪狗、駱駝、驢牛、烏鳥食", tail=True)
S_BOZE = Q(u"云何汝等大摶飯食", tail=True)
S_DING = Q(u"口不容受")
S_KAI = Q(u"不犯者，或時有如是病，嚼乾餅及燋飯")
S_GUO = Q(u"菴婆羅果、閻蔔果、蒲萄、胡桃、椑桃、梨、風梨")
S_WUFAN = Q(u"風梨，無犯")
S_XIANGLI = Q(u"汝象力！無利不善得。汝得切問時，前後言語相違；設眾僧中問時亦復如是，"
              u"在眾中故作妄語", tail=True)
print(u"\n== 引文取自語料（逐枚覆讀）==")
for tag, s in ((u"S2988", S2988), (u"S_ZHANG", S_ZHANG), (u"S_FANCHAO", S_FANCHAO),
               (u"S_HEZE", S_HEZE), (u"S27", S27), (u"S36", S36), (u"S_BOZE", S_BOZE),
               (u"S_DING", S_DING), (u"S_KAI", S_KAI), (u"S_GUO", S_GUO),
               (u"S_WUFAN", S_WUFAN), (u"S_XIANGLI", S_XIANGLI)):
    print(u"  %-10s %s" % (tag, s))

# ── 六刀之錨與新文 ───────────────────────────────────────────
L3144_NEW = (
    u"  更關鍵的是說法法座上的交鋒：律記六群比丘「" + S_ZHANG + u"」，又「" + S_FANCHAO
    + u"」——聽法者高坐於上、手握杖刀、反抄衣裾，比丘卻站在下座為其說法。這一組戒"
      u"（人坐己立、人在高坐己在下坐、人持杖、人持刀、人持蓋、不得為騎乘者說法）的因緣，"
      u"律多但記「如上」二字，連呵責也只寫「呵責如上」；其辭即通式：「" + S_HEZE
    + u"」佛陀的底線極硬：除非聽法者患病，否則凡傲慢持械、高居尊位者，沙門釋子寧可閉口不言，"
      u"絕不說半句佛法！")

KNIVES = [
    (u"①悔過語歸真", 2988,
     u"「長老，我犯了可呵責法，我今發露悔過」",
     u"「" + S2988 + u"」"),
    (u"②佛呵責歸真", 3144, content(3144), L3144_NEW),
    (u"③居士語拆緣", 3171,
     u"**「此沙門釋子無有慚愧、受取無厭。……受食溢鉢，似如飢餓之人貪多。……"
     u"如似猪狗、駱駝、驢牛、烏鳥食。」**",
     u"**「" + S27 + u"」**（溢鉢受食緣）大摶飯那一緣，居士罵得更不留情：**「" + S36 + u"」**"),
    (u"④a世尊呵責歸真", 3172,
     u"世尊集僧嚴厲呵責：「云何汝等大摶飯食、嚼飯作聲、溢鉢捐棄？」遂依",
     u"世尊集僧嚴厲呵責：「" + S_BOZE + u"」——餘戒或各有呵責，或但記「如上」二字。遂依"),
    (u"④b定義歸真", 3172,
     u"定義乾脆俐落：「口不受」",
     u"定義乾脆俐落：「" + S_DING + u"」"),
    (u"⑤開緣歸真", 3174,
     u"開緣則細緻入微：「若鉢小、或還墮案上、或噎而索水、或有命難梵行難，作聲食不犯。」",
     u"開緣則細緻入微：「" + S_KAI + u"……無犯。」律中連果名都一一開列：「" + S_GUO
     + u"」——嚼這些東西出聲，不算犯。"),
    (u"⑥象力削語回補", 3215,
     u"「汝象力！無利不善得。汝得切問時，前後言語相違，在眾中故作妄語！」",
     u"「" + S_XIANGLI + u"」"),
]

print(u"\n== 刀口（錨須全檔唯一・且在該行內）==")
for tag, ln, old, new in KNIVES:
    n = t.count(old)
    inln = content(ln).count(old)
    print(u"  %-14s L%d｜全檔命中 %d｜行內 %d｜舊 %d 字→新 %d 字"
          % (tag, ln, n, inln, len(old), len(new)))
    assert n == 1 and inln == 1, tag

# 落刀（先於副本上試，供字數與簡形之量）
trial = list(parts)


def tcontent(i):
    s = trial[i - 1]
    return s[:-1] if s.endswith(CR) else s


for tag, ln, old, new in KNIVES:
    s = trial[ln - 1]
    cr = CR if s.endswith(CR) else u""
    body = s[:-1] if cr else s
    assert body.count(old) == 1, tag
    trial[ln - 1] = body.replace(old, new, 1) + cr
t2 = LF.join(trial)
assert len(t2.split(LF)) == NLN, u"行數增損"
for tag, ln, old, new in KNIVES:
    assert t2.count(old) == 0, u"舊文未除：" + tag
    assert t2.count(new) == 1, u"新文不唯一：" + tag

print(u"\n== 簡形閘（MAP 聯集・新文全掃）==")
bad = []
for tag, ln, old, new in KNIVES:
    for ch in new:
        if ch in MAP and ch not in EXEMPT:
            bad.append((tag, ch, u"U+%04X" % ord(ch), MAP[ch]))
for ch, why in EXEMPT.items():
    c = sum(new.count(ch) for _, _, _, new in KNIVES)
    if c:
        print(u"  豁免 %s U+%04X ×%d｜%s" % (ch, ord(ch), c, why))
print(u"  紅 %d 枚 %s" % (len(bad), bad))
assert not bad, u"新文有簡形"

print(u"\n== 印面段落字數（hlpara 口徑・限 320）==")
L2 = t2.replace(CR, u"").split(LF)
apx = hlpara.apx_of(L2) or len(L2)
cen = dict((b, n) for n, b in hlpara.census(L2, apx))
blocks = hlpara.blocks(L2, apx)
for ln in sorted(set(k[1] for k in KNIVES)):
    t0 = ln - 1
    hit = [(a, b) for a, b in blocks if a <= t0 < b]
    if not hit:
        print(u"  L%d 不在印面段落｜本行漢字 %d" % (ln, hlpara.cn(L2[t0])))
        continue
    a, b = hit[0]
    n = cen.get(a + 1, 0)
    print(u"  L%d ∈ 段 L%d〜L%d｜漢字 %d %s" % (ln, a + 1, b, n, u"✓" if n <= 320 else u"✗逾限"))
    assert n <= 320, u"逾 320"
mx = max(cen.values())
print(u"  全書最長段 %d 字｜逾 320 者 %d（豁免『十一條如次』另計）"
      % (mx, sum(1 for v in cen.values() if v > 320)))

print(u"\n== 新行覆讀 ==")
for ln in sorted(set(k[1] for k in KNIVES)):
    print(u"L%d: %s" % (ln, tcontent(ln)))

print(chr(10) + u"== bracket / bold balance (new lines) ==")
for ln in sorted(set(k[1] for k in KNIVES)):
    sl = tcontent(ln)
    for op, cl in ((chr(0x300C), chr(0x300D)), (chr(0x300E), chr(0x300F)),
                   (chr(0xFF08), chr(0xFF09))):
        na, nb2 = sl.count(op), sl.count(cl)
        print(u"  L%d %s%s %d/%d %s" % (ln, op, cl, na, nb2, u"OK" if na == nb2 else u"BAD"))
        assert na == nb2, u"bracket unbalanced L%d" % ln
    nstar = sl.count(u"**")
    print(u"  L%d ** %d %s" % (ln, nstar, u"OK" if nstar % 2 == 0 else u"BAD"))
    assert nstar % 2 == 0, u"bold unbalanced L%d" % ln

if not GO:
    print(u"\n[乾跑] 未寫檔。加 --go 落刀。")
    sys.exit(0)

bak = HP.bakpath(u"r185a")
io.open(bak, "wb").write(raw)
io.open(HP.SRC, "wb").write(t2.encode("utf-8"))
rb = io.open(HP.SRC, "rb").read()
assert rb == t2.encode("utf-8"), u"回讀不合"
print(u"\n落刀成｜備份 %s" % bak)
print(u"今 %d B（%+d）・%d 行・sha %s"
      % (len(rb), len(rb) - len(raw), len(rb.decode("utf-8").split(LF)),
         hashlib.sha256(rb).hexdigest()[:12]))