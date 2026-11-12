# -*- coding: utf-8 -*-
"""第六十八波：附錄三第五節「五部律名相對譯表」由四組擴為十二組。

   口徑（自證不合即擲，不落刀）：
   ① 所列之形須於其典實見 ≥2 例（同義之泛用語不列，如『長養』『作業』『隨意』之常言）；
   ② 標「未見」之格，須其候补诸形於該典俱 0 見；
   ③ 一格兩形者，須依其典之頻數為序（多者在前）。
   用法：python -X utf8 _work/pair68rows.py [--write]
"""
import io
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F2 = os.path.join(ROOT, u"如法推尋：僧伽憲政、法權審理與修復正義.txt")
CORPS = [(u"四分", u"原文"), (u"五分", u"五分律"), (u"十誦", u"十誦律"),
         (u"僧祇", u"摩訶僧祇律"), (u"根有", u"根本說一切有部律")]
FLAT = {}
for key, d in CORPS:
    buf = []
    for fn in sorted(os.listdir(os.path.join(ROOT, d))):
        if not fn.endswith(u".txt"):
            continue
        t = io.open(os.path.join(ROOT, d, fn), encoding="utf-8",
                    errors="replace").read().replace(u"\r", u"")
        buf.append(re.sub(u"[「」『』\n]", u"", t))
    FLAT[key] = u"".join(buf)
KEYS = [k for k, _ in CORPS]

# (名相欄, 五格〔四分・五分・十誦・僧祇・根有〕, 未見格之候补形 {列序: [形…]})
ROWS = [
    (u"**波羅夷**（Pārājika）",
     [u"波羅夷", u"波羅夷", u"波羅夷", u"波羅夷", u"波羅市迦"], {}),
    (u"**僧殘**（Saṅghādisesa／梵 Saṅghāvaśeṣa）",
     [u"僧伽婆尸沙・僧殘", u"僧伽婆尸沙・僧殘", u"僧伽婆尸沙・僧殘",
      u"僧伽婆尸沙・僧殘", u"僧伽伐尸沙・僧殘"], {}),
    (u"**偷蘭遮**（Thullaccaya）",
     [u"偷蘭遮", u"偷蘭遮", u"偷蘭遮", u"偷蘭遮", u"未見"],
     {4: [u"偷蘭遮", u"渝蘭遮", u"窬蘭遮", u"蘭遮", u"粗罪"]}),
    (u"**波逸提**（Pācittiya）",
     [u"波逸提・波夜提", u"波逸提", u"波夜提・波逸提", u"波夜提・波逸提", u"波逸底迦"], {}),
    (u"**突吉羅**（Duṣkṛta／巴 Dukkaṭa）",
     [u"突吉羅", u"突吉羅", u"突吉羅", u"突吉羅", u"惡作"], {}),
    (u"**布薩**（Uposatha）",
     [u"布薩", u"布薩", u"布薩", u"布薩", u"褒灑陀"], {}),
    (u"**自恣**（Pavāraṇā）",
     [u"自恣", u"自恣", u"自恣", u"自恣", u"隨意事"], {}),
    (u"**安居**（Vassa／梵 Varṣa）",
     [u"安居", u"安居", u"安居", u"安居・雨安居", u"安居・坐夏"], {}),
    (u"**羯磨**（Kamma／梵 Karman）",
     [u"羯磨", u"羯磨", u"羯磨", u"羯磨", u"羯磨"], {}),
]

bad = []
for lemma, cells, unseen in ROWS:
    nm = lemma.split(u"（")[0].strip(u"*")
    for i, (k, cell) in enumerate(zip(KEYS, cells)):
        if cell == u"未見":
            for f in unseen.get(i, []):
                c = FLAT[k].count(f)
                if c:
                    bad.append(u"%s｜%s｜標未見而『%s』實 %d 見" % (nm, k, f, c))
            if i not in unseen:
                bad.append(u"%s｜%s｜未見而無候补形可證" % (nm, k))
            continue
        fs = cell.split(u"・")
        cnt = [FLAT[k].count(f) for f in fs]
        for f, c in zip(fs, cnt):
            if c < 2:
                bad.append(u"%s｜%s｜『%s』實 %d 例（<2）" % (nm, k, f, c))
        if len(fs) > 1 and cnt != sorted(cnt, reverse=True):
            bad.append(u"%s｜%s｜頻序不合：%s %s" % (nm, k, cell, cnt))
if bad:
    print(u"自證不合，不落刀：")
    for x in bad:
        print(u"  " + x)
    raise SystemExit(1)

new_rows = [u"| %s | %s |" % (lemma, u" | ".join(cells)) for lemma, cells, _ in ROWS]
for r in new_rows:
    print(r)

LS = io.open(F2, encoding="utf-8").read().replace(u"\r", u"").split(u"\n")
k_anchor = next((i for i, l in enumerate(LS) if l.startswith(u"| **下意**")), None)
if k_anchor is None:
    raise SystemExit(u"錨點未中（下意列）")
if any(l.startswith(u"| **波羅夷**") for l in LS):
    raise SystemExit(u"波羅夷列已存在，不落第二刀")
OLD_INTRO = next((l for l in LS if l.startswith(u"> 本表就本地五部語料所見之漢譯異名")), None)
if OLD_INTRO is None or sum(1 for l in LS if l == OLD_INTRO) != 1:
    raise SystemExit(u"導言之錨未中或不唯一")
NEW_INTRO = (u"> 本表就本地五部語料所見之漢譯異名，取十二組核心名相並列（今十二組）。"
             u"凡於其典再見（≥2 例）且確為本制之名者方列，同義之泛用語不列；"
             u"未見者如實作「未見」，不以他部之文補之。梵巴原語依學界通行之形，僅供對照，不作逐字之宣稱。")
OLD_NOTE = u"**說明**：一、四分「遮不至白衣家」為下意羯磨之別名"
k_note = next((i for i, l in enumerate(LS) if l.startswith(OLD_NOTE)), None)
if k_note is None:
    raise SystemExit(u"說明之錨未中")
NEW_NOTE = (LS[k_note].rstrip(u"。")
            + u"；五、根有譯布薩作『褒灑陀』、譯自恣作『隨意事』，其單字『隨意』與五部俱有之『長養』『作業』"
              u"乃同義之泛用，不列為名相；六、一格兩形者依其典之頻數為序，多者在前。")

print(u"\n插入點：L%d（下意列之後）；導言與說明各一改" % (k_anchor + 1))
if u"--write" not in sys.argv:
    print(u"（乾跑，未落刀）")
    raise SystemExit(0)

bak = os.path.join(ROOT, u"_archive", u"備份", u"AI清理前",
                   u"w68_如法推尋：僧伽憲政、法權審理與修復正義.txt")
io.open(bak, "w", encoding="utf-8", newline="").write(u"\r\n".join(LS))
out = []
for i, l in enumerate(LS):
    if l == OLD_INTRO:
        out.append(NEW_INTRO)
    elif i == k_note:
        out.append(NEW_NOTE)
    elif i == k_anchor:
        out.append(l)
        out.extend(new_rows)
    else:
        out.append(l)
txt = u"\r\n".join(out)
assert txt.count(u"\n") == txt.count(u"\r\n"), u"CRLF 之防破"
open(F2, "wb").write(txt.encode("utf-8"))
print(u"落刀：%d 行 → %d 行；備份 w68_" % (len(LS), len(out)))
