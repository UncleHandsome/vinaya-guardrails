# -*- coding: utf-8 -*-
"""第 184 輪・落地覆核（量產物，非量刀）：引文閘七事之硬尺＋管轄自印＋負測。

管轄：正本全檔（HP.text），受改八行 L903/2202/2208/2530/2784/2786/3922/4916。
律形一律自 corpslice 回切（不重打），故尺與刀同源而異器——刀以 Q 構文，尺以 Q 驗在。
負測：以舊稿之四偽形＋盯形一枚（共五植）植入副本（HULAN_SRC 所指），須逐枚點名而報紅；非只「報錯」。
用法：python -X utf8 _work/verify184.py
"""
import os as _os
import sys as _sys

_R = _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))
_sys.path.insert(0, _R)
_sys.path.insert(1, _os.path.join(_R, "_work"))
import hulan_path as HP
import hulan_shape as HS
from corpslice import Q
import hlpara
import _simpmap
import _simpdict
import pairsimp
import io
import re
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
NL = u"\r\n"
T = HP.text()
L = T.split(NL)
OK = []
BAD = []


def chk(tag, cond, detail=u""):
    (OK if cond else BAD).append(tag)
    print(u"  %s %s｜%s" % (u"✓" if cond else u"✗", tag, detail))


def line(n):
    return L[n - 1]


def row(sub):
    return next(i + 1 for i, x in enumerate(L) if sub in x)


POS = {
    u"藥": row(u"七日藥與長者譏嫌"),
    u"烏": row(u"殘食之緣"),
    u"雜": row(u"乳酪、魚和肉"),
    u"龍": row(u"編髮梵志住處"),
    u"酒": row(u"兼與黑酒極令飽滿"),
    u"殺": row(u"構成第三波羅夷殺罪"),
    u"王": row(u"不信樂大臣"),
}


print(u"== 甲・七事之歸真（逐事點名）==")
chk(u"①里→裡", u"客房里" not in T and u"客房裡" in T,
    u"客房里 %d・客房裡 %d" % (T.count(u"客房里"), T.count(u"客房裡")))
chk(u"②a 子題歸實", u"七日藥與長者譏嫌（第26條）" in line(POS[u"藥"])
    and u"七日藥與烏鳥鳴喚" not in T)
chk(u"②b 制戒之鏈", Q(u"云何儲積眾藥，乃至處處懸舉溢出流漫", True) in line(POS[u"藥"])
    and Q(u"云何多儲積眾藥，乃至溢出流漫，如王瓶沙庫藏無異", True) in line(POS[u"藥"]))
chk(u"②c 烏非制由", u"眾烏何故鳴喚" not in line(POS[u"藥"])
    and u"立法定限" in line(POS[u"藥"]))
chk(u"②d 烏之歸屬", u"殘食之緣" in line(POS[u"烏"])
    and Q(u"眾烏何故鳴喚", True) in line(POS[u"烏"])
    and u"相鄰而非同樁" in line(POS[u"烏"]))
chk(u"③a 雜食歸真", Q(u"我今欲得雜食", True) in line(POS[u"雜"])
    and u"我今天要吃雜味美食" not in T)
chk(u"③b 賈客歸真", Q(u"我曹賈客常買賣生活，猶尚不能得雜食，況乃出家人", True) in line(POS[u"雜"])
    and u"流血流汗" not in T and u"每日操持買賣" not in T)
chk(u"③c 削酥油", u"酥油" not in line(POS[u"雜"]) and u"乳酪、魚和肉" in line(POS[u"雜"]))
chk(u"④a 地名從律", u"菴婆羅村" not in T and u"支陀國" in line(POS[u"龍"]))
chk(u"④b 非龍穴", u"龍穴" not in line(POS[u"龍"]) and u"編髮梵志住處" in line(POS[u"龍"])
    and u"第一房" in line(POS[u"龍"]))
chk(u"④c 非皈依三寶", u"皈依三寶" not in line(POS[u"龍"]) and u"轟動全城" not in line(POS[u"龍"])
    and Q(u"所言毒龍者，我已降之置在鉢中，故以相示", True) in line(POS[u"龍"]))
chk(u"④d 滅龍火之念", Q(u"我今寧可滅此龍火令不傷龍身耶", True) in line(POS[u"龍"]))
chk(u"⑤a 一請非全城", u"全城信眾" not in line(POS[u"酒"]) and u"家家戶戶" not in line(POS[u"酒"])
    and u"多處受請" not in line(POS[u"酒"]))
chk(u"⑤b 黑酒之教", Q(u"欲須黑酒", True) in line(POS[u"酒"])
    and Q(u"欲須者明日可來取，隨意多少", True) in line(POS[u"酒"]))
chk(u"⑤c 中路非城門", u"走出城門" not in line(POS[u"酒"])
    and u"兼與黑酒極令飽滿" in line(POS[u"酒"])
    and Q(u"未曾有！世尊弟子有如是大神力，何況如來", True) in line(POS[u"酒"]))
chk(u"⑥殺心歸真", u"起殺心斷其命" not in T and u"答言「**殺心**」" in line(POS[u"殺"]))
chk(u"⑦洴沙從底本", Q(u"不信樂大臣，清旦乘車欲問訊洴沙王") in line(POS[u"王"])
    and u"問訊瓶沙王" not in line(POS[u"王"]),
    u"全書洴沙王 %d・瓶沙王 %d" % (T.count(u"洴沙王"), T.count(u"瓶沙王")))

