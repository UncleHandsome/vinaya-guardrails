# -*- coding: utf-8 -*-
"""第七十五波：附錄三第五節名相表再擴七組（階位與人物：和尚・阿闍梨・沙彌・式叉摩那・比丘尼・具足戒・二部僧）。

   同前三道自證（漢形實見・巴利形見於六檔・見次自算；『未見』格須候补形俱 0 見）。
   用法：python -X utf8 _work/pair75rows.py [--write]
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
    (u"和尚", u"upajjhāya",
     [u"和尚・和上", u"和尚", u"和上・和尚", u"和上・和尚", u"親教師"], {}),
    (u"阿闍梨", u"ācariya",
     [u"阿闍梨・阿梨", u"阿闍梨・阿梨", u"阿闍梨", u"阿闍梨・阿梨", u"阿遮利耶・軌範師"], {}),
    (u"沙彌", u"sāmaṇera", [u"沙彌"] * 5, {}),
    (u"式叉摩那", u"sikkhamānā",
     [u"式叉摩那", u"式叉摩那", u"式叉摩尼", u"式叉摩尼", u"正學女"], {}),
    (u"比丘尼", u"bhikkhunī",
     [u"比丘尼", u"比丘尼", u"比丘尼", u"比丘尼", u"苾芻尼"], {}),
    (u"具足戒", u"upasampadā",
     [u"具足戒・大戒", u"具足戒・大戒", u"具足戒・大戒", u"具足戒", u"近圓"], {}),
    (u"二部僧", u"ubhato",
     [u"二部僧", u"二部僧", u"二部僧・兩部僧", u"二部僧", u"二部僧"], {}),
]

bad = []
for han, pali, cells, unseen in ROWS:
    if PALI.count(pali) < 1:
        bad.append(u"%s｜巴利『%s』實 %d 見" % (han, pali, PALI.count(pali)))
    for i, (k, cell) in enumerate(zip(KEYS, cells)):
        if cell == u"未見":
            for f in unseen.get(i, []):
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

new_rows = [u"| **%s**（%s，%d 見） | %s |"
            % (han, pali, PALI.count(pali), u" | ".join(cells))
            for han, pali, cells, _ in ROWS]
for r in new_rows:
    print(r)

LS = io.open(F2, encoding="utf-8").read().replace(u"\r", u"").split(u"\n")
k_anchor = next((i for i, l in enumerate(LS) if l.startswith(u"| **學處**")), None)
if k_anchor is None:
    raise SystemExit(u"錨點未中（學處列）")
if any(l.startswith(u"| **和尚**") for l in LS):
    raise SystemExit(u"和尚列已存在，不落第二刀")
OLD_INTRO = next((l for l in LS if l.startswith(u"> 本表就本地五部語料所見之漢譯異名")), None)
if OLD_INTRO is None or sum(1 for l in LS if l == OLD_INTRO) != 1:
    raise SystemExit(u"導言之錨未中或不唯一")
NEW_INTRO = OLD_INTRO.replace(u"取二十三組核心名相並列（今二十三組）",
                              u"取三十組核心名相並列（今三十組）")
if NEW_INTRO == OLD_INTRO:
    raise SystemExit(u"導言宣稱之改寫未命中")
OLD_NOTE = next((l for l in LS if l.startswith(u"**說明**：一、四分「遮不至白衣家」")), None)
NEW_NOTE = (OLD_NOTE.rstrip(u"。")
            + u"；十三、階位之譯式亦依實形並列：『和尚』與『和上』、『摩那』與『摩尼』、『比丘尼』與『苾芻尼』、"
              u"『具足戒』與義淨之『近圓』；義淨譯 ācariya 作『阿遮利耶』或『軌範師』，譯 sikkhamāṇā 作『正學女』。")

print(u"\n插入點：L%d（學處列之後）；導言改宣三十組；說明增第十三條" % (k_anchor + 1))
if u"--write" not in sys.argv:
    print(u"（乾跑，未落刀）")
    raise SystemExit(0)
bak = os.path.join(ROOT, u"_archive", u"備份", u"AI清理前",
                   u"w75_如法推尋：僧伽憲政、法權審理與修復正義.txt")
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
print(u"落刀：%d 行 → %d 行；備份 w75_" % (len(LS), len(out)))
