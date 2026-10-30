# -*- coding: utf-8 -*-
"""第 100 輪：化地部鏡像第五批——澤枯羹・自宮量刑與七日試看・准入三則・尼戒營生。"""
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


def ins_after_case(tag, case_prefix, text):
    """插於該案例（含其剖析）之末、下一案例之前。"""
    global raw
    L = raw.split(NL)
    i = next((k for k, l in enumerate(L) if l.startswith(case_prefix)), None)
    assert i is not None, tag
    j = next((k for k in range(i + 1, len(L)) if L[k].startswith(u"#### ")), None)
    assert j is not None, tag
    nxt = L[j]
    ins_before(tag, nxt, text)


Q1 = u"食油者有力，食酥者有色；若食澤枯羹，無力況有色"
B1 = box(u"澤枯羹", [Q1],
    u"> **【化地部鏡像·澤枯羹】** 供養之席亦有階級。《五分律》記羅睺羅隨眾受請，"
    u"上座得酥羹、次座得油羹，末座只得殘渣菜湯；童子食已作偈：「" + Q1 + u"」"
    u"舍利弗聞之，至屏處吐其所食。本律不記此段；化地部以此示："
    u"**餐桌上的次序，就是組織圖的第一次排練。**")
ins_after_case(u"澤枯羹", u"#### 案例七：特權、小灶與派系萌芽", B1)

Q2 = u"若截頭及半，突吉羅；若都截，偷羅遮；若去一卵，偷羅遮；若去兩卵，應滅擯"
Q2b = u"從今受戒不相識者，應七日試看"
B2 = box(u"自殘與試看", [Q2, Q2b],
    u"> **【化地部鏡像·身與人的兩道門檻】** 受戒之門，化地部先量身再量人。"
    u"量身者：自宮依其所截分四等——「" + Q2 + u"」；"
    u"量人者：「" + Q2b + u"」——不相識者先觀察七日，再談得戒與否。"
    u"本律於此二者皆無明文；兩典合看，**准入之法，先看身體是否完整，再看來歷是否可查。**")
ins_after_case(u"自殘與試看", u"#### 案例十三：十三難與十六遮", B2)

Q3 = u"時有一婬女名半迦尸，於正法律出家，欲往阿練若住處受具足戒"
Q3b = u"若離懷抱，應與比丘令出家；若不欲令出家，應與親親養令長成"
B3 = box(u"准入三則", [Q3, Q3b],
    u"> **【化地部鏡像·准入之例外】** 門檻之外，化地部另備活口。"
    u"一為路險：「" + Q3 + u"」——賊伺於道，佛聽遣使遙為受戒；"
    u"二為已生：「" + Q3b + u"」——孕後產子者不逐，差一尼共哺，長成而後歸俗或出家。"
    u"本律只禁「度孕婦」於前，化地部補「既生之後」於後：**防患於未然，亦救人於已然。**")
ins_after_case(u"准入三則", u"#### 案例一：僧團准入風控Ⅰ", B3)

Q4 = u"有諸比丘尼出息，多人譏呵，佛言：不應爾，犯者偷羅遮"
Q4b = u"有諸比丘尼畜婬女坐肆賃之，多人譏呵，佛言：不應爾，犯者偷羅遮"
B4 = box(u"尼戒營生", [Q4, Q4b],
    u"> **【化地部鏡像·四種營生】** 經濟獨立之底線，化地部列為四禁："
    u"「" + Q4 + u"」；「" + Q4b + u"」；此外壓油出賣、躂脚懸繩之戲，並禁。"
    u"本律但禁「學世俗技術以自活」；化地部把最易滑入的四門逐一點名："
    u"**放貸、租娼、榨油、賣藝——凡以他人之欲為利者，皆非沙門業。**")
ins_after_case(u"尼戒營生", u"#### 案例四：拒絕世俗化降格", B4)

print(u"共 %d 刀" % len(LOG))
for t in LOG:
    print(u"  " + t)
L0, L1 = raw0.split(NL), raw.split(NL)
print(u"行 %d → %d｜B %d → %d" % (len(L0), len(L1), len(raw0.encode()), len(raw.encode())))
if not GO:
    print(u"（乾跑：未寫檔）")
    sys.exit(0)
bk = HP.bakpath(u"100")
io.open(bk, "wb").write(raw0.encode("utf-8"))
io.open(BOOK, "wb").write(raw.encode("utf-8"))
chk = io.open(BOOK, "rb").read().decode("utf-8")
assert chk == raw
print(u"已入冊｜備份 %s｜回讀全等" % os.path.relpath(bk, HP.ROOT))
