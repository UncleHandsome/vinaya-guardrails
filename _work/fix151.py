# -*- coding: utf-8 -*-
"""第 151 輪・收修訂版第八批（短稱之層與靜默之改：甲類十六刀・廿三事）。

第 148 輪之靶取自修訂版『初版…今改』之自註，并以 12 字邊界只回查『準靶』——
本輪補其兩面未覆：**（一）短稱之層**（自註中短於 12 字者，如『一人不多、一人不少』）；
**（二）靜默之改**（修訂版刪了而未記其由，其刪語仍在我書者）。
兩層之候選再依第 145・148 輪之約分等：甲＝可以本地六部語料量其虛實者（本輪皆甲）；
乙＝情節增飾・贊歎修辭（俟明令）；丙＝他典不可核（149 輪凡例通約已收）。
律句俱以 corpslice 回切原檔實形（含律文自有標點），不從記憶重打；入刀前先驗連寫。
只改字句，不改結構、不刪場面。
用法：python -X utf8 _work/fix151.py [--go]
"""
import io
import os
import re
import sys
import hashlib

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, u"_work"))
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
import hulan_path as HP
import _tk
import corpslice as CS
import _simpdict as SD
try:
    import _simpmap as SM
except Exception:
    SM = None

MAP = dict(SD.MAP)
if SM is not None:
    MAP.update(SM.MAP)
CR = chr(13) + chr(10)
V = CS.V
Q = CS.Q

