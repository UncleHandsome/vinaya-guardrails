# -*- coding: utf-8 -*-
"""第 185 輪・落地覆核（量產物，非量刀）：六事引文歸真之硬尺＋管轄自印＋負測。

管轄：正本全檔（HP.text），受改六行 L2988/3144/3171/3172/3174/3215。
律形一律自 corpslice 回切（不重打），故尺與刀同源而異器——刀以 Q 構文，尺以 Q 驗在。
歸屬之判：以語料實窗（needle 之前 300〜400 字）證「此語屬彼戒」，非只證「此語存在」。
負測：以舊稿之六偽形＋盯形一枚（共七植）植入副本（HULAN_SRC 所指），須逐枚點名而報紅；非只「報錯」。
用法：python -X utf8 _work/verify185.py
"""
import os as _os
import sys as _sys

_R = _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))
_sys.path.insert(0, _R)
_sys.path.insert(1, _os.path.join(_R, "_work"))
import hulan_path as HP
import hulan_shape as HS
from corpslice import Q, slice_raw, FILES
import hlpara
import _tk
import _simpmap
import _simpdict
import io
import re
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
NL = u"\r\n"
T = HP.text()
L = T.split(NL)
OK = []
BAD = []
P1 = next(i + 1 for i, s in enumerate(L) if u"只需走到另一位清淨比丘面前" in s)
P2 = next(i + 1 for i, s in enumerate(L) if u"為執杖不恭敬者說法" in s)
P3 = next(i + 1 for i, s in enumerate(L) if u"受食溢鉢，似如飢餓之人貪多" in s)
P4 = next(i + 1 for i, s in enumerate(L) if u"云何汝等大摶飯食" in s)
_p4b = [i + 1 for i, s in enumerate(L) if u"口不容受" in s]
P4B = _p4b[1] if len(_p4b) > 1 else _p4b[0]
P4C = next(i + 1 for i, s in enumerate(L) if u"口不受" in s)
P5 = next(i + 1 for i, s in enumerate(L) if u"嚼乾餅及燋飯" in s)
P6 = next(i + 1 for i, s in enumerate(L) if u"汝象力！" in s)
CHG = [P1, P2, P3, P4, P5, P6]


def chk(tag, cond, detail=u""):
    (OK if cond else BAD).append(tag)
    print(u"  %s %s｜%s" % (u"✓" if cond else u"✗", tag, detail))


def line(n):
    return L[n - 1]


def prevwin(needle, before=340):
    """回（檔名，needle 首見之前文）——用以證歸屬，非只證存在。"""
    nq = _tk.norm(needle)
    for f, txt, nrm, mp in FILES:
        i = nrm.find(nq)
        if i >= 0:
            a = mp[i]
            return f, txt[max(0, a - before):a]
    return None, None


print(u"== 甲・六事之歸真（逐事點名）==")
chk(u"①悔過語歸真",
    Q(u"大德！我犯可呵法，所不應為，我今向大德悔過") in line(P1)
    and u"可呵責法" not in T and u"長老，我犯了" not in T
    and u"發露悔過" not in line(P1),
    u"律稱大德・罪稱可呵法・句式『我今向大德悔過』")
chk(u"①b 偽形語料查無", slice_raw(u"發露悔過")[0] is None
    and slice_raw(u"我犯可呵責法")[0] is None,
    u"發露悔過・我犯可呵責法 於四分律俱 0 見（此即舊引文之假之真答案）")

chk(u"②佛呵責歸真",
    Q(u"為執杖不恭敬者說法") in line(P2)
    and Q(u"與不恭敬反抄衣人說法") in line(P2)
    and Q(u"汝所為非，非威儀、非沙門法、非淨行、非隨順行，所不應為", True) in line(P2)
    and Q(u"呵責如上") in line(P2),
    u"因緣二實・呵責通式一實・『如上』之實況自記")
