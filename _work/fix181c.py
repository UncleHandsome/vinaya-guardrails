# -*- coding: utf-8 -*-
"""第 181 輪・修刀二：撤一句不可證之否定宣稱（negchk 自新文逮出）。

病：新文作「律記其自陳如此，未記其驚惶悲泣」——「驚惶」通部 0 見，然「悲泣」通部 7 見；
    宣稱的是**本段**之缺，而器（negchk）量的是**全庫**之缺：此句入帳即成假綠，不入帳即紅。
    判：否定宣稱之可證性取決於器之粒度——粒度不及處不立此宣稱（直刪），勿以案語鋪陳。
治：只留可證之語（所引讖摩答語由 corpslice 回切），並把斷語收在律之本制「不審諦」三字上。
"""
import os as _hp_os
import sys as _hp_sys

_ROOT = _hp_os.path.dirname(_hp_os.path.dirname(_hp_os.path.abspath(__file__)))
_hp_sys.path.insert(0, _ROOT)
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

OLD = (u"。律記其自陳如此，未記其驚惶悲泣；"
       u"而一句已散——**傳者自稱得於師，師之一字不可證**，清淨者遂須當眾自明。")
NEW = (u"。而一句已散——**傳者自稱得於師，師之一字不可證**，"
       u"清淨者遂須當眾自明。律所結之罪不在其言之真偽、不在其傳之廣狹，"
       u"只在「不審諦受語，便向人說」這一起手處：聽的那一刻不曾核，其後便都由不得你。")
n = txt.count(OLD)
print(u"【撤不可證之否定句】命中 %d" % n)
assert n == 1, n

for w in [u"未記", u"不記", u"律無", u"未見", u"皆無"]:
    assert w not in NEW, w
print(u"【自證】新句無全庫級之否定形（未記・不記・律無・未見・皆無 俱 0）")
Q(u"若比丘尼不審諦受語，便向人說，波逸提")
print(u"【法源】新句所引之戒文仍回切有據；段中讖摩答語亦在（fix181 已切）")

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
bk = HP.bakpath(u"r181c")
io.open(bk, "wb").write(raw)
io.open(HP.SRC, "wb").write(body)
assert io.open(HP.SRC, "rb").read() == body, u"回讀不合"
print(u"已寫入；備檔 %s" % os.path.basename(bk))
