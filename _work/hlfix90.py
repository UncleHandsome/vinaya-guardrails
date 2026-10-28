# -*- coding: utf-8 -*-
"""第 90 輪（外路第卅七報）：修稿殘跡一・語意收束二・名相異形注二・法理一句。
用法：python -X utf8 _work/hlfix90.py [--go]
"""
import io
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import hulan_path as HP

GO = u"--go" in sys.argv
NL = u"\r\n"
BOOK = HP.SRC
raw0 = io.open(BOOK, encoding="utf-8", newline=u"").read()
raw = raw0
EDITS = []


def rep(tag, old, new, n=1):
    global raw
    c = raw.count(old)
    assert c == n, u"%s：命中 %d（期 %d）" % (tag, c, n)
    raw = raw.replace(old, new)
    EDITS.append((tag, len(new) - len(old)))


# 一、修稿殘跡（p95）：『上一版』云云乃作者自校筆記，讀者見之出戲
rep(u"修稿殘跡",
    u"本案徹底澄清了上一版將第53條誤植為瞋恚暴力的錯誤。",
    u"本案徹底澄清了一種常見的誤讀：把第53條歸入瞋恚暴力。")

# 二、p202 捨墮之收束：冷卻只止其未生，真捨墮另立一句
rep(u"捨墮收束",
    u"現代版的捨墮法當別有其一——定期捨出不用的衣物器具。",
    u"冷卻只止其未生；真正的現代捨墮，當別有其一——定期把家中逾旬不用的衣物器具捨出、捐贈清空。")

# 三、p185 三疊破折號拆句（哪句是律文、哪句是史家語，一眼可辨）
rep(u"分張拆句",
    u"而『長老不退轉，教團遂分上座、大眾兩系』——即佛教史通說之『根本分裂』——這一路判語出自後世史家與部派之書，非此段之文，本書不作律據。",
    u"而『長老不退轉，教團遂分上座、大眾兩系』，即佛教史通說之『根本分裂』。須辨：這一路判語出自後世史家與部派之書，非此段之文，本書不作律據。")

# 四、『㥲』首見加注（大正藏原形，非錯字；全書 8 見，餘處作瞋）
rep(u"㥲注",
    u"> **【第9條 條文】：** 若比丘以㥲恚故，於異分事中取片，非波羅夷比丘以無根波羅夷法謗，欲壞彼清淨行。彼於異時若問、若不問，知是異分事中取片，是比丘自言：「我㥲恚故作是語。」作是語者，僧伽婆尸沙。",
    u"> **【第9條 條文】：** 若比丘以㥲恚故，於異分事中取片，非波羅夷比丘以無根波羅夷法謗，欲壞彼清淨行。彼於異時若問、若不問，知是異分事中取片，是比丘自言：「我㥲恚故作是語。」作是語者，僧伽婆尸沙。"
    + NL + NL +
    u"（按：『㥲』即『瞋』字，律文原形如此，本書引文存其舊，讀者不必疑為二字。）")

# 五、『磔手』首見加注（律文異形，同『搩手』）
rep(u"磔手注",
    u"> **【第110條 條文】：** 若比丘尼作如是意：『遮比丘尼僧不出迦絺那衣，欲令久得五事放捨。』波逸提。",
    u"> **【第110條 條文】：** 若比丘尼作如是意：『遮比丘尼僧不出迦絺那衣，欲令久得五事放捨。』波逸提。"
    + NL + NL +
    u"（按：本條『磔手』即他篇之『搩手』，律文異形，同指一手之量。）")

# 六、不犯三句之現代法理一句（p42）：痛惱所纏近於期待不可能
rep(u"期待不可能",
    u"行為時處於極端痛苦之下（痛惱所纏）",
    u"行為時處於極端痛苦之下（痛惱所纏；今語近『期待不可能』）")

print(u"共 %d 刀" % len(EDITS))
for t, d in EDITS:
    print(u"  %-10s %+5d 字" % (t, d))
L0 = raw0.split(NL)
L1 = raw.split(NL)
print(u"行數 %d → %d（%+d）" % (len(L0), len(L1), len(L1) - len(L0)))
if not GO:
    print(u"（乾跑：未寫檔）")
    sys.exit(0)
bk = HP.bakpath(u"90")
io.open(bk, "wb").write(raw0.encode("utf-8"))
io.open(BOOK, "wb").write(raw.encode("utf-8"))
chk = io.open(BOOK, "rb").read().decode("utf-8")
assert chk == raw, u"回讀不等！備份 %s" % bk
print(u"已入冊｜備份 %s｜回讀全等" % os.path.relpath(bk, HP.ROOT))
