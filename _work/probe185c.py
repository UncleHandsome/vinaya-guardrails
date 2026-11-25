# -*- coding: utf-8 -*-
"""第 185 輪・探針丙（唯讀）：六枚文言律語形而全句查無者之深查。

依 182 之戒：「查無」不能列出已搜之形者其判無效——故本檔對每一候選：
  ① 印本書該行全文（判其是否自稱逐字，抑白話撮述）；
  ② 按標點切 fragment 逐枚回切（拼接引文之各段須各自有據）；
  ③ 以名・物・事三軸之關鍵詞廣搜（含單字），印語料上下文窗，由人讀其實文。
不逕判「查無即病」：先窮舉已搜之形。
用法：python -X utf8 _work/probe185c.py
"""
import io
import os
import re
import sys

_R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, _R)
sys.path.insert(1, os.path.join(_R, "_work"))
import hulan_path as HP
import _tk
from corpslice import FILES, slice_raw

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
T = io.open(HP.SRC, encoding="utf-8-sig").read().replace(u"\r\n", u"\n")
L = T.split(u"\n")

SPLIT = re.compile(u"[、，。！？；：…]+")


def ctx(needle, w=110, cap=3):
    """印語料中 needle 之上下文窗（原檔實形・含標點）。"""
    out = 0
    for f, txt, nrm, mp in FILES:
        i = nrm.find(_tk.norm(needle))
        while i >= 0 and out < cap:
            a = mp[i]
            b = mp[min(i + len(_tk.norm(needle)) - 1, len(mp) - 1)] + 1
            print(u"      [%s] …%s…" % (f, txt[max(0, a - w):min(len(txt), b + w)]))
            out += 1
            i = nrm.find(_tk.norm(needle), i + 1)
        if out >= cap:
            break
    if out == 0:
        print(u"      （全語料查無此形）")
    return out


CAND = [
    (3144, u"沙門！來為我說法！", [u"來為我說法", u"為我說法", u"沙門", u"說法"]),
    (3144, u"云何愚癡人，法是無上甘露，汝等云何以輕慢心，人坐己立、人在高座己在下座、為持杖持刀乘車者說法？",
     [u"無上甘露", u"甘露", u"輕慢心", u"人坐己立", u"高座", u"下座", u"持杖", u"持刀", u"乘車", u"云何愚癡人"]),
    (3171, u"此沙門釋子無有慚愧、受取無厭。……受食溢鉢，似如飢餓之人貪多。……如似猪狗、駱駝、驢牛、烏鳥食。",
     [u"受取無厭", u"受食溢鉢", u"飢餓之人", u"猪狗", u"豬狗", u"駱駝", u"驢牛", u"烏鳥食", u"無有慚愧"]),
    (3172, u"云何汝等大摶飯食、嚼飯作聲、溢鉢捐棄？",
     [u"大摶飯食", u"嚼飯作聲", u"溢鉢捐棄", u"捐棄", u"云何汝等"]),
    (3174, u"若鉢小、或還墮案上、或噎而索水、或有命難梵行難，作聲食不犯。",
     [u"鉢小", u"墮案上", u"案上", u"噎", u"索水", u"命難梵行難", u"梵行難", u"作聲食不犯", u"不犯"]),
    (3215, u"汝象力！無利不善得。汝得切問時，前後言語相違，在眾中故作妄語！",
     [u"象力", u"無利不善得", u"切問", u"前後言語相違", u"故作妄語", u"在眾中"]),
]

print(u"== 甲・六候選之本書原文（全文・不截）==")
for ln in sorted({c[0] for c in CAND}):
    print(u"\nL%d: %s" % (ln, L[ln - 1]))

print(u"\n== 乙・逐候選：fragment 回切 ＋ 三軸廣搜 ==")
for ln, s, keys in CAND:
    print(u"\n---- L%d 「%s」 ----" % (ln, s[:70]))
    f, seg = slice_raw(s)
    print(u"  全句：%s" % (u"✓ " + (f or u"") if seg else u"查無"))
    frs = [x for x in SPLIT.split(s) if len(x) >= 3]
    print(u"  fragment %d 枚：" % len(frs))
    for x in frs:
        ff, ss = slice_raw(x)
        print(u"    %-4s %-12s %s" % (u"✓" if ss else u"查無", ff or u"—", x[:56]))
    print(u"  三軸廣搜（%d 形）：" % len(keys))
    for k in keys:
        ff, ss = slice_raw(k)
        print(u"    ◆ %s：%s" % (k, u"見" if ss else u"查無"))
        if ss:
            ctx(k, 90, 2)

print(u"\n== 丙・語料中『嚼飯作聲』之開緣全段（供對讀）==")
ctx(u"嚼飯作聲", 260, 4)
print(u"\n== 丁・語料中『人坐己立』之呵責全段（供對讀）==")
ctx(u"人坐己立", 260, 4)
print(u"\n== 戊・語料中『象力』之呵責全段（供對讀）==")
ctx(u"象力", 240, 4)