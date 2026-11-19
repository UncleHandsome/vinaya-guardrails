# -*- coding: utf-8 -*-
"""第 184 輪·帳文修正（二事）：積輪之數與印面之實況。

病灶（本輪自犯，由 hlgrid 與產物 mtime／頁數之實測逮之）：
  ① 帳稱「積輪 5：181〜184 四輪之印面未出」——**假**。兩式實於 2026-11-17 20:53/20:55
     重建（各 257 頁），已含 183；今唯 184 一輪未出，故積輪 **1**。
     根因：我沿 183 帳文之「積輪 4」而遞加，未量產物之 mtime——**舊帳之數亦是宣稱，須重測**。
  ② 183 帳文之「印面停 253 頁・11-16 12:55/12:57」乃其當輪之實，後為 11-17 之重建所覆；
     今於 184 帳文明記此事，免後之讀者以兩帳相矛盾。
用法：python -X utf8 _work/hl184memfix.py [--go]
"""
import hashlib
import io
import os
import sys

MEM = r"C:\Users\lionc\.qoder\projects\C--Users-lionc-OneDrive-----------------\memory"
P = os.path.join(MEM, "project-hulan-book-cases.md")
_R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, _R)
sys.path.insert(1, os.path.join(_R, "_work"))
import hulan_path as HP

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
GO = u"--go" in sys.argv
NL = chr(13) + chr(10)

OLD1 = u"⑤ **積輪 5**：181〜184 四輪之印面未出，須令方建。"
NEW1 = (u"⑤ **積輪 1**：唯 184 一輪之印面未出，須令方建。兩式實況（本輪量得）：")
OLD2 = u"**待推**：十四筆（183 止之十二筆＋本輪之書・帳兩筆）。"
NEW2 = (u"**印面之實況**：`_print/佛陀的護欄_四分律戒律之行為心理學解析_影印版.pdf` **257 頁**"
        u"（2026-11-17 20:53）・`…_螢幕版.pdf` **257 頁**（20:55）——**該次重建已含 183**，"
        u"故 183 帳文之「積輪 4・印面停 253 頁・11-16 12:55/12:57」乃其當輪之實，**後為 11-17 之重建所覆**，"
        u"兩帳非矛盾，乃時點不同（帳內另有「第 183 輪補・印面重建」一節，明記『**積輪 4 → 0**』）。"
        u"精簡版／精簡螢幕版各 271 頁（10-26 09:21），不在該次重建之列。"
        u"`hlgrid` 今紅之由唯「陳印鑑：產 11-17 20:53／源 11-19 13:04」，即 184 之刀未出冊。" + NL
        + u"**待推**：十四筆（183 止之十二筆＋本輪之書・帳兩筆）。")

raw = io.open(P, "rb").read()
h0 = hashlib.sha256(raw).hexdigest()
t = raw.decode("utf-8")
print(u"原檔 %d B・sha %s" % (len(raw), h0[:12]))
for tag, a in ((u"OLD1", OLD1), (u"OLD2", OLD2)):
    n = t.count(a)
    print(u"%s 命中 %d（須 1）" % (tag, n))
    assert n == 1, tag
assert t.count(u"第 184 輪") == 1, u"184 之節須唯一"
# 管轄自印：「積輪 5」全檔 4 見，其三乃 63／145／155 之舊帳（各就地之實，不可動）。
# 故本刀之管轄唯 184 之節；全檔之計數只報不判（舊版以全檔 count==1 為閘，是為殭尺）。
MARK = u"## 第 184 輪"
TAIL = t[t.index(MARK):]
print(u"管轄：184 之節 %d 字｜全檔『積輪 5』%d 見（舊帳 %d 見不在管轄）"
      % (len(TAIL), t.count(u"積輪 5"), t.count(u"積輪 5") - TAIL.count(u"積輪 5")))
assert TAIL.count(u"積輪 5") == 1 and TAIL.count(OLD1) == 1

t2 = t.replace(OLD1, NEW1, 1).replace(OLD2, NEW2, 1)
TAIL2 = t2[t2.index(MARK):]
assert TAIL2.count(OLD1) == 0 and TAIL2.count(NEW1) == 1
assert t2.count(u"積輪 5") == t.count(u"積輪 5") - 1, u"舊帳之數不得動"
assert t2.count(u"第 184 輪") == 1
print(u"新檔 %d B（+%d）" % (len(t2.encode("utf-8")), len(t2.encode("utf-8")) - len(raw)))
for ln in t2.replace(chr(13), u"").split(chr(10)):
    if u"積輪 1" in ln or u"印面之實況" in ln:
        print(u"  " + ln[:150])

if not GO:
    print(u"\n[乾跑] 未寫檔。加 --go 落刀。")
    sys.exit(0)

bak = HP.bakpath(u"mem184", src=P)
io.open(bak, "wb").write(raw)
io.open(P, "wb").write(t2.encode("utf-8"))
rb = io.open(P, "rb").read()
assert rb == t2.encode("utf-8"), u"回讀不合"
print(u"\n落刀成｜備份 %s" % bak)
print(u"今 %d B・sha %s" % (len(rb), hashlib.sha256(rb).hexdigest()[:12]))