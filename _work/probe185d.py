# -*- coding: utf-8 -*-
"""第 185 輪・探針丁（唯讀）：五候選之決定性語料窗——逐字引文之字序・歸屬・開緣落點。

探針丙已得三疑：
  ① L3171 書作「驢牛」，語料所見作「牛驢」；且其首段出『溢鉢受食』緣、末段出『嚼飯作聲』緣，
     疑跨緣拼接為一居士語。須印兩緣全文並找『猪狗』列表之首見緣。
  ② L3172 書以「云何汝等大摶飯食、嚼飯作聲、溢鉢捐棄？」為世尊呵責；
     語料之嫌責作「云何嚼飯作聲食？」而世尊但「如上訶責」。須印「云何汝等大摶飯食」之實窗。
  ③ L3174 書之開緣「若鉢小、或還墮案上、或噎而索水…」與語料嚼飯作聲戒之開緣
     （嚼乾餅及燋飯、諸果名）全異。須找「或還墮案上」實屬何戒。
另 L3144 之呵責（無上甘露・輕慢心）與 L3215 之象力羯磨語，各印其實窗。
用法：python -X utf8 _work/probe185d.py
"""
import io
import os
import sys

_R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, _R)
sys.path.insert(1, os.path.join(_R, "_work"))
import hulan_path as HP
import _tk
from corpslice import FILES

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
T = io.open(HP.SRC, encoding="utf-8-sig").read().replace(u"\r\n", u"\n")
L = T.split(u"\n")


def win(needle, before=200, after=420, cap=3):
    nq = _tk.norm(needle)
    out = 0
    for f, txt, nrm, mp in FILES:
        i = nrm.find(nq)
        while i >= 0 and out < cap:
            a, b = mp[i], mp[i + len(nq) - 1] + 1
            print(u"    [%s @%d] %s" % (f, a, txt[max(0, a - before):min(len(txt), b + after)]))
            out += 1
            i = nrm.find(nq, i + 1)
    if out == 0:
        print(u"    （全語料查無：%s）" % needle)
    print(u"    〔%s 共印 %d 窗〕" % (needle, out))
    return out


print(u"== 甲・『猪狗』列表之首見緣（cap 6・前窗 420）==")
win(u"如似猪狗", 420, 120, 6)

print(u"\n== 乙・溢鉢受食緣之全文（前窗 300・後窗 700）==")
win(u"溢鉢受食捐棄羹飯", 300, 700, 2)

print(u"\n== 丙・大摶飯食緣之全文 ==")
win(u"大摶飯", 380, 620, 3)

print(u"\n== 丁・『云何汝等大摶飯食』之實窗（判其為比丘嫌責抑佛呵責）==")
win(u"云何汝等大摶飯食", 420, 420, 3)

print(u"\n== 戊・『或還墮案上』實屬何戒（前窗 700・後窗 300）==")
win(u"或還墮案上", 700, 300, 3)

print(u"\n== 己・『鉢小』與『噎』之實窗 ==")
win(u"鉢小", 300, 300, 3)
win(u"噎", 260, 260, 3)

print(u"\n== 庚・嚼飯作聲戒之開緣（書 L3174 所對之戒）==")
win(u"不得嚼飯作聲食", 200, 700, 2)

print(u"\n== 辛・說法諸戒之因緣與呵責（人坐己立・人在高坐・騎乘）==")
win(u"人坐己立不得為說法", 620, 260, 2)
win(u"人在高坐己在下坐", 620, 260, 2)
win(u"不得為騎乘者說法", 620, 260, 2)

print(u"\n== 壬・『無上甘露』『輕慢心』『云何愚癡人』三形之全語料搜 ==")
for k in (u"無上甘露", u"輕慢心", u"云何愚癡人", u"愚癡人", u"甘露法", u"不恭敬者說法"):
    win(k, 130, 200, 2)

print(u"\n== 癸・象力案之羯磨語實窗 ==")
win(u"汝象力", 300, 520, 3)
win(u"無利不善得", 260, 300, 3)

print(u"\n== 子・本書五候選行全文（供對讀）==")
for ln in (3144, 3171, 3172, 3174, 3215):
    print(u"\nL%d: %s" % (ln, L[ln - 1]))