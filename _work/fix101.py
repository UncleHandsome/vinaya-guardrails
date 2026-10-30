# -*- coding: utf-8 -*-
"""第 101 輪：化地部鏡像第六批（收尾）——反教調象・忽起長者・空三昧。"""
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


Q1 = u"語進而退，語退而進，語坐而立，語立而坐，作如是等反教調象"
B1 = box(u"反教調象", [Q1],
    u"> **【化地部鏡像·反教調象】** 《五分律》卷第二十五載提婆達多前世本生："
    u"其師知弟子將反，七日之內教象「聽反話」——「" + Q1 + u"」。及至王前，叛者號令全數失靈。"
    u"本律不記此本生；化地部以此示：**奪權者借用正統的技術，制之者改的是底層的語法。**")
ins_before(u"反教調象", u"#### 案例六：第十二、第十三僧殘·污家與不受諫", B1)

Q2 = u"瓶沙王復拜為大臣，一日之中，蔚然富貴，國人號為忽起長者"
B2 = box(u"忽起長者", [Q2],
    u"> **【化地部鏡像·忽起長者】** 供養之另一端，化地部記了一個暴富故事：貧者傾其工錢設食供僧，"
    u"適逢商隊求購，一日之間「" + Q2 + u"」；此人自此頻頻設宴邀僧。佛因制「數數食」。"
    u"本律不記其人；化地部以此示：**新貴請客，請的常不是僧，是身分。**")
ins_before(u"忽起長者", u"#### 案例九：生理急煞車與產權純潔", B2)

Q3 = u"空三昧是大人法"
B3 = box(u"空三昧", [Q3],
    u"> **【化地部鏡像·空三昧】** 七百結集的前夜，化地部留下一段問答：一切去與離婆多同室，"
    u"竟夜坐禪；後夜相問所入，一答慈心三昧，一答空三昧——前者評為麁定，後者歎曰「" + Q3 + u"」。"
    u"本律不記此對話；化地部以此示：**結集律藏的那一代人，辯的是法，比的是定，不是位次。**")
ins_before(u"空三昧", u"### 五、 結語與過渡：小戒不可捨的終極秘密", B3)

print(u"共 %d 刀" % len(LOG))
for t in LOG:
    print(u"  " + t)
L0, L1 = raw0.split(NL), raw.split(NL)
print(u"行 %d → %d｜B %d → %d" % (len(L0), len(L1), len(raw0.encode()), len(raw.encode())))
if not GO:
    print(u"（乾跑：未寫檔）")
    sys.exit(0)
bk = HP.bakpath(u"101")
io.open(bk, "wb").write(raw0.encode("utf-8"))
io.open(BOOK, "wb").write(raw.encode("utf-8"))
chk = io.open(BOOK, "rb").read().decode("utf-8")
assert chk == raw
print(u"已入冊｜備份 %s｜回讀全等" % os.path.relpath(bk, HP.ROOT))
