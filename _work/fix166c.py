# -*- coding: utf-8 -*-
"""第 166 輪補二：二尺隨附錄新體例歸位。
apxchk：戒本數表補尼三篇・篇之有無與總數随之・新佔位形（律云與大僧戒無異）不算戒文。
negchk：兩帳之靶隨導言改寫而失（更新其形）；新撰之『律於尼端不出其文』入丙帳（語料實 0 見）。
用法：python -X utf8 _work/fix166c.py [--go]
"""
import io
import os
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GO = u"--go" in sys.argv

# ── apxchk ────────────────────────────────────────────────────────
P = os.path.join(ROOT, u"_work", u"apxchk.py")
s = io.open(P, encoding="utf-8").read()
CUTS = [
    (u"戒本數表補尼三篇",
     u'NIR = {u"波羅夷": 8, u"僧殘": 17, u"捨墮": 30, u"單提": 178, u"提舍尼": 8}',
     u'NIR = {u"波羅夷": 8, u"僧殘": 17, u"捨墮": 30, u"單提": 178, u"提舍尼": 8,\n'
     u'       u"學法": 100, u"滅諍": 7}   # 第 166 輪：尼三篇補入附錄，體例與甲部齊'),
    (u"新佔位形不算戒文",
     u'                if u"（律文合見前條" not in line and u"（與前部共戒" not in line:',
     u'                if not any(k in line for k in (u"（律文合見前條", u"（與前部共戒",\n'
     u'                                               u"（律云與大僧戒無異")):'),
    (u"篇之有無：尼部今七篇",
     u'    exp_p = {(u"比", k) for k in BHR} | {(u"尼", k) for k in (u"波羅夷", u"僧殘", u"捨墮", u"單提")}',
     u'    exp_p = {(u"比", k) for k in BHR} | {(u"尼", k) for k in NIR}'),
    (u"歷號總數",
     u'    want_tot = sum(BHR.values()) + sum(NIR[k] for k in (u"波羅夷", u"僧殘", u"捨墮", u"單提"))',
     u'    want_tot = sum(BHR.values()) + sum(NIR.values())'),
    (u"頭注之數",
     u"   一、篇之有無與歷號：兩部戒本之十二篇俱在，篇下歷號 1..N 不缺不重\n"
     u"      （N 以此尺自持之戒本數為準——比 4·13·2·30·90·4·100·7＝250，尼 8·17·30·178＝233）；",
     u"   一、篇之有無與歷號：兩部戒本之十五篇俱在，篇下歷號 1..N 不缺不重\n"
     u"      （N 以此尺自持之戒本數為準——比 4·13·2·30·90·4·100·7＝250，\n"
     u"        尼 8·17·30·178·8·100·7＝348；第 166 輪補尼三篇，兩部合 598）；"),
]
for tag, a, b in CUTS:
    assert s.count(a) == 1, (tag, s.count(a))
    s = s.replace(a, b)
    print(u"【apxchk】%s" % tag)
if GO:
    io.open(P, "w", encoding="utf-8", newline=u"").write(s)

# ── negchk ────────────────────────────────────────────────────────
Q = os.path.join(ROOT, u"_work", u"negchk.py")
t = io.open(Q, encoding="utf-8").read()
A = u'''    (u"律於尼端之文多但云如前", u"有", [u"如乞酥無異"], u"尼悔過法別宣者唯乞酥一類（22-30 檔）"),
    (u"律文但云「義如上」而不別宣", u"有", [u"義如上"], u"附錄之自限句"),'''
B = u'''    (u"餘七條合宣云", u"有", [u"如乞酥無異"],
     u"166 改：尼八提舍尼今入表，律唯別宣乞酥一條，餘七合宣『如乞酥無異』（22-30 檔實見）"),
    (u"律但云「義如上」而不別宣", u"有", [u"義如上"], u"附錄之自限句（166 導言改寫，其形隨之）"),
    (u"律於尼端不出其文", u"0", [u"式叉迦羅尼", u"七滅諍"],
     u"166 量：22-30 檔（尼犍度）『式叉迦羅尼』『七滅諍』俱 0 見，律自云『下眾學戒與大僧戒無異，"
     u"故不出耳』——本表仍列其號而不出文，非刪削"),'''
assert t.count(A) == 1, t.count(A)
t2 = t.replace(A, B)
print(u"【negchk】丙帳：二條更新其形（靶隨導言改寫）＋新撰『律於尼端不出其文』入帳（0 見二形）")
if GO:
    io.open(Q, "w", encoding="utf-8", newline=u"").write(t2)
    print(u"已寫入")