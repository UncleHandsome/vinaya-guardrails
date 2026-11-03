# -*- coding: utf-8 -*-
"""第 147 輪・收兩項未決（唯讀先行，--go 方寫）。

甲・尼僧殘之治：去「若有覆藏須先補足覆藏日數」（本律不記尼端補日，覆藏行別住之文唯在比丘端），
   改引本律實句「比丘尼犯僧殘罪，應在二部僧中半月行摩那埵」；四十人之數標其所出（尼戒本，本地未收）。
乙・收徒門檻：律文此段實開二十一組（「有五法不應授人大戒」21 見，各附反句，末自注「五五為句」），
   今稿稱「整整二十組」少一組——名數五處同改（正文三・地圖一・標題一，目錄由 tocsync 閉之）。

形從法源取（錨不重打，直行號取今檔之句）；數由產物算（入刀前向語料斷言 21）。
"""
import io
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), u"_work"))
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
import hashlib
import hulan_path as HP
import _tk
import _simpmap as SM
import _simpdict as SD
MAP = dict(SD.MAP)
MAP.update(SM.MAP)

CR = chr(13) + chr(10)

# ── 語料斷言（數由產物算）──────────────────────────────
V = _tk.VINAYA
n_sets = V.count(u"有五法不應授人大戒")
print(u"語料｜『有五法不應授人大戒』%d 見｜『五五為句』%d 見" % (n_sets, V.count(u"五五為句")))
assert n_sets == 21, u"組數不合 21（今量 %d）——刀須重議" % n_sets
QUOTE_NI = u"比丘尼犯僧殘罪，應在二部僧中半月行摩那埵"
QUOTE_V = _tk.norm(QUOTE_NI)
assert QUOTE_V in V, u"尼端摩那埵句非律文連寫"
print(u"語料｜尼端逐字 ✓（%d 字）｜%s" % (len(QUOTE_V), QUOTE_V))
assert _tk.norm(u"五五為句") in V and _tk.norm(u"足滿二十人出罪") in V

# ── 六刀（行號取錨・needle 自證）───────────────────────
CUTS = [
    (4294, u"補足覆藏日數",
     u"這是整座要塞最威嚴的司法程序。比丘犯僧殘，行六夜摩那埵、由二十位大僧出罪；"
     u"**比丘尼犯僧殘，則須在二部僧前強制服滿整整半月摩那埵（十五天降位服役、剝奪一切職權）**"
     u"——律作「**" + QUOTE_NI + u"**」。"),
    (4297, u"四十人之數，極言僧殘創傷之深",
     u"按：比端二十人，本律有文（「**足滿二十人出罪**」）；尼端此四十人之數，"
     u"本律此文但作「二部僧」，未數其人——或以二部各二十推之，其說在《四分比丘尼戒本》"
     u"（大正藏 T22n1431），本書校核之底未收此典，其文未及逐覆，故存其數而識所出。"
     u"又此數極言僧殘創傷之深、出罪之難。"
     u"若處末法邊地、二部僧數不具，依律意推衍：當依法移往足數之道場而求出罪；"
     u"若實不可得，當代律學實務多比照「邊地受戒減半」之開緣精神，"
     u"集結鄰近二部清淨大僧而作羯磨，或由行者親赴足數道場發露。制度之嚴在立威，不在斷生路。"),
    (3644, u"收徒資格的二十組門檻",
     u"#### 案例十五：驢自稱是牛——收徒資格的二十一組門檻與帶人責任（雜犍度）"),
    (3650, u"整整二十組門檻（每組五法）",
     u"佛陀隨即在律中連續開列了**二十一組門檻（每組五法）**——每組同一句式、各附一組反句，"
     u"律文於末自注「**五五為句**」——嚴格封死平庸者的收徒特權："),
    (3656, u"二十組門檻反覆追問的是",
     u"2. **考核重點在於「育人能力」而非「個人修行」**。二十一組門檻反覆追問的是："
     u"弟子生疑你能否開解？弟子病危你能否經理？"
     u"這表明僧團導師的定位是成熟的教育者，而非自娛自樂的清高者。"),
    (583, u"二十組五法：瞻病、開疑、斷諍",
     u"| 第十一章案例十五 | 雜犍度 | 二十一組五法：瞻病、開疑、斷諍，一樣不會就不能收徒 |"),
]

