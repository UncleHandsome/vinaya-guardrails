# -*- coding: utf-8 -*-
"""第 174 輪：三份長評可查者十一刀。
甲 導讀「四大防護」→五大（167 之遺）　乙 草覆糞喻之原創宣稱收限（註疏未收，不敢斷獨創）
丙 校核之底補《五分律》冊號　丁 同段梵巴混雜　戊 凡例增程序之名從巴
己 微型道場補四人僧前置　庚 一事不二罰補階梯遞進之辨　辛 五錢補比例原則
壬 十二歲受具補人道庇護之辨　癸 受眾表述收周延　子 十一章題記加中性標記
用法：python -X utf8 _work/fix174.py [--go]
"""
import os as _hp_os, sys as _hp_sys; _hp_sys.path.insert(0, _hp_os.path.dirname(_hp_os.path.dirname(_hp_os.path.abspath(__file__)))); import hulan_path as HP  # hulan-path
import io
import os
import re
import sys
import hashlib

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = _hp_os.path.dirname(_hp_os.path.dirname(_hp_os.path.abspath(__file__)))
GO = u"--go" in sys.argv
NL = u"\r\n"
raw = io.open(HP.SRC, "rb").read()
L = raw.decode("utf-8-sig").split(NL)
n0 = len(L)

REP = [
    (u"甲・導讀矩陣數歸今制",
     u"兩章第二節各立四大防護之矩陣表",
     u"兩章第二節各立五大防護板塊之矩陣表"),
    (u"乙・草覆糞喻不敢斷獨創",
     u"乃本書設喻以明其效（律未及糞穢之文）。",
     u"乃本書設喻以明其效——四分但作「猶如草覆」，未及糞穢；本地巴利律之滅諍犍度亦無此喻"
     u"（糞與草未嘗同段），然註疏之書本地未收、未及覆核，故不敢斷此像為獨創。"),
    (u"丙・校核之底補五分律（冊號自 wufen.py 法源核得）",
     u"比較之業既不止一面，校核之底亦俱已入冊為尺：說一切有部《十誦律》",
     u"比較之業既不止一面，校核之底亦俱已入冊為尺：彌沙塞部（化地部）《五分律》"
     u"（大正藏 T22n1421，三十卷）、說一切有部《十誦律》"),
    (u"丁・同段梵巴混雜（該段論戒本條名，從巴）",
     u"「突吉羅（Duṣkṛta，惡作）」",
     u"「突吉羅（Dukkaṭa，惡作）」"),
    (u"戊・凡例增程序之名從巴",
     u"二語同形者（如 Kālā）不強標其一。",
     u"程序之名（別住 Parivāsa、摩那埵 Mānatta）以與戒本條名同科，亦從巴利；"
     u"二語同形者（如 Kālā）不強標其一。"),
    (u"己・微型道場須先具四人（起点非只終點）",
     u"故僧數不具之處，得集結鄰近道場之大僧，或由行者前往足數之清淨大寺請求出罪——此係本書據律意之推衍，非律之明文。",
     u"然須先辨一事：**所缺者不止於終點**。與別住、與摩那埵皆四人僧羯磨，"
     u"服刑期間又須日日向清淨僧發露、不得獨處無僧處過夜；故一師一徒或二三眾之處，"
     u"**連服刑之資格亦無從合法開啟**，非徒末後出罪無門。是以僧數不具者，"
     u"當於**起點**即謀集結鄰近道場之大僧，或遷往足數之清淨大寺，自與別住起全程如法而行；"
     u"若但於出罪之日湊足二十人，其前之別住摩那埵仍不如法——此係本書據律意之推衍，非律之明文。"),
    (u"庚・一事不二罰須辨階梯遞進",
     u"同一過失一旦經如法裁決，不得層層疊加、反覆動用不同刑種進行政治清算。",
     u"同一過失一旦經如法裁決，不得層層疊加、反覆動用不同刑種進行政治清算。"
     u"**然此非謂處分永不升級**：僧團之羯磨本是矯正而非報應，受呵責羯磨已而頑劣不改者，"
     u"律聽轉作依止乃至擯出——那是**新的事實（不改悔）引新的處分**，非就同一事重罰。"
     u"所禁者，是無新違犯而徒以私怨重複開會折磨其人。"),
    (u"辛・五錢：死刑線非起訴線",
     u"或『入於重罪之財產損害標準』，作為波羅夷斷頭死罪之實務警戒線；不及此數者，依偷蘭遮或下罪論處。）",
     u"或『入於重罪之財產損害標準』，作為波羅夷斷頭死罪之實務警戒線；不及此數者，依偷蘭遮或下罪論處。"
     u"**然此比附須守比例**：律中之問是「幾許物應死」，乃**死刑之線**，非今日公訴之起訴線；"
     u"現代多數法域竊盜之立案門檻極低，若逕以其數當斷頭之界，則微罪而失僧格，輕重失衡。"
     u"故所取者當為**該法域竊盜罪之加重（重罪）門檻**，而非最低立案之數。）"),
    (u"壬・十二歲受具：人道庇護非盡善之制",
     u"對於這類「有過性經驗與婚姻生活」的女子，佛陀同樣要求必須「二歲學戒」，滿十二歲方得受具足戒，絕不因其成熟而跳過考驗。",
     u"對於這類「有過性經驗與婚姻生活」的女子，佛陀同樣要求必須「二歲學戒」，滿十二歲方得受具足戒，絕不因其成熟而跳過考驗。"
     u"**然此制須兩面讀**：十歲而嫁、見棄於夫家者，在當時社會幾無生路，此開許首先是**人道之庇護**；"
     u"而以今日之法眼觀之，令十二歲之童承擔終身具足戒之責與僧中表決之權，"
     u"實為**行為能力未足而責任已全**。本書記其救人之切，亦記其時代之限，不以風控之名盡掩其殘酷。"),
    (u"癸・受眾表述收周延",
     u"**按：此書是寫給未受戒的人看的——這條代價須自己先說。**",
     u"**按：此書主要是寫給未受戒的人看的——這條代價須自己先說。**"
     u"（出家眾與律學研习者亦在讀者之列，見上之導讀；然本書之取徑與擔當，是為門外之人而設。）"),
]
for tag, a, b in REP:
    hit = [i for i, s in enumerate(L) if a in s]
    assert len(hit) == 1, (tag, hit)
    i = hit[0]
    L[i] = L[i].replace(a, b)
    print(u"【%s】L%d" % (tag, i + 1))

