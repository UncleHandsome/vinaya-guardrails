# -*- coding: utf-8 -*-
"""專名之共器（propernames，第 129 輪立）——兩式敘事之人名・城名，逐一有其異形之帳。

緣起：第 123 輪之面引文逐字已核，敘事卻寫「十誦：阿難於舍衛城問眾人」，
      十誦律卷第一實作王舍城（問摩竭國主阿闍世王之法）。**引文有尺而敘事無尺**（第 127 輪始逮）。
      一面之鏡（鏡像 22 塊）亦然：《五分律》通篇作「調達」，全典 0 見「提婆達多」。
口徑：
一・以「其人／其地」為目，不以其字形為目——提婆達多＝調達＝天授，舍衛城＝舍衛＝室羅伐城，
    王舍城自為一目（舍衛・王舍二地若互認，即錯過 127 之病，故此處最要緊）。
二・判：文內出現某目之任一形，即取該句（或該塊）引文之位置前後各 win 字為窗，
    查此目之任一形是否同段共見；窗內不見者報病（異形同歸一目，故譯名之差不誤傷）。
三・句中無一引文可定位者，報「未置」而不判——不混入綠。
四・名單之外之新名不入此目；每立一名即以五典之連寫實數其形（本檔 main 自印），不得憑印象補形。
用法：python -X utf8 _work/propernames.py     # 自印各目在六典之形與數
"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, "_work"))
import _tk
import pali
import wufen
import shisong
import sengqi
import genyou

FLAT = {u"四分": _tk.VINAYA, u"五分": wufen.flat(), u"十誦": shisong.flat(),
        u"僧祇": sengqi.flat(), u"根有": genyou.flat(), u"巴利": pali.flat()}
NORM = {u"四分": _tk.norm, u"五分": wufen.norm, u"十誦": shisong.norm,
        u"僧祇": sengqi.norm, u"根有": genyou.norm, u"巴利": pali.norm}
WIN = 1500

# (目名, [書中或典內之諸形])——形序自典內實數得來，非憑記憶（見各檔之註）
GROUPS = [
    (u"提婆達多", [u"提婆達多", u"調達", u"天授"]),          # 四分 49・五分 108・十誦 264・僧祇 39・根有 82+19
    (u"舍利弗", [u"舍利弗", u"舍利子"]),                    # 根有作舍利子 104
    (u"目連", [u"大目乾連", u"大目連", u"目連"]),            # 根有作大目乾連 30
    (u"阿那律", [u"阿那律", u"阿尼盧陀"]),                  # 根有作阿尼盧陀 13
    (u"優陀夷", [u"鄔陀夷", u"優陀夷"]),                    # 根有 468・僧祇 189・五分 26
    (u"毘舍佉", [u"毘舍佉"]),
    (u"鹿子母", [u"鹿子母", u"彌羅"]),                      # 四分作彌羅 2・十誦 13
    (u"給孤獨", [u"給孤獨", u"須達"]),
    (u"瓶沙王", [u"瓶沙", u"頻婆娑羅"]),
    (u"阿闍世", [u"阿闍世"]),
    (u"摩竭", [u"摩竭"]),
    (u"舍衛城", [u"舍衛城", u"舍衛國", u"舍衛", u"室羅伐城"]),   # 根有作室羅伐城（全典無「舍衛」）
    (u"王舍城", [u"王舍城", u"羅閱城", u"王舍"]),              # 與舍衛同城異地，斷不可互認
    (u"拘睒彌", [u"拘睒彌", u"憍閃毘"]),
    (u"憍薩羅", [u"憍薩羅"]),
    (u"毘舍離", [u"毘舍離"]),
    (u"波羅奈", [u"波羅奈"]),
    (u"迦樓", [u"迦樓"]),
    (u"阿難", [u"阿難"]),
    (u"優波離", [u"優波離"]),
    (u"跋難陀", [u"跋難陀"]),
    (u"迦留陀夷", [u"迦留陀夷"]),
    (u"羅睺羅", [u"羅睺羅"]),
    (u"波斯匿", [u"波斯匿"]),
    (u"三聞達多", [u"三聞達多"]),
    (u"阿梨吒", [u"阿梨吒"]),
    (u"鄔波難陀", [u"鄔波難陀"]),                            # 根有之優波難陀形
    (u"一切去", [u"一切去"]),                                # 五分卷三十·七百結集之問答
    (u"離婆多", [u"離婆多"]),
    (u"娑伽陀", [u"娑伽陀", u"沙竭陀"]),                      # 四分 26・五分 15（131 輪鏡像通讀時查出）
]
IDX = {n: forms for n, forms in GROUPS}


def tokens(text):
    """書中此段提到之目（任一形出現即算）。"""
    return [n for n, forms in GROUPS if any(f in text for f in forms)]


def cooccur(canon, text, quotes, win=WIN):
    """回（入閘枚數，窗內不見之目，未置枚數）。"""
    toks = tokens(text)
    if not toks:
        return 0, [], 0
    nf, flat = NORM[canon], FLAT[canon]
    wins = []
    for q in quotes:
        j = flat.find(nf(q))
        if j >= 0:
            wins.append(flat[max(0, j - win):j + win])
    if not wins:
        return len(toks), [], len(toks)
    band = u"".join(wins)
    return len(toks), [n for n in toks if not any(f in band for f in IDX[n])], 0


if __name__ == u"__main__":
    names = [n for n, _ in GROUPS]
    assert len(names) == len(set(names)), u"目有重出：%s" % [x for x in set(names) if names.count(x) > 1]
    forms = [f for _, g in GROUPS for f in g]
    assert len(forms) == len(set(forms)), u"形有兩屬（一目之形不得另隸他目）"
    print(u"目 %d・形 %d" % (len(GROUPS), len(forms)))
    bad = []
    for n, forms in GROUPS:
        row = u"｜".join(u"%s %s" % (c, u"、".join(u"%s:%d" % (f, FLAT[c].count(f)) for f in forms if FLAT[c].count(f)))
                         or u"-" for c in (u"四分", u"五分", u"十誦", u"僧祇", u"根有"))
        any_in = any(FLAT[c].count(f) for c in FLAT for f in forms)
        print(u"  %-6s %s%s" % (n, row, u"" if any_in else u"｜⚠六典俱無此形"))
        if not any_in:
            bad.append(n)
    print(u"自證｜%s" % (u"諸目俱於五典有形" if not bad else u"空目：%s" % u"、".join(bad)))
    sys.exit(1 if bad else 0)
