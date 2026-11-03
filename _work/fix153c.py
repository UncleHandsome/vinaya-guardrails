# -*- coding: utf-8 -*-
"""第 153 輪・刀三（fix153c）：出處之稱須與所座之篇合（尼犍度 → 尼端）。

量：本地檔以「揵度」表篇題。遇賊尼之制戒（「自今已去聽彼比丘尼即與出家受大戒」）在
    38-49 檔『比丘尼揵度』目下 1,527 字 ⇒ 書中四處「比丘尼犍度」之稱俱對（今字異形，凡例已約）。
    而悔過（提舍尼）・眾學・滅諍三篇之『但云如前、不逐條別宣』在 22-30 檔尼端戒文內
    （其篇末自記「下眾學戒與大僧戒無異，故不出耳」），不在犍度 ⇒ L6221 之「尼犍度」為錯位。
帳之動：negchk 丙帳之片段同須改（尺即紅『帳目陳舊』——此其職，非其病）。
用法：python -X utf8 _work/fix153c.py [--go]
"""
import io
import os
import re
import sys
import hashlib

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, u"_work"))
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
import hulan_path as HP
import _tk

BOOK_OLD, BOOK_NEW = u"此三者律於尼犍度多但云如前", u"此三者律於尼端之文多但云如前"
LED_OLD, LED_NEW = u"律於尼犍度多但云如前", u"律於尼端之文多但云如前"

GO = u"--go" in sys.argv[1:]
raw = io.open(HP.SRC, encoding="utf-8", newline=u"").read()
L = raw.split(chr(13) + chr(10))
idx = [i for i, l in enumerate(L) if BOOK_OLD in l]
print(u"【書】錨命中 %d：%s" % (len(idx), [i + 1 for i in idx]))
assert len(idx) == 1
L[idx[0]] = L[idx[0]].replace(BOOK_OLD, BOOK_NEW)
out = (chr(13) + chr(10)).join(L)
# 形制自證（本器之失即在此：曾把 out 拼成 CR + LF 串，行數不變而每行掉一個 CR）
assert out.count(chr(13)) == len(L) - 1 == out.count(chr(10)), u"CRLF 形制不合・勿寫檔"

p = os.path.join(ROOT, u"_work", u"negchk.py")
t = io.open(p, encoding="utf-8").read()
c, c2 = t.count(LED_OLD), t.count(LED_NEW)
print(u"【帳】片段：舊形 %d・新形 %d（新形 1 即已改過，可重入）" % (c, c2))
assert c + c2 == 1, u"帳上之形不確：%d/%d" % (c, c2)

_pos = L[idx[0]].find(BOOK_NEW)
print(u"【書・新句】…%s…" % L[idx[0]][max(0, _pos - 40):_pos + 120])
nn = len(_tk.norm(re.sub(r"\s*", u"", L[idx[0]])))
print(u"【段長】%d 字（閾 320）" % nn)
assert nn <= 320
if not GO:
    print(u"（乾跑・未寫檔）")
    sys.exit(0)
BK = HP.bakpath(u"r153c")
io.open(BK, "wb").write(raw.encode("utf-8"))
io.open(HP.SRC, "wb").write(out.encode("utf-8"))
t2 = t.replace(LED_OLD, LED_NEW)
io.open(p, "wb").write(t2.encode("utf-8"))
assert io.open(HP.SRC, encoding="utf-8", newline=u"").read() == out
print(u"【入冊】書 %s・%d B・sha %s｜帳 片段改 %d 處" % (
    len(L), len(out.encode("utf-8")), hashlib.sha256(out.encode("utf-8")).hexdigest()[:12],
    t2.count(LED_NEW)))
