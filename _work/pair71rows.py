# -*- coding: utf-8 -*-
"""第七十一波：附錄三第五節名相表再擴四組（波羅提提舍尼・眾學法・滅諍・戒本）。

   與 pair68rows／pair69pali 同法：漢形須其典實見，巴利形須見於《巴利律》六檔，
   見次俱自算後掛註；未見之格須候补形俱 0 見。不合即擲，不落刀。
   （另測『犍度』一組：漢四部篇次之單位不作此名，唯四分見『犍度』，故不列為名相之組。）
   用法：python -X utf8 _work/pair71rows.py [--write]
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

# (漢名, 巴利詞幹, 五格〔四分・五分・十誦・僧祇・根有〕, 未見格候补形)
ROWS = [
    (u"波羅提提舍尼", u"pāṭidesanīya",
     [u"波羅提提舍尼・悔過法", u"波羅提提舍尼・悔過法", u"波羅提提舍尼・波羅提舍尼",
      u"波羅提提舍尼・悔過法", u"提舍尼・波羅提提舍尼"], {}),
    (u"眾學法", u"Sekhiya",
     [u"眾學法", u"眾學法", u"眾學法", u"眾學法", u"眾學法"], {}),
    (u"滅諍", u"Adhikaraṇasamatha",
     [u"滅諍・滅諍法", u"滅諍・滅諍法", u"滅諍・滅諍法", u"滅諍・滅諍法", u"滅諍・滅諍法"], {}),
    (u"戒本", u"pātimokkha",
     [u"波羅提木叉・戒本", u"波羅提木叉", u"波羅提木叉", u"波羅提木叉",
      u"波羅提木叉・別解脫戒經"], {}),
]
KEYS = [k for k, _ in CORPS]
bad = []
for han, pali, cells, unseen in ROWS:
    c = PALI.count(pali)
    if c < 1:
        bad.append(u"%s｜巴利詞幹『%s』實 %d 見" % (han, pali, c))
    for k, cell in zip(KEYS, cells):
        if cell == u"未見":
            for f in unseen.get(KEYS.index(k), []):
                if FLAT[k].count(f):
                    bad.append(u"%s｜%s｜標未見而『%s』實見" % (han, k, f))
            continue
        for f in cell.split(u"・"):
            if FLAT[k].count(f) < 1:
                bad.append(u"%s｜%s｜『%s』實 %d 見" % (han, k, f, FLAT[k].count(f)))
if bad:
    print(u"自證不合，不落刀：")
    for x in bad:
        print(u"  " + x)
    raise SystemExit(1)

new_rows = []
for han, pali, cells, _ in ROWS:
    new_rows.append(u"| **%s**（%s，%d 見） | %s |"
                    % (han, pali, PALI.count(pali), u" | ".join(cells)))
for r in new_rows:
    print(r)

LS = io.open(F2, encoding="utf-8").read().replace(u"\r", u"").split(u"\n")
k_anchor = next((i for i, l in enumerate(LS) if l.startswith(u"| **羯磨**")), None)
if k_anchor is None:
    raise SystemExit(u"錨點未中（羯磨列）")
if any(l.startswith(u"| **波羅提提舍尼**") for l in LS):
    raise SystemExit(u"波羅提提舍尼列已存在，不落第二刀")
OLD_INTRO = next((l for l in LS if l.startswith(u"> 本表就本地五部語料所見之漢譯異名")), None)
if OLD_INTRO is None or sum(1 for l in LS if l == OLD_INTRO) != 1:
    raise SystemExit(u"導言之錨未中或不唯一")
NEW_INTRO = OLD_INTRO.replace(u"取十三組核心名相並列（今十三組）",
                              u"取十七組核心名相並列（今十七組）")
if NEW_INTRO == OLD_INTRO:
    raise SystemExit(u"導言宣稱之改寫未命中")
OLD_NOTE = next((l for l in LS if l.startswith(u"**說明**：一、四分「遮不至白衣家」")), None)
NEW_NOTE = (OLD_NOTE.rstrip(u"。")
            + u"；九、『犍度』一組不列——漢四部之篇次單位各作『分』『誦』等，不名犍度（唯四分間見『犍度』之稱），"
              u"強列則五部之形不齊，失比對之用；十、巴利形一欄仍本地語料之原形，其篇題首字母大寫者（如 Sekhiya・Adhikaraṇasamatha）亦依其舊。")

print(u"\n插入點：L%d（羯磨列之後）；導言改宣十七組；說明增第九・十兩條" % (k_anchor + 1))
if u"--write" not in sys.argv:
    print(u"（乾跑，未落刀）")
    raise SystemExit(0)
bak = os.path.join(ROOT, u"_archive", u"備份", u"AI清理前",
                   u"w71_如法推尋：僧伽憲政、法權審理與修復正義.txt")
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
print(u"落刀：%d 行 → %d 行；備份 w71_" % (len(LS), len(out)))
