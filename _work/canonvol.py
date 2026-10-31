# -*- coding: utf-8 -*-
"""漢譯五典之卷別定位器（canonvol，第 127 輪立）——引文落在何卷，由此器反查，不憑記憶。

口徑・三條：
一・卷題須自原文「行首」取。根有之卷題與次行「三藏法師義淨奉制譯」在折標點後黏成一三（corpchk 之教），
    四分・十誦・僧祇之卷題或長或短，故一律以行首之全稱為錨，不以通配之「卷第」求（通配會拾入
    「卷第二十六」之他事引用，十誦律 01-10 檔即因此多出 26・27・29 三枚）。
二・段內文字逐段折標點，故 vols() 以 norm(q) 在段中求；重見之文全數返回，由用者自擇，器不代斷。
三・卷數與宣稱對帳：四分 60・五分 30・十誦 61・僧祇 40・根有 50（別立尼律 20），缺者自印。
用法：python -X utf8 _work/canonvol.py            # 自證五典之卷別索引
      python -X utf8 _work/canonvol.py --q 部名 引文   # 反查一卷之所在
"""
import io
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, "_work"))
import hulan_path as HP
import _tk
import wufen
import shisong
import sengqi
import genyou

R = HP.ROOT
CN = u"一二三四五六七八九十"

RE = {
    # (部名, 檔夾, 檔單之鍵, 卷題之錨, 折標點之函, 應有之卷數, 取卷題之式)
    # 式＝line：卷題自/raw 之行首取（根有必用此式，否則「卷一」與次行「三藏」黏成「一三」）；
    # 式＝flat：卷題於折標點後之連寫中求（四分律之卷題不在行首，行首式只得 2 枚，故取此式）。
    u"四分": [(u"四分律", u"原文", None, re.compile(u"四分律卷第?([一二三四五六七八九十]+)"),
               _tk.norm, 60, u"flat")],
    u"五分": [(u"五分律", u"五分律", u"FILES",
               re.compile(u"(?m)^.{0,14}五分律卷第?([一二三四五六七八九十]+)"), wufen.norm, 30, u"line")],
    u"十誦": [(u"十誦律", u"十誦律", u"FILES",
               re.compile(u"(?m)^十誦律卷第?([一二三四五六七八九十]+)"), shisong.norm, 61, u"line")],
    u"僧祇": [(u"僧祇", u"摩訶僧祇律", u"FILES",
               re.compile(u"(?m)^摩訶僧祇律卷第?([一二三四五六七八九十]+)"), sengqi.norm, 40, u"line")],
    u"根有": [(u"根有", u"根本說一切有部律", u"files", re.compile(
        u"(?m)^根本說一切有部(苾芻尼)?毘奈耶卷第?([一二三四五六七八九十]+)"), genyou.norm, 70, u"line")],
}


def cn2int(s):
    if len(s) == 1:
        return 10 if s == u"十" else CN.index(s) + 1
    if s[0] == u"十":
        return 10 + CN.index(s[1]) + 1
    t = CN.index(s[0]) + 1
    if len(s) == 2 or s[1] == u"十":
        return t * 10 + (CN.index(s[2]) + 1 if len(s) > 2 else 0)
    return t * 10 + CN.index(s[1]) + 1


def filelist(folder, key):
    p = os.path.join(R, folder)
    if key is None:
        return [os.path.join(p, f) for f in sorted(os.listdir(p)) if f.endswith(u".txt")]
    if key == u"FILES":
        files = {u"五分律": wufen.FILES, u"十誦律": shisong.FILES,
                 u"摩訶僧祇律": sengqi.FILES}[folder]
    else:
        files = genyou.files()
    return [f if os.path.isabs(f) else os.path.join(p, f) for f in files]


_IDX = {}


def _lab(canon, m):
    if canon == u"根有":
        return (100 if m.group(1) else 0) + cn2int(m.group(2))
    return cn2int(m.group(1))


