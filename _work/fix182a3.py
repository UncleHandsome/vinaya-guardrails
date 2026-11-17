# -*- coding: utf-8 -*-
"""第 182 輪・修刀甲三：『律但云』之式退場（negchk 丙軸管轄）。

negchk 逮我新文一句『律但云「不知者，無犯」』——『但云』乃缺文式之關鍵詞，其宣稱是
『律只說到這裡為止』，屬可證之缺，須入帳或不作此式。此處內容量本是正面的（重制加『知』字），
『但』字只是修辭，故不入帳而改其句式：以律之斷語正說，不說它『只說什麼』。
（教：凡以『但／唯／只』轉述律文，皆可能被讀作缺文宣稱；能正說者逕正說。）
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
WUFAN = Q(u"不知者無犯")
raw = io.open(HP.SRC, "rb").read()
txt = raw.decode("utf-8-sig")

CUTS = [(u"甲三・『律但云』改為律之斷語正說",
         u"——律但云「**" + WUFAN + u"**」，罪名全押在知情不查上。",
         u"；律於不知者之斷語作「**" + WUFAN + u"**」——罪名全押在知情不查上。")]

bad = 0
for tag, a, _b in CUTS:
    n = txt.count(a)
    if n != 1:
        bad += 1
    print(u"【%s】命中 %d" % (tag, n))
print(u"判｜刀 %d 事・不中 %d｜律句實形『%s』" % (len(CUTS), bad, WUFAN))
assert bad == 0, u"有刀不中，未寫檔"
if not GO:
    print(u"（試跑，未寫檔）")
    sys.exit(0)

bk = HP.bakpath(u"r182a3")
io.open(bk, "wb").write(raw)
for tag, a, b in CUTS:
    txt = txt.replace(a, b, 1)
L2 = txt.split(NL)
assert txt.count(u"\r") == len(L2) - 1 == txt.count(u"\n"), u"CRLF 自證失敗"
body = txt.encode("utf-8")
if raw.startswith(b"\xef\xbb\xbf"):
    body = b"\xef\xbb\xbf" + body
io.open(HP.SRC, "wb").write(body)
assert io.open(HP.SRC, "rb").read() == body, u"回讀不合"
print(u"【書】%d 行｜%d B｜sha %s｜備檔 %s" % (
    len(L2), len(body), hashlib.sha256(body).hexdigest()[:12], os.path.basename(bk)))
