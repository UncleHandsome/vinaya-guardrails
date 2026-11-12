# -*- coding: utf-8 -*-
"""第七十二波：附錄三第五節名相表再擴六組（結界・迦絺那衣・淨人・客比丘・阿蘭若・學處）。

   與 pair71rows 同法：漢形須其典實見、巴利形須見於六檔、見次俱自算；
   標「未見」之格須候补形俱 0 見。不合即擲，不落刀。
   用法：python -X utf8 _work/pair72rows.py [--write]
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
KEYS = [k for k, _ in CORPS]


def flat(d):
    b = []
    for fn in sorted(os.listdir(os.path.join(ROOT, d))):
        if not fn.endswith(u".txt"):
            continue
        t = io.open(os.path.join(ROOT, d, fn), encoding="utf-8",
                    errors="replace").read().replace(u"\r", u"")
        b.append(re.sub(u"[「」『』\n]", u"", t))
    return u"".join(b)


FLAT = {k: flat(d) for k, d in CORPS}
PD = os.path.join(ROOT, u"巴利律")
PALI = u"\n".join(io.open(os.path.join(PD, fn), encoding="utf-8",
                          errors="replace").read()
                  for fn in sorted(os.listdir(PD)) if fn.endswith(u".txt"))

ROWS = [
    (u"結界", u"sīmā",
     [u"結界・界相", u"結界・界相", u"結界・界相", u"結界・界相", u"結界"], {}),
    (u"迦絺那衣", u"kathina",
     [u"迦絺那衣・功德衣・安居衣", u"迦絺那衣・安居衣", u"迦絺那衣・安居衣・功德衣",
      u"迦絺那衣・安居衣", u"未見"],
     {4: [u"迦絺那衣", u"迦絺那", u"功德衣", u"安居衣", u"硬衣", u"鞞利", u"葛刺那"]}),
    (u"淨人", u"kappiya", [u"淨人"] * 5, {}),
    (u"客比丘", u"āgantuka",
     [u"客比丘", u"客比丘", u"客比丘・新來", u"客比丘・客僧", u"客苾芻・客僧"], {}),
    (u"阿蘭若", u"arañña",
     [u"阿蘭若・阿練若", u"阿練若・空閑處", u"阿蘭若・阿練若", u"阿練若・空閑處",
      u"阿蘭若・空閑處"], {}),
    (u"學處", u"sikkhāpada",
     [u"學法", u"學法", u"學法", u"學法", u"學處・學法"], {}),
]

bad = []
for han, pali, cells, unseen in ROWS:
    c = PALI.count(pali)
    if c < 1:
        bad.append(u"%s｜巴利『%s』實 %d 見" % (han, pali, c))
    for i, (k, cell) in enumerate(zip(KEYS, cells)):
        if cell == u"未見":
            for f in unseen.get(i, []):
                if FLAT[k].count(f):
                    bad.append(u"%s｜%s｜標未見而『%s』實 %d 見" % (han, k, f, FLAT[k].count(f)))
            if i not in unseen:
                bad.append(u"%s｜%s｜未見而無候补形可證" % (han, k))
            continue
        for f in cell.split(u"・"):
            if FLAT[k].count(f) < 1:
                bad.append(u"%s｜%s｜『%s』實 %d 見" % (han, k, f, FLAT[k].count(f)))
if bad:
    print(u"自證不合，不落刀：")
    for x in bad:
        print(u"  " + x)
    raise SystemExit(1)

new_rows = [u"| **%s**（%s，%d 見） | %s |"
            % (han, pali, PALI.count(pali), u" | ".join(cells))
            for han, pali, cells, _ in ROWS]
for r in new_rows:
    print(r)

LS = io.open(F2, encoding="utf-8").read().replace(u"\r", u"").split(u"\n")
k_anchor = next((i for i, l in enumerate(LS) if l.startswith(u"| **戒本**")), None)
if k_anchor is None:
    raise SystemExit(u"錨點未中（戒本列）")
if any(l.startswith(u"| **結界**") for l in LS):
    raise SystemExit(u"結界列已存在，不落第二刀")
OLD_INTRO = next((l for l in LS if l.startswith(u"> 本表就本地五部語料所見之漢譯異名")), None)
if OLD_INTRO is None or sum(1 for l in LS if l == OLD_INTRO) != 1:
    raise SystemExit(u"導言之錨未中或不唯一")
NEW_INTRO = OLD_INTRO.replace(u"取十七組核心名相並列（今十七組）",
                              u"取二十三組核心名相並列（今二十三組）")
if NEW_INTRO == OLD_INTRO:
    raise SystemExit(u"導言宣稱之改寫未命中")
OLD_NOTE = next((l for l in LS if l.startswith(u"**說明**：一、四分「遮不至白衣家」")), None)
NEW_NOTE = (OLD_NOTE.rstrip(u"。")
            + u"；十一、巴利形之拼寫一依本地語料原樣（此檔『kaṭhina』作 kathina，無下加點），不作正字之改定；"
              u"十二、『迦絺那衣』在根有本地所收五十卷中檢不得（諸異寫俱 0 見），如實作『未見』，不強為之名。")

print(u"\n插入點：L%d（戒本列之後）；導言改宣二十三組；說明增第十一・十二條" % (k_anchor + 1))
if u"--write" not in sys.argv:
    print(u"（乾跑，未落刀）")
    raise SystemExit(0)
bak = os.path.join(ROOT, u"_archive", u"備份", u"AI清理前",
                   u"w72_如法推尋：僧伽憲政、法權審理與修復正義.txt")
io.open(bak, "w", encoding="utf-8", newline="").write(u"\r\n".join(LS))
out = []
for i, l in enumerate(LS):
    if l == OLD_INTRO:
        out.append(NEW_INTRO)
    elif i == k_anchor:
        out.append(l)
        out.extend(new_rows)
    elif l == OLD_NOTE:
        out.append(NEW_NOTE)
    else:
        out.append(l)
txt = u"\r\n".join(out)
assert txt.count(u"\n") == txt.count(u"\r\n"), u"CRLF 之防破"
open(F2, "wb").write(txt.encode("utf-8"))
print(u"落刀：%d 行 → %d 行；備份 w72_" % (len(LS), len(out)))
