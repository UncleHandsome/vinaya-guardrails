# -*- coding: utf-8 -*-
"""第七十波之測：四波羅夷於六典之號與序（只量，不落刀）。

   法：先定各典「波羅夷篇」之起點（篇題之第一次出現），再於其後之窗口內取四戒之關鍵句位移，
   以位移定序；並搜『第N波羅夷／N法』之明標。窗口以篇題到下一篇題為止，免跨篇誤抓。
   用法：python -X utf8 _work/pair70para.py
"""
import io
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIRS = [(u"四分", u"原文"), (u"五分", u"五分律"), (u"十誦", u"十誦律"),
        (u"僧祇", u"摩訶僧祇律"), (u"根有", u"根本說一切有部律"), (u"巴利", u"巴利律")]
HEAD = {u"四分": u"波羅夷法", u"五分": u"波羅夷法", u"十誦": u"四波羅夷法",
        u"僧祇": u"四波羅夷法", u"根有": u"波羅市迦法", u"巴利": u"Pārājika"}
# 四戒之關鍵句（各典或用異字，故一戒列數式）
KEYS = [(u"婬", [u"行婬", u"婬欲", u"不淨行", u"婬行", u"行淫", u"methun"]),
        (u"盜", [u"不與取", u"偷羅遮?", u"劫盗", u"盜心", u"adinn"]),
        (u"殺", [u"故自手絕人命", u"殺人", u"手自殺", u"故殺", u"manusamvarana", u"ghat"]),
        (u"妄語", [u"大妄語", u"過人法", u"圣法", u"聖法", u"abhisam"])]


def load(d):
    b = []
    for fn in sorted(os.listdir(os.path.join(ROOT, d))):
        if not fn.endswith(u".txt"):
            continue
        b.append(re.sub(u"[「」『』\n]", u"",
                        io.open(os.path.join(ROOT, d, fn), encoding="utf-8",
                                errors="replace").read().replace(u"\r", u"")))
    return u"".join(b)


for key, d in DIRS:
    T = load(d)
    h = HEAD[key]
    i0 = T.find(h)
    if i0 < 0:
        print(u"%-4s 篇題未見：%s" % (key, h))
        continue
    win = T[i0:i0 + 60000]
    pos = []
    for name, forms in KEYS:
        j = min([win.find(f) for f in forms if win.find(f) >= 0] or [-1])
        pos.append((name, j))
    order = [n for n, j in sorted([p for p in pos if p[1] >= 0], key=lambda x: x[1])]
    print(u"%-4s 篇題@%d｜四戒位移 %s｜序 %s"
          % (key, i0, u" ".join(u"%s:%d" % (n, j) for n, j in pos),
             u"→".join(order) if len(order) == 4 else u"⚠未齊(%d)" % len(order)))
    m = re.findall(u"第[一二三四]波羅[夷市]迦?", win[:20000])
    m2 = re.findall(u"[一二三四]法", win[:20000])
    print(u"     明標『第N波羅夷』%s｜『N法』%s" % (m[:6], m2[:8]))