chk(u"②b 偽形俱除",
    all(k not in T for k in (u"無上甘露", u"輕慢心", u"云何愚癡人", u"來為我說法", u"泥地"))
    and u"高床" not in line(P2),
    u"五形全檔 0・高床仍在 L240/2731（第84條案題，非此緣）")
chk(u"②c 偽形語料查無",
    all(slice_raw(k)[0] is None for k in (u"無上甘露", u"輕慢心", u"云何愚癡人", u"甘露法")),
    u"四形於四分律俱 0 見；甘露 6 見俱他緣（梵天勸請偈等）")
chk(u"②d 持刀戒實有", Q(u"人持刀，不應為說法，除病") is not None
    and Q(u"人持劍，不應為說法，除病") is not None,
    u"律實有持劍／持鉾／持刀／持蓋四戒（一百竟），故『手握杖刀』非虛")

f36, w36 = prevwin(u"如似猪狗、駱駝、驢牛、烏鳥食")
f37, w37 = prevwin(u"如似猪狗、駱駝、牛驢、烏鳥")
chk(u"③居士語拆緣",
    Q(u"此沙門釋子無有慚愧、受取無厭。外自稱言：『我知正法。』如是何有正法？"
      u"受食溢鉢，似如飢餓之人貪多", True).replace(
          u"外自稱言：『我知正法。』如是何有正法？", u"……", 1) in line(P3)
    and Q(u"沙門釋子不知慚愧、受取無厭，如似猪狗、駱駝、驢牛、烏鳥食", True) in line(P3)
    and u"（溢鉢受食緣）" in line(P3)
    and u"貪多。……如似猪狗" not in T,
    u"兩引各冠其緣・舊拼接形 0 見")
chk(u"③b 字序仍舊（驢牛非病）",
    u"驢牛" in line(P3) and u"牛驢" not in line(P3)
    and u"大摶飯" in w36 and u"大張口" in w37,
    u"驢牛之首見緣前文有『大摶飯』（%s）・牛驢之首見緣前文有『大張口』（%s）"
    % (f36, f37))

chk(u"④a 世尊呵責歸真",
    Q(u"云何汝等大摶飯食", True) in line(P4)
    and u"溢鉢捐棄" not in T and u"嚼飯作聲、" not in line(P4)
    and u"或各有呵責，或但記" in line(P4),
    u"佛呵責唯取三十六緣之實辭・餘戒『或各有呵責，或但記如上』")
chk(u"④a-2 嚼飯作聲乃比丘嫌責",
    Q(u"云何嚼飯作聲食") is not None
    and u"嫌責六群比丘言" in prevwin(u"云何嚼飯作聲食", 120)[1],
    u"其前文為『嫌責六群比丘言』，非世尊呵責（故舊拼接歸屬誤）")
chk(u"④b 定義歸真",
    Q(u"口不容受") in line(P4) and Q(u"口不容受") in line(P4B)
    and T.count(u"口不受") == 1 and u"口不受" in line(P4C),
    u"口不容受 2 見（L3172 定義・L3181 剖析）｜口不受 1 見（L3167 因緣語，如實）")

f26, w26 = prevwin(u"或鉢小故食時棄飯，或還墮案上", 420)
f38, w38 = prevwin(u"或時噎而索水", 420)
f42, w42 = prevwin(u"嚼乾餅及燋飯", 420)
chk(u"⑤開緣歸真",
    Q(u"不犯者，或時有如是病，嚼乾餅及燋飯") in line(P5)
    and Q(u"菴婆羅果、閻蔔果、蒲萄、胡桃、椑桃、梨、風梨") in line(P5)
    and all(k not in T for k in (u"若鉢小", u"還墮案上", u"噎而索水")),
    u"四十二戒之開緣歸位・三偽形全檔 0 見")
chk(u"⑤b 開緣歸屬（真答案點名）",
    u"用意受食" in w26 and u"含飯語" in w38 and u"嚼飯作聲" in w42,
    u"鉢小・墮案屬『用意受食』（%s）｜噎而索水屬『含飯語』（%s）｜嚼乾餅屬『嚼飯作聲』（%s）"
    % (f26, f38, f42))