CUTS = [
    (535, u"分裂的三步處理",
     u"隔開坐、不准混、如草覆地", u"隔開坐、不准混、如法和合"),
    (911, u"曾降伏惡龍的大阿羅漢",
     u"這位威德蓋世、曾降伏惡龍的大阿羅漢", u"這位威德蓋世、曾降伏惡龍的尊者"),
    (1648, u"大臣出身",
     u"拘睒彌國優填王敬重大臣出身的尊者闡陀，主動提出包攬全額資金",
     u"拘睒彌國優填王與尊者闡陀是舊日密友（律作%s），王主動提出包攬全額資金"
     % V(u"優填王與尊者闡陀親友知識")),
    (1788, u"一人不多、一人不少",
     u"**律藏強制規定：現場必須雲集至少整整二十位清淨大僧（二十人僧），一人不多、一人不少，"
     u"且必須在白四羯磨中全票一致通過。**",
     u"**律藏強制規定：出罪須集滿二十位清淨大僧（二十人僧），且須白四羯磨全票一致通過。** "
     u"二十是下限而非定額——律制四人僧、五人僧、十人僧、二十人僧，前三者於「出罪」皆所不攝：%s"
     % V(u"是中二十人僧者，一切羯磨應作，況復過二十", True)),
    (1928, u"佛制三衣不離身",
     u"同修看見詢問：「佛制三衣不離身，此是誰衣？」彼答：「此六群比丘衣，是我親友寄我遊行人間，恐蟲壞故曬耳。」",
     u"同修看見詢問：%s彼答：%s" % (V(u"佛聽比丘畜三衣，不得長。此是誰衣", True),
                                    V(u"此六群比丘衣，是我親友寄我遊行人間，恐虫壞故曬耳", True))),
    (2177, u"如陶師賣瓦肆",
     u"居士憤怒痛斥其「如陶師賣瓦肆」。",
     u"居士憤怒痛斥：%s（彼「如陶師賣瓦肆處」之譏乃六群多畜好鉢事，別見第21條）。"
     % V(u"檀越雖施無厭，而受者應知足", True)),
    (2194, u"富商之母毘舍佉",
     u"富商之母毘舍佉遣婢女至精舍供齋，適逢暴雨，看見比丘們在雨中脫光衣服洗澡，婢女誤回報「寺裡全是一群裸形外道」。"
     u"佛陀因而開許比丘受持專用的「雨浴衣」。",
     u"居士婦毘舍佉母晨朝遣婢女至僧伽藍白時到，適逢暴雨，婢女看見比丘們在雨中裸露洗浴，回報主母，遂有「寺裡全是一群裸形外道」之誤。"
     u"佛陀因而應其所請，開許比丘受持專用的「雨浴衣」。"),
    (2336, u"此愚人內懷弊惡",
     u"佛陀集僧嚴詞呵責：「汝云何與外道論義不如時違反前語？此愚人內懷弊惡！」",
     u"佛陀集僧嚴詞呵責：「**%s……%s**」" % (Q(u"云何象力比丘！與梵志共論議"),
                                              Q(u"於眾中知而妄語耶", True))),
    (2396, u"賣酒婦",
     None,
     u"  * **阿那律夜宿婬女家（第4條）：** 尊者阿那律從舍衛國往拘薩羅國，路至一個沒有比丘住處的村莊，問誰能給他一處住，"
     u"聞彼有一婬女家，常於門屋下安止賓客。他在門屋下自敷草蓐、結加趺坐、繫念在前；其家婬女初夜、後夜兩度來勸，"
     u"說尊者形貌端正、可為她作夫，尊者默然不答、亦不觀視。彼女%s，尊者%s；彼女見之慚愧，連稱懺悔，"
     u"尊者為說法，彼%s，願為優婆夷。同修譏嫌：%s佛陀集僧、知而故問，依此結戒：%s——嚴禁比丘與婦女在同一室內過夜！"
     % (V(u"即脫衣來前捉之"), V(u"以神足力踊身在空中", True), V(u"諸塵垢盡得法眼淨", True),
        V(u"云何阿那律！與婦女同室宿耶", True), V(u"若比丘與婦女同室宿者，波逸提", True))),
    (2767, u"剛剛降伏惡龍的大阿羅漢",
     u"這位剛剛降伏惡龍的大阿羅漢", u"這位剛剛降伏惡龍的尊者"),
    (2777, u"從大阿羅漢到癩蛤蟆",
     u"**從大阿羅漢到癩蛤蟆的玩物：**", u"**從降龍尊者到癩蛤蟆的玩物：**"),
    (2777, u"連阿羅漢的大腦",
     u"既然連阿羅漢的大腦都無法抵擋乙醇的生化打擊", u"既然連得大定力者的神經都無法抵擋乙醇的生化打擊"),
    (2865, u"跋難陀比丘犯下了僧殘重罪",
     u"跋難陀比丘犯下了僧殘重罪",
     u"跋難陀比丘犯下了重罪（律但云%s，不云是僧殘是波逸提）" % V(u"我實犯如是如是罪")),
    (3403, u"而是啟動**「如草覆地」**",
     u"佛陀不對雙方進行第二輪政治清算，而是啟動**「如草覆地」**，推舉德高望重之長老宣讀和解宣言，"
     u"將爭端期間彼此所犯口過如厚草覆糞般一筆勾銷，僧伽終得如水乳般重新和合。",
     u"佛陀不為雙方作第二輪政治清算，只依律以一記白羯磨復會：%s——先料理其諍事、滅其僧塵垢，然後僧作和合布薩；"
     u"至若「如草覆地」，別是七滅諍之通法（見本章案例五），此案律文所記者如是。僧伽終得如水乳般重新和合。"
     % V(u"自今已去聽作白羯磨和合布薩")),
    (3591, u"八法的大阿羅漢阿難尊者",
     u"選派具備「能言、能受、能憶持、知善惡義」八法的大阿羅漢阿難尊者充任「使伴」",
     u"選派阿難尊者充任「使伴」（律記堪能充使者具八法，且歎%s）" % V(u"有如是八法，阿難盡能持")),
    (4970, u"大阿羅漢讖摩尼對她說", u"大阿羅漢讖摩尼對她說", u"讖摩比丘尼對她說"),
    (4970, u"大阿羅漢當場被陷害", u"大阿羅漢當場被陷害為盜賊教唆犯", u"讖摩尼當場被陷害為盜賊教唆犯"),
    (5214, u"供養大阿羅漢讖摩比丘尼", u"共同發願供養大阿羅漢讖摩比丘尼", u"共同發願供養讖摩比丘尼"),
    (5223, u"讖摩比丘尼貴為大阿羅漢",
     u"讖摩比丘尼貴為大阿羅漢，佛陀依然毫不留情地下達逐客令！",
     u"即便是讖摩比丘尼，佛陀也毫不留情地下達逐客令！"),
    (5393, u"挑選了五百位大阿羅漢", u"五百位大阿羅漢", u"五百位阿羅漢"),
    (5393, u"七葉窟五百結集", u"**「七葉窟五百結集」**", u"『七葉窟五百結集』"),
    (5397, u"當著五百位大阿羅漢的面", u"五百位大阿羅漢", u"五百位阿羅漢"),
    (5406, u"五百位大阿羅漢便必須", u"五百位大阿羅漢", u"五百位阿羅漢"),
    (5417, u"親見空性的大阿羅漢", u"的大阿羅漢", u"的阿羅漢"),
]

