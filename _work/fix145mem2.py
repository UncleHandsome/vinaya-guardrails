# -*- coding: utf-8 -*-
"""補記（第 145 輪）：清形之掃須分供狀——本輪自犯一枚，已復原，記入長帳。"""
import io
import os
import sys

sys.path.insert(0, u"_work")
sys.path.insert(0, u".")
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
import _simpmap as SM
import _simpdict as SD

M = dict(SD.MAP)
M.update(SM.MAP)
D = os.path.expanduser(u"~/.qoder/projects/C--Users-lionc-OneDrive-----------------/memory")
F = os.path.join(D, u"project-hulan-book-cases.md")
t = io.open(F, encoding="utf-8").read()
KEY = u"八敬法單章（結構區，須明令）"
i = t.find(KEY)
assert i > 0, u"未尋得 145 節之債行"
end = t.find(u"\n", i)
add = (u"- **清形之掃須分供狀（本輪自犯）**：以碼位換簡形時，把舊帳中『簡形供狀清單』內之字也歸了正"
       u"（U+8D5E 一枚）——該清單以錯字為供狀，與引號內同屬豁免，須先排除再換形。已復原。")
add = u"".join(M[c] if c in M else c for c in add)
if u"清形之掃須分供狀" in t:
    print(u"已記過，略")
    sys.exit(0)
t2 = t[:end] + u"\n\n" + add + t[end:]
io.open(F, "w", encoding="utf-8", newline="\n").write(t2)
r = io.open(F, encoding="utf-8").read()
j = r.find(u"清形之掃須分供狀")
print(u"補記｜%s" % r[j:j + 40].replace("\n", u"/"))
print(u"簡形殘｜%s" % ([c for c in add if c in M] or u"無"))
