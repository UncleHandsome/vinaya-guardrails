# -*- coding: utf-8 -*-
"""第 175 輪：補二債。
①立尺：fence_audit 增「矩陣板塊數之稱」軸——「四大／五大防護」之稱漏改三處載體
   （節題→目錄→導讀），前兩次只修實例而無尺守，此即「立約而無尺，約即空文」。
②驗收單 verify172.py 延至 173／174 兩輪之刀。
用法：python -X utf8 _work/fix175.py [--go]
"""
import io
import os
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GO = u"--go" in sys.argv

# ── ① fence_audit 增軸 ────────────────────────────────────────────
P = os.path.join(ROOT, u"_work", u"fence_audit.py")
s = io.open(P, encoding="utf-8").read()
A = u'sys.exit(1 if (miss_bad or mx_bad or len(_gap) != 1) else 0)'
assert s.count(A) == 1
ADD = u'''
# 矩陣板塊數之稱（第 175 輪立）：167 輪改「四大」為「五大」，節題與目錄隨改，
# 而卷首導讀之散文仍作「四大防護」——同一宣稱三處載體，改其二而遺其一，無尺守之。
# 今判：①節題自稱之數 == 圖內【板塊N】／【防線N】之實數；
#       ②全書凡「N大防護板塊／N大核心防線／各立N大防護」之稱，其 N 須等於諸章之實數。
CN2 = u"零一二三四五六七八九"


def _cn2i2(x):
    if x == u"十":
        return 10
    if x.startswith(u"十"):
        return 10 + CN2.index(x[1])
    if u"十" in x:
        a, b = x.split(u"十", 1)
        return CN2.index(a) * 10 + (CN2.index(b) if b else 0)
    return CN2.index(x)


cnt_bad, cnt_n, real_counts = [], 0, set()
for k, (_a, _b, body, _chp, _sec) in enumerate(blocks, 1):
    if u"矩陣" not in _sec or not body:
        continue
    j2 = u"\\n".join(body)
    marks = re.findall(u"【(?:板塊|防線)([一二三四五六七八九十]+)", j2)
    if not marks:
        continue                      # 條號矩陣不列板塊標，非此軸管轄
    cnt_n += 1
    n_real = len(set(marks))
    real_counts.add(n_real)
    mc = re.search(u"([一二三四五六七八九十]+)大(?:防護|核心防線)", _sec)
    if mc and _cn2i2(mc.group(1)) != n_real:
        cnt_bad.append((k, u"節題稱%s而圖實%d" % (mc.group(1), n_real), _sec[:40]))
# 散文與目錄之稱（不分章，故須與諸章實數之一相合；諸章實數若不一，則此式不判而印其數）
CLAIMN = re.compile(u"([一二三四五六七八九十]+)大(?:防護板塊|核心防線|防護)")
n_prose = 0
for ln, t in enumerate(lines, 1):
    for mm in CLAIMN.finditer(t):
        n_prose += 1
        v = _cn2i2(mm.group(1))
        if real_counts and v not in real_counts:
            cnt_bad.append((ln, u"稱%s大而諸章實%s" % (mm.group(1), sorted(real_counts)), t.strip()[:44]))
print(u"矩陣板塊數｜管轄 圖 %d 段（實數 %s）・稱數之文 %d 處｜不合 %d"
      % (cnt_n, sorted(real_counts), n_prose, len(cnt_bad)))
for k, why, txt in cnt_bad:
    print(u"  ✗ L%d｜%s｜%s" % (k, why, txt))
assert cnt_n >= 2 and n_prose >= 3, u"板塊數軸管轄不足，尺啞非綠"
_fake = u"兩章第二節各立四大防護之矩陣表"
_fv = _cn2i2(CLAIMN.search(_fake).group(1))
print(u"  負測｜植『四大防護』而諸章實五，逮 %s（宜逮）"
      % (u"是" if _fv not in real_counts else u"否"))
'''
s2 = s.replace(A, ADD + u"\n" + u'sys.exit(1 if (miss_bad or mx_bad or cnt_bad or len(_gap) != 1) else 0)')
print(u"【尺】fence_audit 增「矩陣板塊數之稱」軸（節題自稱＋全書散文之稱）＋負測")
if GO:
    io.open(P, "w", encoding="utf-8", newline=u"").write(s2)

# ── ② 驗收單延至 173／174 ─────────────────────────────────────────
V = os.path.join(ROOT, u"_work", u"verify172.py")
v = io.open(V, encoding="utf-8").read()
B = u'print(u"\\n== 落地覆核：%d 合・%d 不合" % (ok, bad))'
assert v.count(B) == 1
EXT = u'''chk(u"173 舊稿論戰痕跡盡除", gone=[u"舊稿", u"今削去"])
chk(u"173 驗孕棒之喻已刪", gone=[u"驗孕棒"])
chk(u"173 無邊最高級收限", gone=[u"人類歷史上最頂級"])
chk(u"173 天魔存否之自限", want=[u"律記天魔，本書不斷其有無"])
chk(u"173 二法之現代風險", want=[u"此二法移植於今，各有其險"])
chk(u"173 淨人異化之辨", want=[u"然此制亦有其異化，須併記之"])
chk(u"173 十六遮之階級妥協", want=[u"此遮亦有一層歷史的妥協"])
chk(u"173 自恣之法律風險", want=[u"再有一層是法律的，尤須提醒"])
chk(u"173 奧德修斯連捨戒開緣", want=[u"聽捨戒還家**」，其後欲復出家者仍聽度之"])
chk(u"173 對勘偏重自註", want=[u"（對勘之偏重，須自陳）"])
chk(u"174 導讀矩陣數歸五大", gone=[u"各立四大防護之矩陣表"],
    want=[u"各立五大防護板塊之矩陣表"])
chk(u"174 草覆糞喻不敢斷獨創", want=[u"不敢斷為獨創"])
chk(u"174 校核之底補五分律", want=[u"彌沙塞部（化地部）《五分律》（大正藏 T22n1421，三十卷）"])
chk(u"174 梵巴不混於同段", gone=[u"Duṣkṛta"], want=[u"Dukkaṭa", u"程序之名（別住 Parivāsa、摩那埵 Mānatta）"])
chk(u"174 微型道場四人前置", want=[u"連服刑之資格亦無從合法開啟"])
chk(u"174 一事不二罰辨階梯", want=[u"然此非謂處分永不升級"])
chk(u"174 五錢守比例", want=[u"乃**死刑之線**，非今日公訴之起訴線"])
chk(u"174 十二歲兩面讀", want=[u"然此制須兩面讀"])
chk(u"174 受眾收周延", want=[u"此書主要是寫給未受戒的人看的"])
chk(u"174 十一章題記中性標記", want=[u"（本書題記，非經律逐字之文）"])
_n_mark = T.count(u"（本書題記，非經律逐字之文）")
if _n_mark != 11:
    bad += 1
    print(u"✗ 174 題記標記須 11 處，實 %d" % _n_mark)
else:
    ok += 1
    print(u"✓ 174 題記標記 11 處")
'''
v2 = v.replace(B, EXT + u"\n" + B)
print(u"【驗收單】verify172 延至 173／174（增 21 目）")
if GO:
    io.open(V, "w", encoding="utf-8", newline=u"").write(v2)
    print(u"已寫入")