# -*- coding: utf-8 -*-
"""第 26 尺：六典語料之完整性（corpchk）——尺之底，亦須有尺。

緣起：negchk 之「四分律 0 見」以 `_tk.VINAYA` 為尺，wufenchk 之「五分律無據」以 `wufen.flat()` 為尺；
      尺之底若缺卷、截尾、少檔，則二尺之綠皆為假綠。此目量其底，不量書。
判：①四分律——首作「四分律卷第一」、尾作「毘尼增一具足竟」（全帙之末），六檔之界標俱在，
      字數不下 60 萬；②五分律——首作「彌沙塞部和醯五分律卷第一」、尾作全典之跋（「同舟云爾」），
      卷題一至三十無缺，字數不下 26 萬。凡一不合者紅。
負測：`--negtest` 追加一必不可見之界標，尺須逮之。
用法：python -X utf8 _work/corpchk.py [-v] [--negtest]
"""
import io
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, "_work"))
import _tk
import wufen
import shisong
import sengqi
import genyou
import pali

ARGS = sys.argv[1:]
VERBOSE = u"-v" in ARGS
NEGTEST = u"--negtest" in ARGS
V = _tk.VINAYA
F = wufen.flat()
S = shisong.flat()
G = sengqi.flat()
Y = genyou.flat()
P = pali.flat()

SIX = [u"三十竟", u"九十單提法之一", u"八波羅夷法", u"安居揵度竟", u"法揵度具足竟", u"毘尼增一具足竟"]
# 二十犍度之末界（第 111 輪補）：迦絺那衣一段之界作「迦絺那衣具足竟」，不帶「揵度」二字，
# 故前此之「揵度竟」通配漏其一；此處逐一列名，不以通配代記。
K20 = [u"受戒揵度具足竟", u"說戒揵度竟", u"安居揵度竟", u"自恣揵度竟", u"皮革揵度竟",
       u"衣揵度具足竟", u"藥揵度具足竟", u"迦絺那衣具足竟", u"拘睒彌揵度具足竟", u"瞻波揵度具足竟",
       u"呵責揵度具足竟", u"人揵度具足竟", u"覆藏揵度具足竟", u"遮揵度具足竟", u"破僧揵度具足竟",
       u"滅諍揵度具足竟", u"尼揵度具足竟", u"法揵度具足竟", u"房舍揵度具足竟", u"雜揵度具足竟"]
# 五分律五分之首（第 112 輪補）：一至五分各自之開篇，逐一列名，不以「第N分」通配代記。
F5 = [u"第一分初波羅夷法", u"第二分初尼律波羅夷法", u"第三分初受戒法",
      u"第四分初滅諍法", u"第五分初破僧法"]
if NEGTEST:
    SIX = SIX + [u"此形絕不應有"]

CN = u"一二三四五六七八九十"


def cn(s):
    if len(s) == 1:
        return 10 if s == u"十" else CN.index(s) + 1
    if s[0] == u"十":
        return 10 + CN.index(s[1]) + 1
    t = CN.index(s[0]) + 1
    if s[1] == u"十":
        return t * 10 + (CN.index(s[2]) + 1 if len(s) > 2 else 0)
    return t * 10 + CN.index(s[1]) + 1


bad = []
q_head = V.startswith(u"四分律卷第一")
q_tail = V.endswith(u"毘尼增一具足竟")
q_seg = [s for s in SIX if s not in V]
q_k20 = [s for s in K20 if s not in V]
q_len = len(V) >= 600000
if not q_head:
    bad.append(u"四分律首不合")
if not q_tail:
    bad.append(u"四分律尾不合（末卷截斷？）")
for s in q_seg:
    bad.append(u"四分律段標缺：%s" % s)
for s in q_k20:
    bad.append(u"四分律犍度末界缺：%s" % s)
if not q_len:
    bad.append(u"四分律字數不足：%d" % len(V))

f_head = F.startswith(u"彌沙塞部和醯五分律卷第一")
f_tail = F.endswith(u"同舟云爾")
f_fen = [s for s in F5 if s not in F]
markers = [cn(x) for x in re.findall(u"五分律卷[第]?([一二三四五六七八九十]+)", F)]
miss = [v for v in range(1, 31) if v not in set(markers)]
f_len = len(F) >= 260000
if not f_head:
    bad.append(u"五分律首不合")
if not f_tail:
    bad.append(u"五分律尾不合（跋截斷？）")
for s in f_fen:
    bad.append(u"五分律分標缺：%s" % s)
if miss:
    bad.append(u"五分律缺卷：%s" % u"、".join(str(x) for x in miss))
if not f_len:
    bad.append(u"五分律字數不足：%d" % len(F))

# 十誦律（第 114 輪入冊）：CBETA T23n1435 轉出，六十一卷
s_head = S.startswith(u"十誦律卷一")
s_mark = [cn(x) for x in re.findall(u"十誦律卷([一二三四五六七八九十]+)", S)]
s_miss = [v for v in range(1, 62) if v not in set(s_mark)]
S_KEY = [u"四波羅夷法", u"僧殘法", u"捨墮法", u"波逸提法", u"提舍尼法",
         u"眾學法", u"滅諍法", u"毘尼序", u"比丘尼"]
