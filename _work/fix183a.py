# -*- coding: utf-8 -*-
"""第 183 輪·刀甲：尼70 噉蒜案之缺文宣稱收窄＋因緣歸真＋本生回補。

病灶（自查所逮，非外路所指）：
  ① 「全段隻字未及蒜之藥性或情欲」——**假**。律之開緣明作三開：
     「或有如是病，以餅裹蒜食；若餘藥所不治，唯須服蒜差聽服；若塗瘡，不犯」，
     藥性之文明在段末。缺者唯「因緣與呵責之文」，故收窄其管轄，另立有式之帳記開緣。
  ② 「律記園主因貪無厭而斷供」——**假**。律作園主日給五枚、自入城賣蒜、守園者不敢與，
     尼遂拔盡一園；園主還見蒜盡而譏嫌，未嘗斷供。貪無厭者乃尼，非園主。
  ③ 「引來全城譏嫌」——律唯園主譏嫌＋諸尼呵責，無全城之文。
  ④ 本生（金羽之雁）乃律自設之定性，舊稿曾收（r10patch），179 輪壓縮後全書 0 見，今回補。
  ⑤ 標題「興欲之源」與「律之呵責不在蒜本身」自相矛盾，改「無厭之源」。

用法：python -X utf8 _work/fix183a.py [--go]
"""
import hashlib
import io
import os
import sys

_R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, _R)
sys.path.insert(1, os.path.join(_R, "_work"))
import hulan_path as HP
from corpslice import Q
import hlpara

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
GO = u"--go" in sys.argv
NL = u"\r\n"

S = {}
for k, v in ((u"日給", u"日給比丘尼人各五枚蒜"),
             (u"三日", u"此今日食、此明日食、此後日食"),
             (u"無厭足", u"此比丘尼無有慚愧、受無厭足"),
             (u"知足", u"正使檀越施與，猶應知足，況不見主而取盡"),
             (u"諸尼呵", u"汝等云何盡拔取他蒜并並噉持去不留遺餘"),
             (u"開緣", u"或有如是病，以餅裹蒜食；若餘藥所不治，唯須服蒜差聽服；若塗瘡，不犯"),
             (u"本生", u"以本貪愛故令金羽盡，更生白羽。今復愛故令蒜盡，更得貧窮"),
             (u"一念", u"我若得蒜便能食"),
             (u"藥開", u"若餘藥所不治，唯須服蒜差聽服")):
    S[k] = Q(v)
    print(u"Q %-6s → %s" % (k, S[k]))


def q(k):
    return u"「**" + S[k] + u"**」"


OLD1 = (u"  * **興欲之源（第70條）：** 毘舍離城外有一處蒜園，園主發心布施。偷羅難陀比丘尼食髓知味，"
        u"趁園主不在，竟指揮沙彌尼將整座園子成熟的大蒜拔光搜刮一空，引來全城譏嫌。"
        u"**須辨：律之呵責不在蒜本身。** 律記園主因貪無厭而斷供、居士譏嫌其「受取無厭」，"
        u"全段隻字未及蒜之藥性或情欲；「辛溫興陽」之說是後世醫學之談，本書不取為律意。"
        u"佛所制者，是**那一念「我若得蒜便能食」的無厭**。")
NEW1 = (u"  * **無厭之源（第70條）：** 毘舍離城外有一處蒜園，園主吩咐守園人" + q(u"日給") + u"。"
        u"偷羅難陀比丘尼食髓知味，趁園主入城賣蒜，竟指揮沙彌尼將整座園子的蒜拔取一空，"
        u"當場派定誰今天吃、誰明天吃——" + q(u"三日") + u"。園主還見蒜盡，譏嫌言："
        + q(u"無厭足") + q(u"知足") + u"；諸尼亦呵責：" + q(u"諸尼呵") + u"。" + NL
        + u"  * **須辨：律之呵責不在蒜本身。** 律於因緣與呵責隻字未及蒜之藥性或情欲；"
        u"「辛溫興陽」之說是後世醫學之談，本書不取為律意。藥性之開唯在病緣——律於開緣自許："
        + q(u"開緣") + u"，是病者之開，非謂蒜能興欲。佛所制者，是那一念" + q(u"一念") + u"的無厭；"
        u"律且自說本生以明之：園主昔為金羽之雁，日日落一羽以養其男女，男女伺而盡拔其羽，"
        + q(u"本生") + u"。")
OLD2 = u"防口之義在此，不在藥性。"
NEW2 = u"防無厭之義在此，不在藥性；藥性之開唯在病緣，律自許之。"

raw = io.open(HP.SRC, "rb").read()
h0 = hashlib.sha256(raw).hexdigest()
t = raw.decode("utf-8")
L = t.split(NL)
print(u"\n原檔 %d 行・%d B・sha %s" % (len(L), len(raw), h0[:12]))
for tag, a in ((u"OLD1", OLD1), (u"OLD2", OLD2)):
    n = t.count(a)
    print(u"%s 命中 %d（須 1）" % (tag, n))
    assert n == 1, tag
assert t.count(u"金羽") == 0 and t.count(u"興欲之源") == 1

t2 = t.replace(OLD1, NEW1, 1).replace(OLD2, NEW2, 1)
L2 = t2.split(NL)
print(u"新檔 %d 行（+%d）" % (len(L2), len(L2) - len(L)))
for i, l in enumerate(L2, 1):
    if u"無厭之源" in l or u"須辨：律之呵責" in l or u"防無厭之義" in l:
        print(u"  L%d｜粗體符 %d（須偶）｜%s" % (i, l.count(u"**"), l[:70]))
        assert l.count(u"**") % 2 == 0
        assert u"「「" not in l and u"」」" not in l
cen = hlpara.census(L2, hlpara.apx_of(L2))
ov = [(c, n) for c, n in cen if c > 320 and u"十一條如次" not in L2[n - 1]]
print(u"印面段落 %d・逾 320 者 %d %s" % (len(cen), len(ov), ov[:4]))
for c, n in cen:
    if u"無厭之源" in L2[n - 1] or u"須辨：律之呵責" in L2[n - 1] or u"防無厭之義" in L2[n - 1]:
        print(u"  受改之段 L%d：%d 字" % (n, c))
assert not ov, u"段長逾限"

if not GO:
    print(u"\n[乾跑] 未寫檔。加 --go 落刀。")
    sys.exit(0)

bak = HP.bakpath(u"r183a")
io.open(bak, "wb").write(raw)
io.open(HP.SRC, "wb").write(t2.encode("utf-8"))
rb = io.open(HP.SRC, "rb").read()
assert rb == t2.encode("utf-8"), u"回讀不合"
s = rb.decode("utf-8")
assert s.count(u"\r") == len(s.split(NL)) - 1 == s.count(u"\n"), u"CRLF 自證不合"
print(u"\n落刀成｜備份 %s" % bak)
print(u"今 %d 行・%d B・sha %s" % (len(s.split(NL)), len(rb), hashlib.sha256(rb).hexdigest()[:12]))