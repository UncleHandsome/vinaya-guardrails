# -*- coding: utf-8 -*-
"""第 102 輪：十線地圖 ➔ 十一線地圖，增第十一線「兩典對照」。

序：①散處之「十線」字樣盡改（逐條錨定，計數自證）②附記增一行「部派對照」③入第十一線
    （十行，第二欄為《五分律》卷次）④導言「重排N遍／共X行・點名Y案」由尺之法源自算後改寫。
尺之同步：mapchk／claimchk／toccensus 之偵測字串已先改為「十一線地圖」；本輪之刀以三支俱綠為驗。
"""
import io
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, "_work"))
import hulan_path as HP
import mapchk as MC
import wufen

GO = u"--go" in sys.argv
CR, LF = chr(13), chr(10)
NL = CR + LF
BOOK = HP.SRC
raw0 = io.open(BOOK, encoding="utf-8", newline=u"").read()
raw = raw0
LOG = []
SEP = u"\u00b7"          # 間隔號 U+00B7（非 U+30FB）


def rep(tag, old, new, n=1):
    global raw
    c = raw.count(old)
    assert c == n, u"%s：錨 %d（宜 %d）" % (tag, c, n)
    raw = raw.replace(old, new)
    LOG.append(tag)


# ── ① 散處「十線」盡改為「十一線」 ────────────────────────────────
rep(u"①1 題名與目錄", u"十線地圖", u"十一線地圖", 2)
rep(u"①2 以下十線", u"以下十線", u"以下十一線", 2)
rep(u"①3 本節十線", u"本節十線，把十線當作", u"本節十一線，把十一線當作")
rep(u"①4 附記題", u"## 附記：如何調用這十線", u"## 附記：如何調用這十一線")
rep(u"①5 十線之間", u"十線之間", u"十一線之間")
rep(u"①6 重排十遍", u"重排十遍", u"重排十一遍")

# ── ② 附記增「部派對照」一行 ────────────────────────────────────
rep(u"②附記增行",
    u"| 環境、器具與微觀慈悲 | 十 |" + NL,
    u"| 環境、器具與微觀慈悲 | 十 |" + NL + u"| 部派對照與異文比較 | 十一 |" + NL)

# ── ③ 第十一線入冊（第二欄＝《五分律》卷次，已逐條以卷別核過）────────
ROWS = [
    (u"第五章案例一", u"卷第二十八", u"波羅夷羯磨",
     u"本律無此法；化地部為犯已發露者立羯磨——不復其位，卻留其形"),
    (u"第五章案例三", u"卷第二", u"似人與人",
     u"本律只言「人」；化地部以四十九日為界，未滿名「似人」"),
    (u"第五章案例四", u"卷第二", u"五賊之最",
     u"兩典同以妄語為「最大賊」；化地部把它排進五賊之末而論罪最上"),
    (u"第六章案例五", u"卷第二十五", u"反教調象",
     u"本律不記此本生；化地部以七日反教調象，示奪權者借用正統之技術"),
    (u"第七章案例十七", u"卷第五", u"四種含消藥",
     u"本律七日藥五種，化地部四種——少一生酥，名相之差先於教義之差"),
    (u"第八章案例七", u"卷第二十七", u"澤枯羹",
     u"本律不記此段；化地部以酥、油、澤枯三等分席，座位即組織圖"),
    (u"第十一章案例十三", u"卷第十七", u"身與人的兩道門檻",
     u"本律無明文；化地部量身分四等、量人以七日試看"),
    (u"第十二章案例一", u"卷第二十", u"九種得施",
     u"本律只給原則；化地部析為界、要、限、僧、現前、安居、二部、教、人九門"),
    (u"第十二章案例十", u"卷第二十", u"孝養父母",
     u"本律六十卷無此明文；化地部以「重罪」把孝養納入僧制"),
    (u"第十五章案例六", u"卷第二十九", u"廁坑一肘",
     u"本律管生草與看牆外；化地部管到土木規格——深不過一肘、口須小"),
]
SEC = [
    u"## 十一、同一條規矩的兩種寫法——四分與五分之鏡",
    u"",
    u"【化地部鏡像】散在各章，是一面一面隨文而立的鏡；這一線把它們收成一張索引："
    u"同一個題目，本律怎麼寫，化地部怎麼寫。兩典是異部異譯，不是正誤之別——"
    u"並讀之益，在於看清哪些地方是戒律非說不可的硬核，哪些地方只是某一部派落筆時多寫的一筆。"
    u"下表依書中次序，取差異最清楚者。",
    u"",
    u"| 書中位置 | 《五分律》 | 兩典之差 |",
    u"| --- | --- | --- |",
]
for _p, _v, _t, _d in ROWS:
    SEC.append(u"| %s | %s%s%s | %s |" % (_p, _v, SEP, _t, _d))
SEC += [
    u"",
    u"**現代維度**：比較兩套制度，先分清「硬核」與「筆法」。"
    u"硬核是兩個傳統都不敢不寫的（妄語為大賊、斷頭不可回）；"
    u"筆法是某一方多寫的一筆（四十九日、一肘、七日試看）。"
    u"比較研究最常見的錯，是把筆法當硬核，再拿異文去斷正邪。",
]
BLOCK = NL.join(SEC)
assert u"\u30fb" not in BLOCK, u"第十一線混入 U+30FB"
rep(u"③入第十一線", NL + NL + u"## 附記：如何調用這十一線",
    NL + NL + BLOCK + NL + NL + u"## 附記：如何調用這十一線")

# ── ④ 導言宣稱自算（尺之法源：mapchk.structure）────────────────────
L = raw.split(NL)
_, _, _, lines, cases, secs, inv = MC.structure(L)
xian = [x for x in lines if not x["title"].startswith(u"附記")]
data = [r for x in xian for r in x["rows"]]
ncase = len({r[1] for r in data if MC.MPCASE.match(r[1])})
n_cross = len([r for r in data if MC.CROSSV.match(r[2])])
assert len(xian) == 11, u"線數 %d（宜 11）" % len(xian)
assert len(data) == 90, u"資料行 %d（宜 90）" % len(data)
assert n_cross == 10, u"跨典行 %d（宜 10）" % n_cross
m = re.search(u"(?:十|十一)線共[〇零一二三四五六七八九十百]+行，點名[〇零一二三四五六七八九十百]+案", raw)
assert m and raw.count(m.group(0)) == 1, u"導言宣稱錨 %d" % (raw.count(m.group(0)) if m else 0)
NEWCLAIM = u"十一線共%s行，點名%s案" % (MC._cn(len(data)), MC._cn(ncase))
raw = raw.replace(m.group(0), NEWCLAIM)
LOG.append(u"④導言：%s ➔ %s" % (m.group(0), NEWCLAIM))

print(u"共 %d 刀｜線 %d・行 %d・跨典 %d・點名 %d 案" % (len(LOG), len(xian), len(data), n_cross, ncase))
for t in LOG:
    print(u"  " + t)
L0, L1 = raw0.split(NL), raw.split(NL)
print(u"行 %d → %d｜B %d → %d" % (len(L0), len(L1), len(raw0.encode()), len(raw.encode())))
if not GO:
    print(u"（乾跑：未寫檔）")
    sys.exit(0)
bk = HP.bakpath(u"102")
io.open(bk, "wb").write(raw0.encode("utf-8"))
io.open(BOOK, "wb").write(raw.encode("utf-8"))
chk = io.open(BOOK, "rb").read().decode("utf-8")
assert chk == raw
print(u"已入冊｜備份 %s｜回讀全等" % os.path.relpath(bk, HP.ROOT))