s_key = [k for k in S_KEY if k not in S]
s_len = len(S) >= 600000
# 摩訶僧祇律（第 115 輪入冊）：CBETA T22n1425 轉出，四十卷；其篇名用僧祇自家語（僧伽婆尸沙・
# 尼薩耆波夜提・波夜提・波羅提提舍尼・雜跋渠），故以彼語立檢，不以四分語套之。
g_head = G.startswith(u"摩訶僧祇律卷一")
g_mark = [cn(x) for x in re.findall(u"摩訶僧祇律卷([一二三四五六七八九十]+)", G)]
g_miss = [v for v in range(1, 41) if v not in set(g_mark)]
G_KEY = [u"四波羅夷法", u"僧伽婆尸沙", u"尼薩耆波夜提", u"波夜提", u"波羅提提舍尼",
         u"眾學法", u"滅諍法", u"雜跋渠", u"比丘尼"]
g_key = [k for k in G_KEY if k not in G]
g_len = len(G) >= 400000
if not g_head:
    bad.append(u"僧祇律首不合")
if g_miss:
    bad.append(u"僧祇律缺卷：%s" % u"、".join(str(x) for x in g_miss))
for k in g_key:
    bad.append(u"僧祇律篇缺：%s" % k)
if not g_len:
    bad.append(u"僧祇律字數不足：%d" % len(G))
# 根本說一切有部律（第 116 輪入冊）：T23n1442 比丘五十卷＋T23n1443 尼二十卷；
# 其篇名用根有自家語（波羅市迦・僧伽伐尸沙・泥薩祇波逸底迦・波逸底迦・波羅底提舍尼）。
y_head = Y.startswith(u"根本說一切有部毘奈耶卷一")
# 卷題在原文另起一行；若在折標點後取，「卷一」會與次行「三藏」黏成「一三」。故取原文與行尾。
YR = genyou.raw()
y_bh = [cn(x) for x in re.findall(u"根本說一切有部毘奈耶卷([一二三四五六七八九十]+)\n", YR)]
y_ni = [cn(x) for x in re.findall(u"根本說一切有部苾芻尼毘奈耶卷([一二三四五六七八九十]+)\n", YR)]
y_miss_b = [v for v in range(1, 51) if v not in set(y_bh)]
y_miss_n = [v for v in range(1, 21) if v not in set(y_ni)]
Y_KEY = [u"波羅市迦", u"僧伽伐尸沙", u"泥薩祇波逸底迦", u"波逸底迦",
         u"波羅底提舍尼", u"眾學", u"滅諍", u"苾芻尼"]
y_key = [k for k in Y_KEY if k not in Y]
y_len = len(Y) >= 500000
if not y_head:
    bad.append(u"根有律首不合")
if y_miss_b:
    bad.append(u"根有律缺卷：%s" % u"、".join(str(x) for x in y_miss_b))
if y_miss_n:
    bad.append(u"根有尼律缺卷：%s" % u"、".join(str(x) for x in y_miss_n))
for k in y_key:
    bad.append(u"根有律篇缺：%s" % k)
if not y_len:
    bad.append(u"根有律字數不足：%d" % len(Y))
# 巴利律（第 117 輪入冊）：SuttaCentral 六檔（戒本二・分別二・犍度・附隨）
p_head = P.startswith(u"Dvemātikāpāḷi")
P_KEY = [u"Pārājika", u"Saṅghādisesa", u"Nissaggiya", u"Pācittiya",
         u"Pāṭidesanīya", u"Sekhiya", u"Adhikaraṇasamatha"]
p_key = [k for k in P_KEY if k not in P]
p_files = len(pali.files())
p_len = len(P) >= 3000000
if not p_head:
    bad.append(u"巴利律首不合")
if p_files != 6:
    bad.append(u"巴利律檔數 %d（宜 6）" % p_files)
for k in p_key:
    bad.append(u"巴利律篇缺：%s" % k)
if not p_len:
    bad.append(u"巴利律字數不足：%d" % len(P))
if not s_head:
    bad.append(u"十誦律首不合")
if s_miss:
    bad.append(u"十誦律缺卷：%s" % u"、".join(str(x) for x in s_miss))
for k in s_key:
    bad.append(u"十誦律篇缺：%s" % k)
if not s_len:
    bad.append(u"十誦律字數不足：%d" % len(S))

print(u"管轄｜四分律 %d 字（首 %s・尾 %s・段標 %d/%d・犍度 %d/20）｜五分律 %d 字（卷 %d/30・分 %d/5・題 %d 見）｜十誦律 %d 字（卷 %d/61・篇 %d/9）｜僧祇律 %d 字（卷 %d/40・篇 %d/9）｜根有律 %d 字（卷 %d/50・尼 %d/20・篇 %d/8）｜巴利律 %d 字（六檔・篇 %d/7）" % (
    len(V), u"合" if q_head else u"不合", u"合" if q_tail else u"不合",
    len(SIX) - len(q_seg), len(SIX), len(K20) - len(q_k20),
    len(F), 30 - len(miss), len(F5) - len(f_fen), len(markers),
    len(S), 61 - len(s_miss), len(S_KEY) - len(s_key),
    len(G), 40 - len(g_miss), len(G_KEY) - len(g_key),
    len(Y), 50 - len(y_miss_b), 20 - len(y_miss_n), len(Y_KEY) - len(y_key),
    len(P), len(P_KEY) - len(p_key)))
if VERBOSE:
    for s in SIX:
        print(u"  段標｜%s｜%s" % (s, u"有" if s in V else u"無"))
if NEGTEST:
    caught = any(u"段標缺" in x for x in bad)
    print(u"負測｜植「此形絕不應有」於界標，逮 %s（宜逮）" % (u"有" if caught else u"未逮"))
    sys.exit(0 if caught else 1)
print(u"判：六典語料首尾完整、結構無缺" if not bad else u"判：%d 事病" % len(bad))
for x in bad:
    print(u"  × " + x)
sys.exit(1 if bad else 0)