chk(u"⑤c 難字以省略號略去",
    u"嚼乾餅及燋飯……無犯。" in line(P5)
    and slice_raw(u"風梨，無犯")[0] is not None
    and not [c for c in line(P5) if ord(c) > 0x20000],
    u"底本難字 U+27039 一段以『……』略去，另引常見果名；本行無 Ext-B 字")

chk(u"⑥象力削語回補",
    Q(u"汝象力！無利不善得。汝得切問時，前後言語相違；設眾僧中問時亦復如是，"
      u"在眾中故作妄語", True) in line(P6)
    and u"設眾僧中問時亦復如是" in line(P6),
    u"白文全句回補（＋12 字）・舊削語形 0 見")

print(u"\n== 乙・形制與全域不變量 ==")
chk(u"行數", len(L) == HS.EXPECTED_LINES, u"%d 行" % len(L))
chk(u"案例數", sum(1 for x in L if x.startswith(u"#### 案例")) == 129)
chk(u"章數", sum(1 for x in L if re.match(u"^# 第[一二三四五六七八九十]+章", x)) == 21)
apx = hlpara.apx_of(L)
chk(u"附錄起", apx + 1 == HS.EXPECTED_APX, u"L%d" % (apx + 1))
chk(u"粗體俱偶", all(line(n).count(u"**") % 2 == 0 for n in CHG))
chk(u"引號俱闔", all(line(n).count(u"「") == line(n).count(u"」")
                     and line(n).count(u"『") == line(n).count(u"』")
                     and line(n).count(u"（") == line(n).count(u"）") for n in CHG))
chk(u"引號無疊", all(u"「「" not in line(n) and u"」」" not in line(n)
                     and u"『『" not in line(n) for n in CHG))
chk(u"行尾雙空格", all(line(n).endswith(u"  ") for n in (P3, P4)))
M = set(_simpmap.MAP) | set(_simpdict.MAP)
import pairsimp
W = (set(getattr(_simpmap, u"WATCH", ())) | set(getattr(_simpdict, u"WATCH", ()))
     | set(getattr(pairsimp, u"WATCH", ())))
# 一簡多繁之七字，兩字典俱不收（入 MAP 即誤傷），故另立盯形名單，歸目驗白名單。
MANUAL = set(u"后台干里面服沉")
WJ = W | MANUAL
EX = {u"猪": u"底本實形・語料『如似猪狗』，入逐字引文非病"}
mh = [(n, c) for n in CHG for c in line(n) if c in M and c not in EX]
chk(u"簡形 MAP", not mh, u"%s｜豁免 %s" % (mh[:4], list(EX)))
wh = []
for n in CHG:
    s = line(n)
    for i, c in enumerate(s):
        if c in WJ:
            wh.append((n, i, c, s[max(0, i - 3):i + 4]))
ALLOW = {(u"面", u"前面"), (u"面", u"兩面"), (u"面", u"面前")}


def justified(c, ctx):
    return any(ch == c and word in ctx for ch, word in ALLOW)


bad_w = [h for h in wh if not justified(h[2], h[3])]
chk(u"盯形 WATCH（目驗）", not bad_w,
    u"管轄 %d 字（字典 WATCH %d＋盯形 %d）｜命中 %s｜未過目驗 %s"
    % (len(WJ), len(W), len(MANUAL), wh, bad_w[:4]))
cen = hlpara.census(L, apx)
ov = [(c, n) for c, n in cen if c > 320 and u"十一條如次" not in L[n - 1]]
chk(u"印面段落", len(cen) == HS.EXPECTED_PARAS, u"%d 段" % len(cen))
chk(u"逾320者0", not ov, u"%s" % ov[:3])
chk(u"CRLF 自證", T.count(u"\r") == T.count(u"\n") == len(L) - 1)
chk(u"正本同層無bak", not [f for f in _os.listdir(HP.ROOT)
                            if f.startswith(HP.PREFIX) and u".bak" in f])

