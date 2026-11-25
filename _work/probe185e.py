# -*- coding: utf-8 -*-
"""第 185 輪·探針戊：定刀口前之三事。

甲・印本書 L3120〜3180 與 L3205〜3220 之全文（案之骨架與上下文，判拼接是否為案之自制）。
乙・L3144 場景之三軸廣搜（名／物／事），凡「查無」須列出已搜之形：
    名：來為我說法・為我說法・沙門來・呼喚
    物：高床・泥地・持刀・刀・乘車・騎乘・執杖・持杖・杖
    事：不恭敬・輕慢・傲慢・為說法
丙・五候選行所屬段落之漢字數（hlpara.census 之口徑），以判增字後是否逾 320。
丁・擬用之語料引文逐枚試命中（corpslice.Q），凡不中者不得入刀。
用法：python -X utf8 _work/probe185e.py
"""
import io
import os
import sys

_R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, _R)
sys.path.insert(1, os.path.join(_R, "_work"))
import hulan_path as HP
import hlpara
import corpslice as CS
import _tk

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
NL = chr(10)
lines = HP.text().replace(chr(13), u"").split(NL)


def show(a, b, tag):
    print(u"== %s ==" % tag)
    for i in range(a, b + 1):
        print(u"L%d: %s" % (i, lines[i - 1]))
    print(u"")


show(3120, 3180, u"甲一・餐桌案之上下文")
show(3205, 3218, u"甲二・象力案之上下文")

print(u"== 乙・L3144 場景三軸廣搜（全語料・計數＋首窗）==")
AX = [
    (u"名", [u"來為我說法", u"為我說法", u"沙門來", u"呼喚", u"招手"]),
    (u"物", [u"高床", u"泥地", u"持刀", u"刀", u"乘車", u"騎乘", u"執杖", u"持杖", u"杖"]),
    (u"事", [u"不恭敬", u"輕慢", u"傲慢", u"為說法", u"甘露"]),
]
for ax, keys in AX:
    print(u"  [%s軸]" % ax)
    for k in keys:
        nq = _tk.norm(k)
        tot = 0
        per = []
        first = None
        for f, txt, nrm, mp in CS.FILES:
            c = nrm.count(nq)
            if c:
                per.append(u"%s:%d" % (f.replace(u" 原文.txt", u"").replace(u"原文.txt", u""), c))
                tot += c
                if first is None:
                    i = nrm.find(nq)
                    a, b = mp[i], mp[i + len(nq) - 1] + 1
                    first = (f, txt[max(0, a - 90):min(len(txt), b + 130)])
        print(u"    %-8s 共 %4d  [%s]" % (k, tot, u" ".join(per)))
        if first and tot <= 60:
            print(u"        首窗[%s] %s" % (first[0], first[1]))
print(u"")

print(u"== 丙・五候選行所屬段落之漢字數 ==")
apx = hlpara.apx_of(lines) or len(lines)
blocks = hlpara.blocks(lines, apx)
cen = dict((b, n) for n, b in hlpara.census(lines, apx))
print(u"  管轄：附錄起 L%d（0 起 %d）｜印面段落 %d" % (apx + 1, apx, len(blocks)))
for target in (3144, 3171, 3172, 3174, 3215):
    t0 = target - 1
    hit = [(a, b) for a, b in blocks if a <= t0 < b]
    if not hit:
        print(u"  L%d 不在任何印面段落（引言／圍欄／表格）｜本行漢字 %d"
              % (target, hlpara.cn(lines[t0])))
        continue
    a, b = hit[0]
    body = u"".join(x.strip() for x in lines[a:b])
    print(u"  L%d ∈ 段 L%d〜L%d（%d 行）｜census %s｜實算漢字 %d"
          % (target, a + 1, b, b - a, cen.get(a + 1), hlpara.cn(body)))
print(u"")

print(u"== 丁・擬用引文之命中試（corpslice.Q）==")
CAND = [
    u"汝所為非，非威儀、非沙門法、非淨行、非隨順行，所不應為",
    u"云何汝等大摶飯食？",
    u"大摶飯者，口不容受",
    u"飯在口中語不可了令人不解",
    u"不犯者，或時有如是病，嚼乾餅及燋飯",
    u"此沙門釋子無有慚愧、受取無厭。外自稱言：『我知正法。』如是何有正法？受食溢鉢，似如飢餓之人貪多。",
    u"沙門釋子不知慚愧、受取無厭，如似猪狗、駱駝、驢牛、烏鳥食。",
    u"汝象力！無利不善得。汝得切問時，前後言語相違；設眾僧中問時亦復如是，在眾中故作妄語。",
    u"時有六群比丘為執杖不恭敬者說法",
    u"人坐己立不得為說法，除病",
    u"人在高坐、己在下坐",
    u"不得為騎乘者說法，除病",
]
for k in CAND:
    try:
        f, raw = CS.slice_raw(k)
        print(u"  ✓ [%s] %s" % (f, raw if raw else k))
    except Exception as e:
        print(u"  ✗ %s ｜ %s" % (k, e))