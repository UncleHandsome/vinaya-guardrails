# -*- coding: utf-8 -*-
"""第 183 輪・自查甲：negchk 丙軸『0 式』宣稱之**段級反查**（唯讀）。

緣起：182 輪我以自造 needle「查無」而誤刪尼115 真文。丙軸之 0 式帳，器量的是**全庫**之缺，
    而其中多條宣稱實指**一案一段**之缺——粒度不及處，全庫 0 見不足以證段級之無，
    全庫有見亦不足以駁段級之缺。故本探針改以「案段之窗」為量域：
    ① 先在書中定位該宣稱所在之案例（知其管轄）；
    ② 再以律之實句錨定該案之因緣，取 ±1200 字窗；
    ③ 於窗內以**寬軸**（單字・核心詞素・同義異形）各搜一遍，印命中與上下文，供目驗。
凡窗內寬軸有命中者，須逐條判：其文是否即我所刪之場景（若是，則為第二樁誤刪）。
"""
import os as _hp_os
import sys as _hp_sys

_ROOT = _hp_os.path.dirname(_hp_os.path.dirname(_hp_os.path.abspath(__file__)))
_hp_sys.path.insert(0, _ROOT)
_hp_sys.path.insert(1, _hp_os.path.join(_ROOT, "_work"))
import hulan_path as HP
import io
import os
import re
import sys
import glob
from corpslice import slice_raw

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
BOOK = io.open(HP.SRC, encoding="utf-8-sig").read().replace(u"\r\n", u"\n")
BL = BOOK.split(u"\n")
CORP = {}
for f in sorted(glob.glob(os.path.join(_ROOT, u"原文", u"*.txt"))):
    CORP[os.path.basename(f)] = re.sub(r"\s*", u"", io.open(f, encoding="utf-8-sig", errors="replace").read())

# (宣稱之鍵, 律中定案之錨, 寬軸, 窗半徑)
CASES = [
    (u"律中不記換算", u"不與取", [u"換", u"算", u"直", u"價", u"錢", u"估"], 1500),
    (u"未及糞穢", u"草覆地", [u"糞", u"穢", u"不淨", u"草覆"], 1200),
    (u"律不記官兵圍寺之事", u"父母夫主皆來將去", [u"兵", u"圍", u"軍", u"捉", u"閉", u"繫", u"王"], 1200),
    (u"律但記其事，不記其心", u"我有如是如是因緣不得起迎逆", [u"辱", u"屈", u"慚", u"愧", u"感", u"心"], 1500),
    (u"也未記長老尼的心理", u"八不可違法", [u"自尊", u"療", u"心理", u"心", u"辱", u"苦"], 1800),
    (u"律於難陀但記", u"時難陀亦懷慚愧", [u"王族", u"釋", u"戀", u"野", u"竊", u"奪", u"慢", u"傲"], 1500),
    (u"律不記其內心", u"時難陀亦懷慚愧", [u"神", u"天", u"扮", u"自", u"慢"], 1500),
    (u"全段隻字未及蒜之藥性或情欲", u"蒜", [u"藥", u"欲", u"情", u"興", u"陽", u"辛", u"溫"], 1200),
    (u"非幕後造謠", u"諸比丘尼有愛", [u"謠", u"謗", u"誹", u"背後", u"山頭", u"私"], 1500),
    (u"不言二字音近", u"受師教不審諦", [u"音", u"聲", u"近", u"誤", u"傳", u"錯"], 1500),
    (u"不記林園與象王之緣", u"象王", [u"林", u"園", u"象", u"樹"], 1200),
    (u"未記誰是王妃", u"王妃", [u"妃", u"公主", u"王女", u"夫人", u"剎利", u"種"], 1200),
]


def book_where(key):
    hits = [n for n, s in enumerate(BL) if key in s]
    out = []
    for n in hits:
        case = next((BL[k] for k in range(n, -1, -1) if BL[k].startswith(u"#### 案例")), u"（卷首）")
        out.append((n + 1, case.strip()[:44]))
    return out


def corp_win(anchor, radius):
    f, seg = slice_raw(anchor)
    if seg is None:
        return None, None, None
    txt = CORP[f]
    i = txt.find(re.sub(r"\s*", u"", seg))
    if i < 0:
        return f, None, None
    return f, txt[max(0, i - radius):i + len(seg) + radius], i


print(u"== 丙軸 0 式之段級反查：%d 案 ==" % len(CASES))
for key, anchor, axes, rad in CASES:
    print(u"\n── 【%s】" % key)
    for n, c in book_where(key):
        print(u"   書 L%-5d｜%s" % (n, c))
    if not book_where(key):
        print(u"   ⚠ 書中查無此宣稱之鍵（帳與文恐已脫節）")
    f, win, i = corp_win(anchor, rad)
    if win is None:
        print(u"   ⚠ 律中定案之錨查無：%s" % anchor)
        continue
    print(u"   律｜%s・錨『%s』・窗 %d 字" % (f, anchor, len(win)))
    for a in axes:
        idx = [m.start() for m in re.finditer(re.escape(a), win)]
        if not idx:
            print(u"     %-4s 0" % a)
            continue
        print(u"     %-4s %d 見" % (a, len(idx)))
        for j in idx[:3]:
            print(u"        …%s…" % win[max(0, j - 34):j + 40])