# 癸之簡形自正
i = next(k for k, s in enumerate(L) if u"律學研习者亦在讀者之列" in s)
L[i] = L[i].replace(u"律學研习者", u"律學研習者")

# ── 子・十一章無署名題記加中性標記（不稱「自題」以免誤標經典之偈） ──────
MARK = u"（本書題記，非經律逐字之文）"
n_mark = 0
for i, s in enumerate(L):
    m = re.match(u"^# (第[一二三四五六七八九十]+章)", s)
    if not m:
        continue
    j = i + 1
    while j < len(L) and not L[j].startswith(u">"):
        j += 1
    k = j
    while k < len(L) and (L[k].startswith(u">") or not L[k].strip()):
        k += 1
    blk = [x for x in range(j, k) if L[x].strip()]
    if not blk or any(u"——" in L[x] for x in blk):
        continue
    last = blk[-1]
    assert MARK not in L[last]
    tail = u"  " if L[last].endswith(u"  ") else u""
    L[last] = L[last].rstrip() + MARK + tail
    n_mark += 1
    print(u"【子・題記標記】%s L%d" % (m.group(1), last + 1))
assert n_mark == 11, n_mark

out = NL.join(L)
assert out.count(u"\r") == len(L) - 1 == out.count(u"\n"), u"CRLF 自證失敗"
assert u"四大防護之矩陣表" not in out
assert u"Duṣkṛta" not in out
body = out.encode("utf-8")
if raw.startswith(b"\xef\xbb\xbf"):
    body = b"\xef\xbb\xbf" + body
print(u"【書】%d → %d 行｜%d B｜sha %s" % (n0, len(L), len(body), hashlib.sha256(body).hexdigest()[:12]))
if GO:
    bk = HP.bakpath(u"r174")
    io.open(bk, "wb").write(raw)
    io.open(HP.SRC, "wb").write(body)
    assert io.open(HP.SRC, "rb").read() == body
    print(u"已寫入；備檔 %s" % os.path.basename(bk))