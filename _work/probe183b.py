# -*- coding: utf-8 -*-
"""第 183 輪・自查乙：0 式宣稱之**條界窗**反查（唯讀）。

甲探針之病：±1200 字之固定窗會跨條，鄰條之文遂冒充本案之文（蒜戒窗內之『婬欲』11 見，
    實出第51・53條；難陀窗內之『自』21 見，實出覆瘡衣諸制）。故乙探針改以**條界**為窗：
    左界＝錨前最近之「(N竟)」段標，右界＝錨後最近之段標（無段標者以「痛惱所纏」為尾）。
    窗內再搜寬軸，命中者印上下文，供目驗其是否即我所刪之場景。
另：甲之錨有三處不中或錯位（王妃・草覆地・象王），今各改以書中實引之律句定案。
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
CORP = {}
for f in sorted(glob.glob(os.path.join(_ROOT, u"原文", u"*.txt"))):
    CORP[os.path.basename(f)] = re.sub(r"\s*", u"", io.open(f, encoding="utf-8-sig", errors="replace").read())
SEG = re.compile(u"\\([〇零一二三四五六七八九十百]+竟?\\)")
TAIL = u"痛惱所纏"

# (書中之宣稱, 定案之錨, 寬軸)
CASES = [
    (u"未及糞穢（草覆地）", u"云何草覆地", [u"糞", u"穢", u"臭", u"不淨", u"草"]),
    (u"不記林園與象王之緣", u"以神足力從拘睒彌還舍衛國", [u"林", u"園", u"象", u"樹", u"王"]),
    (u"未記誰是王妃", u"五百比丘尼", [u"妃", u"公主", u"王女", u"夫人", u"剎利", u"種", u"賤"]),
    (u"也未記長老尼的心理", u"聽百歲比丘尼見新受戒比丘", [u"心", u"辱", u"苦", u"療", u"自尊", u"慚", u"愧"]),
    (u"全段隻字未及蒜之藥性或情欲", u"蒜", [u"藥", u"欲", u"情", u"興", u"陽", u"辛", u"溫", u"氣"]),
    (u"律於難陀但記", u"時難陀亦懷慚愧", [u"王族", u"釋", u"戀", u"野", u"竊", u"奪", u"慢", u"傲", u"神"]),
    (u"不言二字音近", u"受師教不審諦", [u"音", u"聲", u"近", u"誤", u"傳", u"錯"]),
    (u"非幕後造謠", u"諸比丘尼有愛", [u"謠", u"謗", u"誹", u"背後", u"山頭", u"私"]),
    (u"律不記官兵圍寺之事", u"父母夫主皆來將去", [u"兵", u"圍", u"軍", u"捉", u"閉", u"繫", u"王"]),
    (u"律中不記換算", u"若取五錢、若直五錢物應死", [u"換", u"算", u"直", u"價", u"估", u"錢"]),
]


def win_of(anchor):
    f, seg = slice_raw(anchor)
    if seg is None:
        return None, None, None, None
    txt = CORP[f]
    i = txt.find(re.sub(r"\s*", u"", seg))
    if i < 0:
        return f, None, None, None
    marks = [m.start() for m in SEG.finditer(txt)]
    left = max([m for m in marks if m < i], default=max(0, i - 1200))
    right = min([m for m in marks if m > i + len(seg)], default=len(txt))
    t2 = txt.find(TAIL, i + len(seg))
    if t2 >= 0 and t2 < right:
        right = t2 + len(TAIL)
    return f, txt[left:right], left, right


print(u"== 0 式宣稱之條界窗反查：%d 案 ==" % len(CASES))
for name, anchor, axes in CASES:
    print(u"\n── 【%s】錨『%s』" % (name, anchor))
    f, win, a, b = win_of(anchor)
    if win is None:
        print(u"   ⚠ 錨查無或定位失敗")
        continue
    print(u"   %s｜條界窗 L%d〜%d・%d 字" % (f, a, b, len(win)))
    print(u"   窗首：%s" % win[:70])
    print(u"   窗尾：%s" % win[-70:])
    for x in axes:
        idx = [m.start() for m in re.finditer(re.escape(x), win)]
        if not idx:
            print(u"     %-4s 0" % x)
            continue
        print(u"     %-4s %d 見" % (x, len(idx)))
        for j in idx[:4]:
            print(u"        …%s…" % win[max(0, j - 30):j + 36])