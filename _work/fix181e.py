# -*- coding: utf-8 -*-
"""第 181 輪・修刀四：自文一處過頭之斷語歸正（校自文時回查語料而得，非外路所指）。

病：fix181 新文作「律所結之罪不在其言之真偽、不在其傳之廣狹」——
    而尼87 之不犯者明列「其事實爾，語言：汝往偷取衣鉢、尼師檀、針筒來」：**真偽正是開緣**。
    同一句式在尼133 之不犯者亦作「其事實爾，有愛、有恚、有怖、有癡」。
    是故本條之判有兩層：心（審不審）與實（合不合），不得以一层蓋掉另一层。
"""
import os as _hp_os
import sys as _hp_sys

_ROOT = _hp_os.path.dirname(_hp_os.path.dirname(_hp_os.path.abspath(__file__)))
_hp_sys.path.insert(0, _ROOT)
_hp_sys.path.insert(1, _hp_os.path.join(_ROOT, "_work"))
import hulan_path as HP
import io
import os
import sys
import hashlib
from corpslice import Q

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
GO = u"--go" in sys.argv
NL = u"\r\n"
raw = io.open(HP.SRC, "rb").read()
txt = raw.decode("utf-8-sig")

for k in [u"其事實爾，語言", u"汝往偷取衣鉢、尼師檀、針筒來", u"其事實爾，有愛、有恚、有怖、有癡"]:
    Q(k)
print(u"【法源】開緣兩形俱回切有據")

OLD = (u"律所結之罪不在其言之真偽、不在其傳之廣狹，"
       u"只在「不審諦受語，便向人說」這一起手處：聽的那一刻不曾核，其後便都由不得你。")
NEW = (u"律所結之罪在「不審諦受語，便向人說」這一起手處：聽的那一刻不曾細核，"
       u"出口便已由不得你。而本條另有一層開緣，正在事實——律於不犯者中明列「" + Q(u"其事實爾，語言") +
       u"：汝往偷取衣鉢、尼師檀、針筒來」：師父果真命偷，傳者無犯。"
       u"故此條之判有兩層，缺一不得其全：**心上的「審不審」定其罪，事實上的「合不合」定其赦**。"
       u"同一開緣之式別見第133條（不犯者作「其事實爾，有愛、有恚、有怖、有癡」）——"
       u"凡以言語責人者，律皆先問一句：你說的是不是實話。")
n = txt.count(OLD)
print(u"【過頭斷語歸正】命中 %d" % n)
assert n == 1, n
assert u"不在其言之真偽" not in txt.replace(OLD, NEW), u"舊說仍在"

out = txt.replace(OLD, NEW)
L2 = out.split(NL)
assert out.count(u"\r") == len(L2) - 1 == out.count(u"\n"), u"CRLF 自證失敗"
body = out.encode("utf-8")
if raw.startswith(b"\xef\xbb\xbf"):
    body = b"\xef\xbb\xbf" + body
print(u"【書】%d 行｜%d B｜sha %s" % (len(L2), len(body), hashlib.sha256(body).hexdigest()[:12]))
if not GO:
    print(u"（試跑，未寫檔）")
    sys.exit(0)
bk = HP.bakpath(u"r181e")
io.open(bk, "wb").write(raw)
io.open(HP.SRC, "wb").write(body)
assert io.open(HP.SRC, "rb").read() == body, u"回讀不合"
print(u"已寫入；備檔 %s" % os.path.basename(bk))