print(u"\n== 丙・管轄自印 ==")
print(u"  受改之行 %d：%s" % (len(CHG), CHG))
print(u"  六行之引號 span 總數 %d（其中律語回切命中者見甲軸）"
      % sum(line(n).count(u"「") for n in CHG))
print(u"  靶點欄 %d（此刀不碰靶點，另案呈裁）" % sum(
    1 for x in L if re.match(u"^\\s*(?:\\*\\s*)?\\*\\*【防禦靶點】", x)))
print(u"  歸屬之判 5 座（驢牛・牛驢・鉢小・噎水・嚼乾餅），俱以語料前窗為證")

print(u"\n== 丁・負測（以舊稿六偽形＋盯形一枚植入副本，重跑本尺，須逐枚點名報紅）==")
if _os.environ.get(u"HL185_NEG_CHILD"):
    print(u"  （子進程：跳過負測，防遞歸）")
else:
    NEG = [
        (u"大德！我犯可呵法，所不應為，我今向大德悔過",
         u"長老，我犯了可呵責法，我今發露悔過", u"①悔過語歸真"),
        (u"佛陀的底線極硬", u"法是無上甘露，佛陀的底線極硬", u"②b 偽形俱除"),
        (u"大摶飯那一緣", u"大摶飯那一緣（牛驢）", u"③b 字序仍舊（驢牛非病）"),
        (u"口不容受", u"口不受", u"④b 定義歸真"),
        (u"律中連果名都一一開列", u"若鉢小、律中連果名都一一開列", u"⑤開緣歸真"),
        (u"；設眾僧中問時亦復如是", u"", u"⑥象力削語回補"),
        # 第七植專咬盯形軸：后（U+540E）不在 MAP，故唯 WATCH 一目報紅，不旁及簡形軸。
        (u"其辭即通式", u"其辭即通式（" + chr(0x540E) + u"）", u"盯形 WATCH（目驗）"),
    ]
    import subprocess
    import tempfile
    tmp = tempfile.mkdtemp(prefix=u"hl185neg_")
    cp = _os.path.join(tmp, _os.path.basename(HP.SRC))
    t2 = T
    for real, fake, tag in NEG:
        assert t2.count(real) >= 1, u"負測之錨不在：%s" % real
        t2 = t2.replace(real, fake, 1)
    io.open(cp, "w", encoding="utf-8", newline=u"").write(t2)
    env = dict(_os.environ, HULAN_SRC=cp, HL185_NEG_CHILD=u"1")
    p = subprocess.run([sys.executable, u"-X", u"utf8", _os.path.abspath(__file__)],
                       env=env, capture_output=True)
    out = p.stdout.decode("utf-8", "replace")
    reds = set(re.findall(u"✗ ([^｜]+)｜", out))
    want = {tag for _r, _f, tag in NEG}
    print(u"  子進程 rc=%d（須 1）｜報紅 %d 目" % (p.returncode, len(reds)))
    for tag in sorted(want):
        print(u"    %s %s" % (u"逮" if tag in reds else u"失守", tag))
    chk(u"負測七植俱逮", want <= reds and p.returncode == 1,
        u"逮 %d/%d・rc %d" % (len(want & reds), len(want), p.returncode))
    chk(u"負測不誤傷", len(reds - want) == 0, u"旁及 %s" % sorted(reds - want)[:4])
    _os.remove(cp)
    _os.rmdir(tmp)

print(u"\n== 第 185 輪落地覆核：%d 合・%d 不合 ==" % (len(OK), len(BAD)))
if BAD:
    print(u"不合者：%s" % BAD)
print(u"全書 %d 行｜印面段落 %d・逾 320（除連綴豁免）%d｜附錄起 L%d｜案例 129｜章 21" % (
    len(L), len(cen), len(ov), apx + 1))
sys.exit(1 if BAD else 0)