def index(canon):
    """回傳 [(卷標, 折標點之段文)]，以卷標為序；根有尼律之卷標加 100 計。"""
    if canon in _IDX:
        return _IDX[canon]
    name, folder, key, rx, nf, _exp, mode = RE[canon][0]
    cuts, stream = [], []
    for path in filelist(folder, key):
        t = io.open(path, encoding="utf-8", newline="").read()
        if mode == u"line":
            base = sum(len(x) for x in stream)
            for m in rx.finditer(t):
                cuts.append((base + m.start(), _lab(canon, m)))
            stream.append(t)
        else:                      # flat：先合檔並折標點，卷題於連寫中求
            stream.append(nf(t))
    full = u"".join(stream)
    if mode == u"line":
        cuts.sort()
    else:
        cuts = [(m.start(), _lab(canon, m)) for m in rx.finditer(full)]
    segs = []
    for i, (pos, lab) in enumerate(cuts):
        end = cuts[i + 1][0] if i + 1 < len(cuts) else len(full)
        segs.append((lab, full[pos:end] if mode == u"flat" else nf(full[pos:end])))
    segs.sort(key=lambda x: x[0])
    _IDX[canon] = segs
    return segs


def vols(canon, q):
    segs = index(canon)
    nf = RE[canon][0][4]
    parts = [nf(p) for p in re.split(u"…+", q) if nf(p)]   # 兩端同口徑：段文已折標點，引文亦須折
    if not parts:
        return []
    labs = set()
    for lab, s in segs:
        if all(p in s for p in parts):
            labs.add(lab)
    return sorted(labs)


def label(canon, v):
    if canon == u"根有" and v >= 100:
        return u"尼卷%d" % (v - 100)
    return u"卷%d" % v


EXP = {u"四分": range(1, 61), u"五分": range(1, 31), u"十誦": range(1, 62),
       u"僧祇": range(1, 41), u"根有": list(range(1, 51)) + list(range(101, 121))}
# 可核之部：有四部之卷題可反查；四分本地之檔無逐卷之題（行首只得二枚），巴利無卷。
VERIFIABLE = (u"五分", u"十誦", u"僧祇", u"根有")


def verify(canon):
    """回傳（缺號之卷標列，是否升冪）；用者須先自證其底，再判他人之卷次。"""
    labs = [lab for lab, _ in index(canon)]
    miss = [v for v in EXP[canon] if v not in set(labs)]
    mono = all(b >= a for a, b in zip(labs, labs[1:]))
    return miss, mono


if __name__ == u"__main__":
    A = sys.argv[1:]
    if u"--q" in A:
        i = A.index(u"--q")
        canon, q = A[i + 1], A[i + 2]
        print(u"%s｜%s｜%s" % (canon, q[:30],
                               u"、".join(label(canon, v) for v in vols(canon, q)) or u"查無"))
        sys.exit(0)
    bad = []
    for canon in (u"四分", u"五分", u"十誦", u"僧祇", u"根有"):
        name, folder, key, rx, nf, exp, mode = RE[canon][0]
        segs = index(canon)
        labs = [lab for lab, _ in segs]
        miss, mono = verify(canon)
        nchar = sum(len(s) for _, s in segs)
        print(u"%-4s｜%s・卷題 %d 枚・去重 %d（宜 %d）・缺號 %d・單調 %s・段內字 %d｜可核 %s" % (
            canon, mode, len(labs), len(set(labs)), exp, len(miss), mono, nchar,
            u"是" if canon in VERIFIABLE else u"否"))
        if canon in VERIFIABLE and (miss or not mono):
            bad.append(u"%s（缺 %s・單調 %s）" % (
                canon, u"、".join(str(x) for x in miss[:8]) or u"無", mono))
    print(u"自證｜可核四部%s｜四分（本地之檔無逐卷之題，不標不破）" % (
        u"卷別俱合" if not bad else u"不合：%s" % u"；".join(bad)))
    sys.exit(1 if bad else 0)