raw = io.open(HP.SRC, "rb").read()
SHA = hashlib.sha256(raw).hexdigest()[:12]
txt = raw.decode("utf-8-sig").replace(CR, u"\n")
book = txt.split(u"\n")
print(u"正本今量｜%d 行・%d B・sha %s" % (len(book), len(raw), SHA))

bad = []
for ln, needle, new in CUTS:
    cur = book[ln - 1]
    whole = (cur.strip() == new.strip())
    ok = needle in cur
    print(u"L%-5d｜鑰命中 %s｜全行覆寫 %s｜字 %d→%d" % (ln, u"✓" if ok else u"✗",
                                                        u"是" if whole else u"否", len(cur), len(new)))
    if not ok:
        bad.append((u"鑰不落", ln, needle[:20]))
    if cur.count(needle) != 1:
        bad.append((u"鑰於本行非唯一", ln, cur.count(needle)))
NEW = u"".join(n for _l, _k, n in CUTS)
dots = NEW.count(chr(0x30FB))
simp = sorted({c for c in NEW if c in MAP})
print(u"禁形｜U+30FB %d・簡形 %d 枚：%s" % (dots, len(simp), u"".join(simp) or u"無"))
if simp:
    bad.append((u"簡形", u"".join(simp)))
star = [(ln, n.count(u"**") % 2) for ln, _k, n in CUTS if n.count(u"**") % 2]
if star:
    bad.append((u"粗體不整", star))
print(u"粗體｜奇偶俱整%s" % (u"（病：%s）" % star if star else u""))
after = list(book)
for _ln, _needle, _new in CUTS:
    after[_ln - 1] = _new
AT = u"\n".join(after)
for kw, want in ((u"二十組", 1), (u"補足覆藏", 0), (u"整整二十組", 0)):
    c = AT.count(kw)
    print(u"落刀後殘留｜『%s』宜 %d，今計 %d" % (kw, want, c))
    if c != want:
        bad.append((u"殘留", kw, c))
print(u"（『二十組』之 1 在目錄 L294，俟 tocsync 以正文標題閉之）")
if bad:
    print(u"校目｜病：%s｜停刀" % bad)
    sys.exit(1)
print(u"校目｜俱中%s" % (u"（乾跑）" if u"--go" not in sys.argv else u""))
if u"--go" in sys.argv:
    lines = list(book)
    for ln, _needle, new in CUTS:
        lines[ln - 1] = new
    out = CR.join(lines).encode("utf-8")
    io.open(HP.bakpath(u"r147"), "wb").write(raw)
    io.open(HP.SRC, "wb").write(out)
    r = io.open(HP.SRC, "rb").read()
    assert r == out, u"覆讀不合"
    rr = r.decode("utf-8-sig").replace(CR, u"\n").split(u"\n")
    assert len(rr) == len(book), u"行數變了"
    print(u"落刀｜行數 %d 不變・位元組 %d→%d・sha %s→%s" % (
        len(rr), len(raw), len(r), SHA, hashlib.sha256(r).hexdigest()[:12]))
    for ln, _n, _new in CUTS:
        print(u"   L%-5d｜%s" % (ln, rr[ln - 1].strip()[:150]))
    print(u"殘掃｜『二十組』%d・『補足覆藏』%d・『五五為句』入冊 %d" % (
        sum(1 for x in rr if u"二十組" in x),
        sum(1 for x in rr if u"補足覆藏" in x),
        sum(1 for x in rr if u"五五為句" in x)))
else:
    print(u"試觀｜六刀之新文如下")
    for ln, _n, new in CUTS:
        print(u"   L%-5d｜%s" % (ln, new))
