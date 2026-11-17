# -*- coding: utf-8 -*-
"""第 182 輪・刀丙：⑨⑩⑫⑭ 四案＋新尺所逮之舊病一樘（粗體相疊）。

⑨ 頁114：原句「第60條以下則轉入塔廟之制：不得為騎馬者說法…」冒號後所列全是說法之事，自撞；
   且「騎馬」「持杖」「刀劍」三形本地無據——律之實形作「不得為騎乘者說法」，說法一組凡八事
   （52 別宣・53〜59 但云「如上」），塔廟一組自第60條起（止宿・藏財物・著革屣入塔…）。
⑩ 案例七：引文「有四種淨地」本地在「藥揵度之二」之下，書之卷篇註卻作「房舍犍度」——篇題歸實。
⑫ 第二十一章：上文約「寫下結論並署名」，下文又戒「只口說、不落紙、不建檔」——所約者非一物，
   今立界說：決議之紀仍須留檔，所慎者唯自陳指過之書面（於世俗法為自認）。
⑭ 名相：阿濕婆（律 36 見）與阿濕鞞（律 1 見）並存於書，從律之多數形與本書成例統一為阿濕婆。
丙軸舊病：第十四章 L4149 外層粗體包內層粗體（172 輪所造，歷輪無尺管此），今退其外層。

用法：python -X utf8 _work/fix182c.py [--go]
"""
import os as _hp_os
import sys as _hp_sys

_ROOT = _hp_os.path.dirname(_hp_os.path.dirname(_hp_os.path.abspath(__file__)))
_hp_sys.path.insert(0, _ROOT)
_hp_sys.path.insert(1, _hp_os.path.join(_ROOT, "_work"))
import hulan_path as HP
import io
import os
import re
import sys
import hashlib
from corpslice import Q

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
GO = u"--go" in sys.argv
NL = u"\r\n"
BLK = NL + NL
raw = io.open(HP.SRC, "rb").read()
txt = raw.decode("utf-8-sig")

KEYS = [
    (u"反抄衣說法", u"故為反抄衣不恭敬無病人說法"),
    (u"騎乘說法", u"不得為騎乘者說法"),
    (u"塔中止宿", u"不得在佛塔中止宿"),
    (u"財物置塔", u"不得藏財物置佛塔中"),
    (u"革屣入塔", u"不得著革屣入佛塔中"),
    (u"五衣名次", u"此是僧祇支、此是覆肩衣"),
]
S = {}
for k, v in KEYS:
    S[k] = Q(v)
print(u"【法源】律句 %d 枚俱回切原檔實形" % len(S))
for k, v in KEYS:
    if S[k] != v:
        print(u"  ⚠ 形異｜%s｜檔實作『%s』" % (k, S[k]))

CUTS = []

# ══ ⑨・學法兩組各歸其位 ════════════════════════════════════
c9_old = (u"百眾學法中嚴格管束說法場合者，是戒本第52～59條這一組（律文合為一處，別宣者唯第52條；"
          u"其第6條「人坐己立故為說法」亦屬此類），第60條以下則轉入塔廟之制：不得為騎馬者說法、"
          u"不得為戴帽子覆頭者說法、不得為手持拐杖、手握刀劍者說法、"
          u"不得為居高臨下坐在高座而自己坐下座者說法！")
c9_new = (u"百眾學法中嚴格管束說法場合者，是戒本第52～59條這一組：別宣者唯第52條「"
          u"**" + S[u"反抄衣說法"] + u"**」；其相次七事，律各出其名而結曰『如上』——"
          u"衣纏頸、覆頭、裹頭、叉腰、著革屣、著木屐、騎乘——"
          u"其八事者，律之本文作「**" + S[u"騎乘說法"] + u"**」，各各冠一『除病』。"
          u"又有座次一組（人坐己立、人臥己坐、人在座己在非座、人在高坐己在下坐、人在前行己在後），"
          u"律列在塔廟諸制之後，立意同而序次異，故不與此八事同組。" + NL + NL +
          u"  第60條以下則轉入塔廟之制：「**" + S[u"塔中止宿"] + u"**」（除為守護故）、"
          u"「**" + S[u"財物置塔"] + u"**」（除為堅牢）、"
          u"「**" + S[u"革屣入塔"] + u"**」——**此皆供養處之戒，不復是說法之威儀**。"
)
CUTS.append((u"⑨・頁114 學法兩組各歸其位（騎乘非騎馬，塔廟非說法）", c9_old, c9_new))

# ══ ⑩・藥犍度之篇題 ════════════════════════════════════════
c10_old = u"（出《四分律》卷第四十三·房舍犍度，大正藏 T22n1428，頁874下。）"
c10_new = u"（出《四分律》卷第四十三·藥犍度，本地檔此段之上標作『藥揵度之二』；大正藏 T22n1428，頁874下。）"
CUTS.append((u"⑩・案例七之篇題自房舍歸藥（四種淨地實在藥揵度之二）", c10_old, c10_new))