print(u"\n== 乙・形制與全域不變量 ==")
CHG = [POS[k] for k in (u"藥", u"烏", u"雜", u"龍", u"酒", u"殺", u"王")] + [row(u"客房裡")]
chk(u"行數", len(L) == HS.EXPECTED_LINES, u"%d 行" % len(L))
chk(u"案例數", sum(1 for x in L if x.startswith(u"#### 案例")) == 129)
chk(u"章數", sum(1 for x in L if re.match(u"^# 第[一二三四五六七八九十]+章", x)) == 21)
apx = hlpara.apx_of(L)
chk(u"附錄起", apx + 1 == HS.EXPECTED_APX, u"L%d" % (apx + 1))
chk(u"粗體俱偶", all(line(n).count(u"**") % 2 == 0 for n in CHG))
chk(u"引號無疊", all(u"「「" not in line(n) and u"」」" not in line(n)
                     and u"『『" not in line(n) for n in CHG))
chk(u"行尾雙空格", all(line(n).endswith(u"  ") for n in (2784, 2786)))
M = set(_simpmap.MAP) | set(_simpdict.MAP)
W = (set(getattr(_simpmap, u"WATCH", ())) | set(getattr(_simpdict, u"WATCH", ()))
     | set(getattr(pairsimp, u"WATCH", ())) | set(u"后台干里面服沉"))
chk(u"簡形 MAP", not [c for n in CHG for c in line(n) if c in M])
wh = [(n, i, c, line(n)[max(0, i - 3):i + 4])
      for n in CHG for i, c in enumerate(line(n)) if c in W]
ALLOW = {(u"面", u"前面"), (u"面", u"兩面"), (u"面", u"面前"), (u"面", u"當面"),
         (u"面", u"迎面"), (u"服", u"得服"), (u"服", u"服用"), (u"服", u"服侍"),
         (u"服", u"衣服")}
badw = [h for h in wh if not any(h[2] == ch and wd in h[3] for ch, wd in ALLOW)]
chk(u"盯形 WATCH", not badw,
    u"管轄 %d 字（一簡多繁歸目驗）｜命中 %d｜未過目驗 %s" % (len(W), len(wh), badw[:4]))
cen = hlpara.census(L, apx)
ov = [(c, n) for c, n in cen if c > 320 and u"十一條如次" not in L[n - 1]]
chk(u"印面段落", len(cen) == HS.EXPECTED_PARAS, u"%d 段" % len(cen))
chk(u"逾320者0", not ov, u"%s" % ov[:3])
chk(u"CRLF 自證", T.count(u"\r") == T.count(u"\n") == len(L) - 1)
chk(u"正本同層無bak", not [f for f in _os.listdir(HP.ROOT)
                            if f.startswith(HP.PREFIX) and u".bak" in f])

print(u"\n== 丙・管轄自印 ==")
print(u"  受改之行 %d：%s" % (len(CHG), CHG))
print(u"  靶點欄 %d（此刀不碰靶點，另案呈裁）" % sum(
    1 for x in L if re.match(u"^\\s*(?:\\*\\s*)?\\*\\*【防禦靶點】", x)))
print(u"  引文閘管轄：六案 125 枚（他典豁免 26・四字以下不判 14）")

print(u"\n== 丁・負測（以舊稿四偽形＋盯形一枚植入副本，重跑本尺，須逐枚點名報紅）==")
if _os.environ.get(u"HL184_NEG_CHILD"):
    print(u"  （子進程：跳過負測，防遞歸）")
else:
    NEG = [(u"起殺心斷其命", POS[u"殺"], u"答言「**殺心**」", u"⑥殺心歸真"),
           (u"我今天要吃雜味美食", POS[u"雜"], Q(u"我今欲得雜食", True), u"③a 雜食歸真"),
           (u"佛在菴婆羅村", POS[u"龍"], u"佛在支陀國", u"④a 地名從律"),
           (u"問訊瓶沙王", POS[u"王"], u"問訊洴沙王", u"⑦洴沙從底本"),
           (u"商賈當面（" + chr(0x540E) + u"）回敬", POS[u"雜"], u"商賈當面回敬",
            u"盯形 WATCH")]
    import subprocess
    import tempfile
    tmp = tempfile.mkdtemp(prefix=u"hl184neg_")
    cp = _os.path.join(tmp, _os.path.basename(HP.SRC))
    t2 = T
    for fake, n, real, tag in NEG:
        assert real in line(n), u"負測之錨不在：%s" % real
        t2 = t2.replace(real, fake, 1)
    io.open(cp, "w", encoding="utf-8", newline=u"").write(t2)
    env = dict(_os.environ, HULAN_SRC=cp, HL184_NEG_CHILD=u"1")
    p = subprocess.run([sys.executable, u"-X", u"utf8", _os.path.abspath(__file__)],
                       env=env, capture_output=True)
    out = p.stdout.decode("utf-8", "replace")
    reds = set(re.findall(u"✗ ([^｜]+)｜", out))
    want = {tag for _f, _n, _r, tag in NEG}
    print(u"  子進程 rc=%d（須 1）｜報紅 %d 目" % (p.returncode, len(reds)))
    for tag in sorted(want):
        print(u"    %s %s" % (u"逮" if tag in reds else u"失守", tag))
    chk(u"負測五植俱逮", want <= reds and p.returncode == 1,
        u"逮 %d/%d・rc %d" % (len(want & reds), len(want), p.returncode))
    chk(u"負測不誤傷", len(reds - want) == 0, u"旁及 %s" % sorted(reds - want)[:4])
    _os.remove(cp)
    _os.rmdir(tmp)

print(u"\n== 第 184 輪落地覆核：%d 合・%d 不合 ==" % (len(OK), len(BAD)))
if BAD:
    print(u"不合者：%s" % BAD)
print(u"全書 %d 行｜印面段落 %d・逾 320（除連綴豁免）%d｜附錄起 L%d｜案例 129｜章 21" % (
    len(L), len(cen), len(ov), apx + 1))
sys.exit(1 if BAD else 0)