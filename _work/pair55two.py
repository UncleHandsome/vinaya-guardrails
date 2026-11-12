# -*- coding: utf-8 -*-
"""四鏡續二：大眾部《僧祇律》分房隨行・根本說一切有部《毘奈耶》恐怖新學。"""
import io
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F2 = os.path.join(ROOT, u"如法推尋：僧伽憲政、法權審理與修復正義.txt")
BAK = os.path.join(ROOT, "_archive", u"備份", u"AI清理前")
SENG = os.path.join(ROOT, u"摩訶僧祇律", u"21-30原文.txt")
GEN = os.path.join(ROOT, u"根本說一切有部律", u"41-50原文.txt")
WRITE = "--write" in sys.argv
NL = chr(13) + chr(10)
DISC = u"*（部派之鏡，不充本律逐字，不入百零二案之帳；引文已就本地語料覆核。）*"

SENG_MIRROR = [
    u"> **〔部派之鏡・大眾部〕** 大眾部《摩訶僧祇律》卷第二十一云：「**爾時尊者陀驃摩羅子，僧拜典知九事如上說。乃至陀驃摩羅子，右手小指放光作明，隨次付房，阿練若、阿練若共，乞食、乞食共，糞掃衣、糞掃衣共，一坐食、一坐食共，常坐、常坐共，露坐、露坐共，草蓐、草蓐共，經唄、經唄共，法師、法師共，學律、學律共，阿羅漢、阿羅漢共，三明、三明共，六通、六通共，無威儀、無威儀共。**」",
    u">",
    u"> 此部記分房，不以戒臘名位為序，而以「**同行相攝**」：阿練若與阿練若共，乞食與乞食共，糞掃衣與糞掃衣共……乃至無威儀與無威儀共。**房舍之分配，先問「誰與誰同修」，而非「誰的地位高」**。然同段後文，六群即因分房不滿而無根謗陀驃——**分房之怨，若無舉罪之防，便轉為謗**；本冊第十四章第三節「見聞疑三根」正是此防。" + DISC,
    u"",
]
GEN_MIRROR = [
    u"> **〔部派之鏡・根本說一切有部〕** 根本說一切有部《根本說一切有部毘奈耶》卷第四十一云：「**時具壽大目乾連度十七眾，出家并受近圓已。此十七人便與六眾而為共住，於六眾邊受學法義，自相謂曰：『我等無知不閑經典，常被六眾之所輕忽，宜各策勵勤為習誦。』六眾知已，時鄔陀夷便於初夜彼誦習時，即反披毛緂作可畏聲云：『藥叉來欲害於汝。』共相恐怖，時十七眾各大驚惶。……佛言……『若復苾芻，若自恐怖、若教人恐怖他苾芻，下至戲笑者，波逸底迦。』**」",
    u">",
    u"> 此部所記，正是本冊【制度案卷 107】十七群童子之同緣：新學入僧，先受六眾之輕忽，復受夜半藥叉之嚇。佛制：**自恐怖、教人恐怖他苾芻，下至戲笑，波逸底迦**；其犯相不只言語——作可畏之色、聲、氣、觸，皆入；作可愛之色聲氣觸而令怖者，得惡作。**恐怖之標尺，不在有無惡言，而在是否令他生不樂**。本節所論「以非語惱他」，於此得部派之實體清單。" + DISC,
    u"",
]
SENG_ANCHOR = u"#### 二、五人僧（Pañcavagga·自恣與邊地法統）"
GEN_ANCHOR = u"### 第三節　覆鉢羯磨：以財力干僧者之集體斷供制裁"
SENG_QUOTES = [
    u"爾時尊者陀驃摩羅子，僧拜典知九事如上說。乃至陀驃摩羅子，右手小指放光作明，隨次付房，阿練若、阿練若共，乞食、乞食共，糞掃衣、糞掃衣共，一坐食、一坐食共，常坐、常坐共，露坐、露坐共，草蓐、草蓐共，經唄、經唄共，法師、法師共，學律、學律共，阿羅漢、阿羅漢共，三明、三明共，六通、六通共，無威儀、無威儀共。",
]
GEN_QUOTES = [
    u"時具壽大目乾連度十七眾，出家并受近圓已。此十七人便與六眾而為共住，於六眾邊受學法義，自相謂曰：「我等無知不閑經典，常被六眾之所輕忽，宜各策勵勤為習誦。」六眾知已，時鄔陀夷便於初夜彼誦習時，即反披毛緂作可畏聲云：「藥叉來欲害於汝。」共相恐怖，時十七眾各大驚惶。",
    u"若復苾芻，若自恐怖、若教人恐怖他苾芻，下至戲笑者，波逸底迦。",
]


def norm(path):
    t = io.open(path, encoding="utf-8", errors="replace").read()
    return t.replace(u"\r", u"").replace(u"\n", u"").replace(u"「", u"").replace(u"」", u"").replace(u"『", u"").replace(u"』", u"")


for q in SENG_QUOTES:
    if q.replace(u"「", u"").replace(u"」", u"") not in norm(SENG):
        raise SystemExit(u"✗ 僧祇未見：%s" % q[:40])
for q in GEN_QUOTES:
    if q.replace(u"「", u"").replace(u"」", u"").replace(u"『", u"").replace(u"』", u"") not in norm(GEN):
        raise SystemExit(u"✗ 根有未見：%s" % q[:40])

b = io.open(F2, encoding="utf-8", newline="").read().replace(NL, u"\n")
if b.count(SENG_ANCHOR) != 1 or b.count(GEN_ANCHOR) != 1:
    raise SystemExit(u"✗ 錨不唯一：%d/%d" % (b.count(SENG_ANCHOR), b.count(GEN_ANCHOR)))
L = b.split(u"\n")
i = L.index(GEN_ANCHOR)
L[i:i] = GEN_MIRROR
j = L.index(SENG_ANCHOR)
L[j:j] = SENG_MIRROR
text = u"\n".join(L)
print(u"■ 僧祇鏡 L%d・根有鏡 L%d" % (j + 1, i + 1))
if not WRITE:
    print(u"\n".join(SENG_MIRROR))
    print()
    print(u"\n".join(GEN_MIRROR))
    print(u"\n（乾跑：未落盤）")
    raise SystemExit(0)
dst = os.path.join(BAK, os.path.basename(F2) + u".a55two")
if not os.path.exists(dst):
    io.open(dst, "wb").write(io.open(F2, "rb").read())
out = text.replace(u"\n", NL).encode("utf-8")
assert out.count(b"\n") == out.count(b"\r\n")
io.open(F2, "wb").write(out)
print(u"已落盤：%s・%d 行" % (os.path.basename(F2), len(L)))
