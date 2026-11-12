# -*- coding: utf-8 -*-
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
import pymupdf as fitz

ROOT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "_print")
JOBS = [
    (u"起心動念_四分律的心智顯微鏡與唯識解剖_影印版.pdf",
     [u"部派之鏡・野狐驅逐師子", u"部派之鏡・手不觸寶", u"部派之鏡・孝親重罪",
      u"部派之鏡・世間五大賊", u"部派之鏡・顧影自憐"]),
    (u"如法推尋_僧伽憲政法權審理與修復正義_影印版.pdf",
     [u"部派之鏡・僧制不越佛制", u"部派之鏡・遙授具足", u"部派之鏡・產尼差伴",
      u"僧制不越佛制", u"遙授具足", u"產尼差伴"]),
]
for fn, terms in JOBS:
    p = os.path.join(ROOT, fn)
    d = fitz.open(p)
    W = d[0].rect.width
    print(u"###", fn, u"pages", len(d), u"W", W)
    for t in terms:
        hits = []
        for i, pg in enumerate(d):
            for r in pg.search_for(t):
                hits.append((i + 1, round(r.x0, 1), round(r.x1, 1), round(r.y0, 1)))
        print(u"  ", t, u"→", hits[:5], u"max x1", max([h[2] for h in hits] or [0]))
    d.close()
