# -*- coding: utf-8 -*-
"""第 106 輪：十五塊鏡像補標《五分律》卷次（凡例之旨：卷次隨文自見）。

法源：每塊之卷，由其「」引文（折標點後 ≥6 字）在《五分律》三十卷中之實位反查；
      刀前逐塊斷言「所補之卷＝引文實見之卷」，不合即不落刀。
"""
import io
import os
import glob
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, "_work"))
import hulan_path as HP
import wufen

GO = u"--go" in sys.argv
NL = chr(13) + chr(10)
BOOK = HP.SRC
raw0 = io.open(BOOK, encoding="utf-8", newline=u"").read()
raw = raw0

VRE = re.compile(u"(?m)^.{0,6}卷[第]?[一二三四五六七八九十]+.{0,12}$")
VOLS = []
for _f in sorted(glob.glob(os.path.join(ROOT, u"五分律", u"*.txt"))):
    _t = io.open(_f, encoding="utf-8").read()
    _cuts = [0] + [m.start() for m in VRE.finditer(_t) if m.start() > 0]
    for _k in range(len(_cuts)):
        _j = _cuts[_k + 1] if _k + 1 < len(_cuts) else len(_t)
        VOLS.append(wufen.norm(_t[_cuts[_k]:_j]))
VOLS = VOLS[:30]


def vols_of(q):
    n = wufen.norm(q)
    return {i + 1 for i, v in enumerate(VOLS) if n in v}


CN = u"零一二三四五六七八九十"


def cn(n):
    if n <= 10:
        return CN[n] if n < 10 else CN[10]
    t, o = divmod(n, 10)
    return (CN[t] if t > 1 else u"") + CN[10] + (CN[o] if o else u"")


EDITS = [
    (u"波羅夷羯磨", 28, u"兩典給了同一個：難提比丘坐禪遭魔女所嬈",
     u"兩典給了同一個：《五分律》卷第二十八載難提比丘坐禪遭魔女所嬈"),
    (u"舉重不取", 21, u"糞掃衣之拾，化地部加了一道體感防呆：",
     u"糞掃衣之拾，《五分律》卷第二十一加了一道體感防呆："),
    (u"五賊之最", 2, u"《五分律》把它排進五賊之末而論其罪最上",
     u"《五分律》卷第二把它排進五賊之末而論其罪最上"),
    (u"四種含消藥", 5, u"化地部作四種：「若比丘病得服四種含消藥",
     u"《五分律》卷第五作四種：「若比丘病得服四種含消藥"),
    (u"澤枯羹", 27, u"《五分律》記羅睺羅隨眾受請",
     u"《五分律》卷第二十七記羅睺羅隨眾受請"),
    (u"忽起長者", 7, u"化地部記了一個暴富故事：",
     u"《五分律》卷第七記了一個暴富故事："),
    (u"身與人的兩道門檻", 17, u"受戒之門，化地部先量身再量人。",
     u"受戒之門，《五分律》卷第十七先量身再量人。"),
    (u"摩觸之界與滿八", 11, u"同一道牆，化地部把尺寸與計數都寫得更死。",
     u"同一道牆，《五分律》卷第十一把尺寸與計數都寫得更死。"),
    (u"束腰與燒毛", 14, u"身體修飾的兩種極端，化地部各有專條。",
     u"身體修飾的兩種極端，《五分律》卷第十四各有專條。"),
    (u"割癰入手術室", 14, u"化地部則把它寫成一紙手術規程：",
     u"《五分律》卷第十四則把它寫成一紙手術規程："),
    (u"廁坑一肘", 29, u"化地部更管到土木規格：",
     u"《五分律》卷第二十九更管到土木規格："),
    (u"准入之例外", 29, u"門檻之外，化地部另備活口。",
     u"門檻之外，《五分律》卷第二十九另備活口。"),
    (u"離本處五六由旬", 13, u"准入之後，化地部再管一步：",
     u"准入之後，《五分律》卷第十三再管一步："),
    (u"四種營生", 29, u"經濟獨立之底線，化地部列為四禁：",
     u"經濟獨立之底線，《五分律》卷第二十九列為四禁："),
    (u"空三昧", 30, u"七百結集的前夜，兩典俱留此一段問答：",
     u"七百結集的前夜，《五分律》卷第三十與本律俱留此一段問答："),
]

LOG = []
for tag, vol, old, new in EDITS:
    assert raw.count(old) == 1, u"%s：錨 %d" % (tag, raw.count(old))
    line = next(l for l in raw.split(NL) if l.startswith(u"> **【化地部鏡像·" + tag))
    got = set()
    for q in re.findall(u"「([^」]+)」", line):
        if len(wufen.norm(q)) >= 6:
            got |= vols_of(q)
    assert vol in got, u"%s：所補卷 %d 不在引文實卷 %s" % (tag, vol, sorted(got))
    raw = raw.replace(old, new)
    LOG.append(u"%s → 卷%s（引文實卷 %s）" % (tag, cn(vol), u"、".join(str(x) for x in sorted(got))))

print(u"共 %d 塊補卷" % len(LOG))
for t in LOG:
    print(u"  " + t)
L0, L1 = raw0.split(NL), raw.split(NL)
print(u"行 %d → %d｜B %d → %d" % (len(L0), len(L1), len(raw0.encode()), len(raw.encode())))
if not GO:
    print(u"（乾跑：未寫檔）")
    sys.exit(0)
bk = HP.bakpath(u"106")
io.open(bk, "wb").write(raw0.encode("utf-8"))
io.open(BOOK, "wb").write(raw.encode("utf-8"))
assert io.open(BOOK, "rb").read().decode("utf-8") == raw
print(u"已入冊｜備份 %s｜回讀全等" % os.path.relpath(bk, HP.ROOT))
