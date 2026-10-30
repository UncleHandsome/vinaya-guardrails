# -*- coding: utf-8 -*-
"""第 98 輪：化地部鏡像第三批（尼戒五處）——摩觸範圍・八事成重・治腰燒隱・割癰程序・廁坑・離本處。
用法：python -X utf8 _work/fix98.py [--go]
"""
import io
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "_work"))
import hulan_path as HP
import wufen

GO = u"--go" in sys.argv
NL = u"\r\n"
BOOK = HP.SRC
raw0 = io.open(BOOK, encoding="utf-8", newline=u"").read()
raw = raw0
LOG = []


def box(tag, quotes, text):
    for q in quotes:
        assert wufen.has(q), u"%s：五分律無據｜%s" % (tag, q[:30])
    LOG.append(tag)
    return text


def ins_before(tag, heading, text):
    """插於下一案例題之前（即上一案之末、分隔線之前）。"""
    global raw
    old = NL + u"---" + NL + NL + heading
    assert raw.count(old) == 1, u"%s：錨 %d" % (tag, raw.count(old))
    raw = raw.replace(old, NL + NL + text + NL + NL + u"---" + NL + NL + heading)


Q1 = u"若比丘尼欲盛變心，受男子種種摩觸，髮際已下、膝已上、肘已後，是比丘尼得波羅夷，不共住"
Q1b = u"若犯七事，雖已隨悔，後犯一事滿八，亦成波羅夷"
B1 = box(u"摩觸・八事", [Q1, Q1b],
    u"> **【化地部鏡像·摩觸之界與滿八】** 同一道牆，化地部把尺寸與計數都寫得更死。"
    u"摩觸之界，本律作「腋已下、膝已上」，彼作「" + Q1 + u"」——後肘與髮際俱入界內；"
    u"八事成重，本律云「犯此八事故」，彼更補一句：「" + Q1b + u"」——"
    u"七事各悔，不能沖銷第八件：**牆的高度可量，牆的記數不可賴。**")
ins_before(u"摩觸・八事", u"#### 案例二：第七、八波羅夷·覆藏重罪與隨順被舉", B1)

Q2 = u"諸比丘尼以繩纏腰，欲使細好，生愛欲心"
Q2b = u"若比丘尼燒隱處毛，波逸提"
B2 = box(u"治腰・燒隱", [Q2, Q2b],
    u"> **【化地部鏡像·束腰與燒毛】** 身體修飾的兩種極端，化地部各有專條。"
    u"一為束腰：「" + Q2 + u"」；一為除毛：「" + Q2b + u"」——"
    u"本律此二事散在塗摩、莊嚴具諸條之間；彼則各自立戒。"
    u"兩典合看，可知防的不是美，是**以肉體為作品的那一念**。")
ins_before(u"治腰・燒隱", u"#### 案例三：空間密閉與男女獨處之階梯阻斷", B2)

Q3 = u"若欲令男子治病，應打犍稚集僧，來在病人前，然後衣裹身體，唯留可應治處"
B3 = box(u"割癰程序", [Q3],
    u"> **【化地部鏡像·割癰入手術室】** 本律於此只禁「不白眾輒使男子破裹」；"
    u"化地部則把它寫成一紙手術規程：「" + Q3 + u"」——"
    u"敲鐘集僧是見證，衣裹身體是洞巾，唯留患處是切口。"
    u"兩千五百年前，防暴的程序已經長成了後世手術室的樣子。")
ins_before(u"割癰程序", u"#### 案例四：外部治安、視覺防暴與門禁工程", B3)

Q4 = u"不應深作廁坑，極深聽捲手一肘，小作口"
B4 = box(u"廁坑深度", [Q4],
    u"> **【化地部鏡像·廁坑一肘】** 排泄之事，本律管「生草」與「看牆外」；"
    u"化地部更管到土木規格：「" + Q4 + u"」——"
    u"坑不得深過一肘、口須小：既是衛生，也是防人於此滅跡。"
    u"**有些罪，是靠改圖紙斷掉的。**")
ins_before(u"廁坑深度", u"#### 案例七：共住心理學：邊緣人格、搶位卡位與冷暴力", B4)

Q5 = u"若比丘尼畜弟子，不自將、不使人將，離本處五六由旬，波逸提"
B5 = box(u"離本處", [Q5],
    u"> **【化地部鏡像·離本處五六由旬】** 准入之後，化地部再管一步："
    u"「" + Q5 + u"」——新度弟子須帶離本鄉五六由旬（數百里），"
    u"否則波逸提。本律無此條；其意卻與本書所論「切斷舊識男子的騷擾與人情糾葛」同一副心腸："
    u"**換一個環境，比發一百個願有用。**")
ins_before(u"離本處", u"#### 案例三：招募腐敗、資格造假與權力尋租防堵", B5)

print(u"共 %d 刀" % len(LOG))
for t in LOG:
    print(u"  " + t)
L0, L1 = raw0.split(NL), raw.split(NL)
print(u"行 %d → %d｜B %d → %d" % (len(L0), len(L1), len(raw0.encode()), len(raw.encode())))
if not GO:
    print(u"（乾跑：未寫檔）")
    sys.exit(0)
bk = HP.bakpath(u"98")
io.open(bk, "wb").write(raw0.encode("utf-8"))
io.open(BOOK, "wb").write(raw.encode("utf-8"))
chk = io.open(BOOK, "rb").read().decode("utf-8")
assert chk == raw
print(u"已入冊｜備份 %s｜回讀全等" % os.path.relpath(bk, HP.ROOT))