GO = u"--go" in sys.argv[1:]
raw = io.open(HP.SRC, encoding="utf-8", newline=u"").read()
L = raw.split(CR)
N0 = len(L)
print(u"【起】正本 %s 行・%d B・sha %s" % (N0, len(raw.encode("utf-8")),
                                         hashlib.sha256(raw.encode("utf-8")).hexdigest()[:12]))
print(u"【刀】%d 事・涉行 %d 行" % (len(CUTS), len(set(c[0] for c in CUTS))))

newL = list(L)
for ln, key, old, new in CUTS:
    assert 1 <= ln <= len(newL), u"行號越界 L%d" % ln
    line = newL[ln - 1]
    assert key in line, u"鑰不中 L%d｜%s" % (ln, key)
    if old is None:
        assert line.startswith(u"  * **阿那律夜宿"), u"整行刀之鑰不合 L%d" % ln
        newL[ln - 1] = new
    else:
        c = line.count(old)
        assert c == 1, u"舊文非唯一 L%d｜%d 見｜%s" % (ln, c, old[:30])
        b0 = line.count(u"「") - line.count(u"」")
        nl = line.replace(old, new)
        b1 = nl.count(u"「") - nl.count(u"」")
        assert b0 == b1, u"引號之balance變了 L%d｜%d→%d" % (ln, b0, b1)
        newL[ln - 1] = nl
CH = sorted(set(c[0] for c in CUTS))
print(u"【施刀】%d 事俱中・%d 行改" % (len(CUTS), len(CH)))

bad = []
for i in CH:
    l = newL[i - 1]
    if l.count(u"**") % 2:
        bad.append((u"粗體奇數", i, l[:70]))
    if u"\u30fb" in l:
        bad.append((u"禁形 U+30FB", i, l[:70]))
    sim = sorted(set(ch for ch in l if ch in MAP))
    for ch in sim:
        bad.append((u"簡形 U+%04X %s" % (ord(ch), ch), i, l[:70]))
    sp = [m.start() for m in re.finditer(u"\\*\\*", l)]
    for j in range(1, len(sp), 2):
        a, b = sp[j - 1], sp[j]
        if u"「**" in l[a:b] or u"**」" in l[a:b]:
            bad.append((u"粗體套粗體", i, l[max(0, a - 24):b + 24]))
    n = len(_tk.norm(re.sub(r"\s*", u"", l)))
    if n > 300:
        print(u"   提示・段落偏長 L%d（%d 字・hlannot 之閾 320）" % (i, n))
print(u"【檢】病 %d 事" % len(bad))
for t, i, s in bad:
    print(u"   %s｜L%d｜%s" % (t, i, s))

out = CR.join(newL)
for kw in (u"一人不多、一人不少", u"佛制三衣不離身", u"富商之母", u"賣酒婦", u"此愚人內懷弊惡",
           u"大臣出身", u"大阿羅漢", u"貴為", u"如陶師賣瓦肆"):
    print(u"   殘留・%-12s %d" % (kw, out.count(kw)))
print(u"【量】%s 行 → %s 行｜%d B → %d B" % (N0, len(newL), len(raw.encode("utf-8")),
                                            len(out.encode("utf-8"))))
if bad:
    print(u"停刀｜先平檢")
    sys.exit(1)
if not GO:
    print(u"（乾跑・未寫檔；加 --go 方入冊）")
    for i in CH:
        print(u"\n—— L%d ——\n%s" % (i, newL[i - 1]))
    sys.exit(0)

BK = HP.bakpath(u"r151")
io.open(BK, "wb").write(raw.encode("utf-8"))
io.open(HP.SRC, "wb").write(out.encode("utf-8"))
back = io.open(HP.SRC, encoding="utf-8", newline=u"").read()
assert back == out, u"覆讀不合"
print(u"【入冊】備份 %s｜覆讀同・行 %s・sha %s" % (
    os.path.basename(BK), len(newL), hashlib.sha256(out.encode("utf-8")).hexdigest()[:12]))