# ══ ⑫・留檔與不落紙之界說 ═════════════════════════════════
c12_old = (u"且明定其紀錄不得用於考核與訴訟——無此保障，寧可不辦。")
c12_new = (u"且明定其紀錄不得用於考核與訴訟——無此保障，寧可不辦。"
           u"**此界說須與上文合讀**：上方所約『寫下結論並署名』者，是**決議之紀**（羯磨之現代形），"
           u"其事當留；此處所戒『不落紙』者，是**自陳與指過之單**（發露、自恣之現代形），"
           u"其文在俗有自認之險。一留一慎，兩句不相廢——**留的是決定，慎的是過失。**")
CUTS.append((u"⑫・第二十一章留檔與不落紙之界說", c12_old, c12_new))

# ══ ⑭・阿濕婆之名 ══════════════════════════════════════════
c14_old = u"（惡名昭彰的六群首領阿濕鞞、富那婆娑、般陀、樓醯那）"
c14_new = u"（惡名昭彰的六群首領阿濕婆、富那婆娑、般陀、樓醯那）"
CUTS.append((u"⑭・阿濕鞞從律之多數形統一為阿濕婆", c14_old, c14_new))

# ══ 丙軸所逮之舊病・外層粗體退 ═════════════════════════════
c15_old = (u"* **甚至在比丘只需持「三衣」的情況下，強制要求比丘尼必須持守「五衣」"
           u"（於三衣之外，別增『僧祇支』與『覆肩衣』二件——律中尼受戒次第歷數其衣作「**此是僧祇支、"
           u"此是覆肩衣**」；漢傳律家又以『厥修羅』當其下裙之名，此詞本律無文），"
           u"徹底封死體態暴露誘發狂徒犯罪的可能。**")
c15_new = (u"* 甚至在比丘只需持「三衣」的情況下，強制要求比丘尼必須持守「五衣」"
           u"（於三衣之外，別增『僧祇支』與『覆肩衣』二件——律中尼受戒次第歷數其衣作「"
           + u"**" + S[u"五衣名次"] + u"**」；漢傳律家又以『厥修羅』當其下裙之名，"
           u"此詞本律無文），徹底封死體態暴露誘發狂徒犯罪的可能。")
CUTS.append((u"丙軸舊病・第十四章外層粗體退位（內層逐字式樣留）", c15_old, c15_new))

bad = 0
for tag, a, _b in CUTS:
    n = txt.count(a)
    if n != 1:
        bad += 1
    print(u"【%s】命中 %d" % (tag, n))
print(u"判｜刀 %d 事・不中 %d" % (len(CUTS), bad))
assert bad == 0, u"有刀不中，未寫檔"

import _simpmap
import _simpdict
try:
    import pairsimp
    WATCH = set(pairsimp.WATCH)
except Exception:
    WATCH = set(u"后台干里面服沉")
SIMP = (set(_simpmap.MAP.keys()) | set(_simpdict.MAP.keys())) - WATCH
n_simp = 0
for tag, _a, b in CUTS:
    for ch in sorted({c for c in (tag + b) if c in SIMP} | {c for c in b if c in u"・"}):
        n_simp += 1
        print(u"✗【%s】禁形『%s』U+%04X" % (tag, ch, ord(ch)))
print(u"自查｜簡形與中黑 命中 %d" % n_simp)
assert n_simp == 0, u"新文有禁形，未寫檔"
QBK = chr(0x300C) + u"**"
for tag, _a, b in CUTS:
    if u"「「" in b or u"」」" in b:
        assert False, u"新文自帶重引號：%s" % tag
    if b.count(u"**") % 2:
        assert False, u"新文粗體不雙：%s" % tag
    for q in [i for i in range(len(b)) if b.startswith(QBK, i)]:
        if b[:q].count(u"**") % 2:
            assert False, u"新文粗體相疊：%s" % tag

if not GO:
    print(u"── 新文覆讀 ──")
    import hlpara
    for tag, _a, b in CUTS:
        print(u"  【%s】%d 字｜%s" % (tag, hlpara.cn(b), re.sub(u"\\s+", u"", b)))
    print(u"（試跑，未寫檔）")
    sys.exit(0)

bk = HP.bakpath(u"r182c")
io.open(bk, "wb").write(raw)
for tag, a, b in CUTS:
    txt = txt.replace(a, b, 1)
L2 = txt.split(NL)
assert txt.count(u"\r") == len(L2) - 1 == txt.count(u"\n"), u"CRLF 自證失敗"
body = txt.encode("utf-8")
if raw.startswith(b"\xef\xbb\xbf"):
    body = b"\xef\xbb\xbf" + body
io.open(HP.SRC, "wb").write(body)
assert io.open(HP.SRC, "rb").read() == body, u"回讀不合"
print(u"【書】%d 行｜%d B｜sha %s｜備檔 %s" % (
    len(L2), len(body), hashlib.sha256(body).hexdigest()[:12], os.path.basename(bk)))
import hlpara
apx0 = hlpara.apx_of(L2)
cen = hlpara.census(L2, apx0)
ov = [(c, n) for c, n in cen if c > 320 and u"十一條如次" not in L2[n - 1]]
print(u"覆量｜印面段落 %d・逾 320 字（除連綴豁免）%d 段" % (len(cen), len(ov)))
for c, n in ov:
    print(u"  長 L%-5d %d字｜%s" % (n, c, L2[n - 1][:44]))
