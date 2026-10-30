# -*- coding: utf-8 -*-
"""第 99 輪：化地部鏡像第四批——波羅夷羯磨・舉重不取・五大賊・四種含消藥。"""
import io
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "_work"))
import hulan_path as HP
import wufen

GO = u"--go" in sys.argv
CR, LF = chr(13), chr(10)
NL = CR + LF
BOOK = HP.SRC
raw0 = io.open(BOOK, encoding="utf-8", newline=u"").read()
raw = raw0
LOG = []


def box(tag, quotes, text):
    for q in quotes:
        assert wufen.has(q), u"%s 五分律無據：%s" % (tag, q[:26])
    LOG.append(tag)
    return text


def ins_before(tag, heading, text):
    global raw
    old = NL + u"---" + NL + NL + heading
    assert raw.count(old) == 1, u"%s 錨 %d" % (tag, raw.count(old))
    raw = raw.replace(old, NL + NL + text + NL + NL + u"---" + NL + NL + heading)


Q1 = u"我某甲比丘犯婬即生悔不覆藏今從僧乞波羅夷羯磨願僧與我波羅夷羯磨"
B1 = box(u"波羅夷羯磨", [Q1],
    u"> **【化地部鏡像·波羅夷羯磨】** 斷頭罪有沒有例外？《五分律》給了唯一的一個："
    u"難提比丘坐禪遭魔女所嬈、事後悲悔發露，佛令僧與之作「波羅夷羯磨」——其乞詞曰：「" + Q1 + u"」。"
    u"此羯磨不復其位，卻留其形：不共住、不共說戒，終身不得受大僧所授之食。"
    u"本律無此法；化地部以此示一件事——**法不可回，人不可棄。**")

Q2 = u"若舉時重，不應取"
B2 = box(u"舉重不取", [Q2],
    u"> **【化地部鏡像·舉重不取】** 糞掃衣之拾，化地部加了一道體感防呆："
    u"有人以布裹金銀藏於糞堆，比丘不察拾之，遂被官府以贓論。佛因而制：「" + Q2 + u"」——"
    u"不教你辨內容，只教你信手臂：**異常之重，即異常之禍。**")

Q3 = u"此第五賊名為一切世間天人魔梵沙門婆羅門中之最大賊"
B3 = box(u"五大賊", [Q3],
    u"> **【化地部鏡像·五賊之最】** 大妄語何以最重？《五分律》把它排進五賊之末而論其罪最上："
    u"「" + Q3 + u"」——前四賊劫財，此一賊劫信；財可償，信一失則人天眼滅。"
    u"本律此案亦言「最上大賊」，兩典用詞如一，非本書之創。")

Q4 = u"若比丘病得服四種含消藥：酥、油、蜜、石蜜，一受乃至七日"
B4 = box(u"四種含消藥", [Q4],
    u"> **【化地部鏡像·四種含消藥】** 七日藥之目，本律作五種（酥、油、生酥、蜜、石蜜），"
    u"化地部作四種：「" + Q4 + u"」——無生酥。一味之差，兩部之目遂異；"
    u"讀律者遇部派異文，當知**名相之差常先於教義之差**。")

ins_before(u"波羅夷羯磨", u"#### 案例二：第二波羅夷·盜戒——一座赤色如火的瓦屋，與王法裡的五錢", B1)
ins_before(u"舉重不取", u"#### 案例三：第三波羅夷·殺戒——魔站在水上，稱讚他「度不度者」", B2)
ins_before(u"五大賊", u"### 四、 未制之前：佛陀為什麼不預先結戒", B3)
ins_before(u"四種含消藥", u"#### 案例十八：斷僧物自入己戒（第30條）——懸於無間地獄刀尖之上的全章大收尾", B4)

print(u"共 %d 刀" % len(LOG))
for t in LOG:
    print(u"  " + t)
L0, L1 = raw0.split(NL), raw.split(NL)
print(u"行 %d → %d｜B %d → %d" % (len(L0), len(L1), len(raw0.encode()), len(raw.encode())))
if not GO:
    print(u"（乾跑：未寫檔）")
    sys.exit(0)
bk = HP.bakpath(u"99")
io.open(bk, "wb").write(raw0.encode("utf-8"))
io.open(BOOK, "wb").write(raw.encode("utf-8"))
chk = io.open(BOOK, "rb").read().decode("utf-8")
assert chk == raw
print(u"已入冊｜備份 %s｜回讀全等" % os.path.relpath(bk, HP.ROOT))
