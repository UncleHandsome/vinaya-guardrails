# -*- coding: utf-8 -*-
"""第 146 輪・刀一〜三：修訂版對照表其餘三項之查證與整合。

乙一・與學（難提比丘）：今稿無（『與學』0 見），律中別記其事且歷數隨順行法 → 迎，補一段於第五章§一。
乙二・久住諸佛之名：今稿 L1240 誤——律以『毘婆尸・式・拘留孫・迦葉』為久住，『隨葉・拘那含牟尼』為不久住，
     而書中把拘留孫列入了不久住之pair；其引語『不為弟子廣說經法』亦非律句（律作『不廣為諸弟子說法……
     不結戒亦不說戒』）→ 迎，全句歸真。
乙四・『幾乎全份吻合』：篇聚・條次之核已做（合二百二十七），『制戒因緣』之同異則未逐篇校（兩部語言不同）
     → 收其範圍，如實標未校。
"""
import io
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, "_work"))
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
import hulan_path as HP
import _tk
import _simpmap as SM
import _simpdict as SD

MAP = dict(SD.MAP)
MAP.update(SM.MAP)
V = re.sub(r"[\s，。、：；「」『』！？（）〈〉《》…—－\-/]", u"", _tk.VINAYA)

Q4 = [
    u"何者等正覺修梵行佛法久住",
    u"毘婆尸佛式佛拘留孫佛迦葉佛此諸佛修梵行法得久住",
    u"隨葉佛拘那含牟尼佛法不久住",
    u"不廣為諸弟子說法",
    u"不結戒亦不說戒故諸弟子疲厭是以法不久住",
    u"都無覆藏心",
    u"僧今與難提比丘波羅夷戒白四羯磨",
    u"我難提比丘犯不凈行都無覆藏心今從僧乞波羅夷戒",
    u"與波羅夷戒已當事事隨順行之",
    u"不得授人具足戒不得與人依止不得畜沙彌",
    u"若與波羅夷戒比丘",
]
miss = [q for q in Q4 if q not in V]
print(u"語料自證｜《四分律》%d 形｜失 %s" % (len(Q4), u"、".join(miss) or u"無"))
assert not miss, u"停刀｜逐字之形不實"
print(u"否定之據｜『與學』%d・『學悔』%d（須俱 0）" % (V.count(u"與學"), V.count(u"學悔")))
assert V.count(u"與學") == 0 and V.count(u"學悔") == 0

K1_OLD = (u"佛陀在《四分律》開卷曾感嘆：過去有拘留孫佛、拘那含牟尼佛，因為「不為弟子廣說經法、不為弟子廣制戒律」，"
          u"導致佛陀涅槃之後，弟子們失去規矩，佛法在極短的時間內便在世間消亡；而迦葉佛則「廣說經法、廣制戒律」，"
          u"乃至佛陀入滅後，正法依然長久流傳。")
K1_NEW = (u"《四分律》中記舍利弗居靜處之一問：『何者等正覺修梵行，佛法久住？何者不久住？』佛所答並不談根器，只談有無制戒——"
          u"「毘婆尸佛、式佛、拘留孫佛、迦葉佛，此諸佛修梵行法得久住」；「隨葉佛、拘那含牟尼佛法不久住」，"
          u"其因是「不廣為諸弟子說法……不結戒亦不說戒，故諸弟子疲厭，是以法不久住」。"
          u"久住與不久住之別，不在教法的高下，而在有沒有留下一道可供後人續辦的規矩。")

K2_OLD = (u"僧團可以醫傷口，僧團無法讓頭長回來。所以律藏在此給出的不是刑罰，而是一紙**身分事實的宣告**："
          u"你仍是人，但你不再是比丘；而後者從來不是僧團的恩寵，它是你自己受戒時所立的條件。")
K2_NEW = (K2_OLD + u"\n\n"
          u"律中卻另記一事，恰是這條定義的邊界。難提比丘於死馬所行不淨，『都無覆藏心』，自請同學白佛；"
          u"世尊集僧告言：『**僧今與難提比丘波羅夷戒白四羯磨**。』——這一道羯磨不懺悔、不復位，"
          u"只是把一紙身分事實交由大眾三白而宣告（其乞詞曰：『我難提比丘犯不凈行，都無覆藏心，今從僧乞波羅夷戒』）。"
          u"羯磨既成，律文繼之曰「與波羅夷戒已，當事事隨順行之」，並歷數其隨順之法："
          u"「不得授人具足戒、不得與人依止、不得畜沙彌」，下及不得受清凈比丘禮拜迎逆、不得為僧說戒、不應受僧差使——"
          u"犯者仍在僧團之內，卻自此只盡義務、不享職權；若更犯，則應滅擯。"
          u"律之嚴，嚴在它連這個人往後如何被對待都先派定了；律之寬，寬在它沒有把這個人一併抹去。"
          u"（稱此制為『與學』或『學悔』，乃後世律家之名，此二形本律無文。）")

K3_OLD = u"其條文次第、防護罪相，乃至每一條戒背後所記載的「制戒因緣（Nidāna）」，幾乎全份吻合；"
K3_NEW = u"其條文次第與篇聚罪名幾乎全份吻合；因緣之文各從其本，兩部同異本書未逐篇校（其可校者惟條次，已核於下表）；"

CUTS = [(u"K1・久住諸佛歸真", K1_OLD, K1_NEW), (u"K2・與學入冊", K2_OLD, K2_NEW),
        (u"K3・吻合之說收範圍", K3_OLD, K3_NEW)]
raw = io.open(HP.SRC, "rb").read()
txt = raw.decode("utf-8-sig").replace("\r\n", "\n")
bad = []
for who, a, b in CUTS:
    n = txt.count(a)
    print(u"%-20s｜錨命中 %d｜段長 %d→%d" % (who, n, len(a), len(b)))
    if n != 1:
        bad.append((who, n))
NEW = u"".join(b for _w, _a, b in CUTS)
dots = NEW.count(u"\u30fb")
simp = sorted({c for c in NEW if c in MAP})
print(u"禁形｜U+30FB %d・簡形 %d 枚：%s" % (dots, len(simp), u"".join(simp) or u"無"))
if dots or simp:
    bad.append((u"字形", u"%d/%d" % (dots, len(simp))))
print(u"舊說殘影｜『拘留孫佛、拘那含牟尼佛，因為』%d・『不為弟子廣說經法』%d・『開卷曾感嘆』%d" % (
    txt.count(u"拘留孫佛、拘那含牟尼佛，因為"), txt.count(u"不為弟子廣說經法"), txt.count(u"開卷曾感嘆")))
if bad:
    print(u"校目｜病：%s，停刀" % bad)
    sys.exit(1)
print(u"校目｜俱中%s" % (u"（乾跑）" if u"--go" not in sys.argv else u""))
if u"--go" in sys.argv:
    t2 = txt
    for _w, a, b in CUTS:
        t2 = t2.replace(a, b, 1)
    out = t2.replace("\n", "\r\n").encode("utf-8")
    io.open(HP.bakpath(u"r146"), "wb").write(raw)
    io.open(HP.SRC, "wb").write(out)
    assert io.open(HP.SRC, "rb").read() == out, u"復讀不合"
    back = out.decode("utf-8-sig").replace("\r\n", "\n").split("\n")
    print(u"落刀｜行 %d→%d・位元組 %d→%d" % (raw.count(b"\r\n") + 1, len(back), len(raw), len(out)))
