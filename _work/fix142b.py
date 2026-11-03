# -*- coding: utf-8 -*-
"""第 142 輪・刀外之刀：鏡像之專名歸窗（辰目逮『一切去』）＋附錄之筆落在產生器。

辰目之責：鏡像塊內之專名須與該段引文同窗。旧寫以「……」略去二、三上座，『一切去』只存於
     被略之片段，遂在可定位之引文窗內無據。今引全文（一名不略），四名俱落同段。
附錄之教：本冊附錄有產生器 `gen_appendix.py`→`appendix_jieben.md`→`append_appendix.py --refresh`，
     直改書中附錄即被 apxchk 之漂移檢紅（舊戒：筆須落在產生器）。故先還原書中直改，改 _TONG，再重算換版。
"""
import io
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "_work"))
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
import hulan_path as HP
import _tk
import wufen
import _simpmap as SM
import _simpdict as SD

MAP = dict(SD.MAP)
MAP.update(SM.MAP)
S5 = _tk.norm(wufen.flat())
S4 = _tk.norm(_tk.VINAYA)

NEWQ = u"第一上座名一切去百三十六臘第二上座名離婆多百二十臘第三上座名三浮陀第四上座名耶舍皆百一十臘合有七百阿羅漢不多不少是故名為七百集法"
print(u"語料自證｜五分律連寫：%s（%d 字）" % (u"是" if NEWQ in S5 else u"否", len(NEWQ)))
assert NEWQ in S5, u"停刀｜長引不實"

K2_OLD = (u"其結會則「第一上座名一切去……第四上座名耶舍，皆百一十臘，合有七百阿羅漢，不多不少，"
          u"是故名為七百集法」")
K2_NEW = (u"其結會歷數上座：「第一上座名一切去，百三十六臘；第二上座名離婆多，百二十臘；"
          u"第三上座名三浮陀；第四上座名耶舍，皆百一十臘，合有七百阿羅漢，不多不少，是故名為七百集法」")
K2_TAIL = (u"；本律於此會記問答之人，化地部則歷數上座之名。同一結集而名氏進退異形，誦者各傳其本")
K2_TAIL_NEW = (u"；本律於此會但記問答之人，化地部則歷數四位上座之名。同一結集而名氏進退異形，誦者各傳其本")
APX_OLD = (u"此三者律於尼犍度多但云如前、不逐條別宣（尼端自結之悔過法，律別宣者唯『乞酥』一類），誦本方列其號")
APX_BACK = u"此三者律於尼犍度但云如前、不逐條別宣，誦本方列其號"

GEN_OLD = (u"此三者律於尼犍度但云如前、不逐條別宣，誦本方列其號——本表不另立號，非刪削，乃此文無句可抄。")
GEN_NEW = (u"此三者律於尼犍度多但云如前、不逐條別宣（尼端自結之悔過法，律別宣者唯『乞酥』一類），誦本方列其號——"
           u"本表不另立號，非刪削，乃此文無句可抄。")

raw = io.open(HP.SRC, "rb").read()
txt = raw.decode("utf-8-sig").replace("\r\n", "\n")
gtxt = io.open(u"_work/gen_appendix.py", encoding="utf-8").read()
CUTS_B = [(u"K2・專名歸窗", K2_OLD, K2_NEW), (u"K2・歷數之稱", K2_TAIL, K2_TAIL_NEW),
          (u"K3・還原附錄直改", APX_OLD, APX_BACK)]
bad = []
for who, a, b in CUTS_B:
    print(u"%-18s｜書錨命中 %d｜段長 %d→%d" % (who, txt.count(a), len(a), len(b)))
    if txt.count(a) != 1:
        bad.append((who, txt.count(a)))
print(u"%-18s｜產生器錨命中 %d" % (u"K3・改筆於器", gtxt.count(GEN_OLD)))
if gtxt.count(GEN_OLD) != 1:
    bad.append((u"產生器", gtxt.count(GEN_OLD)))
NEWALL = u"".join(b for _w, _a, b in CUTS_B) + GEN_NEW
simp = sorted({c for c in NEWALL if c in MAP})
print(u"禁形｜U+30FB %d・簡形 %d 枚：%s" % (
    NEWALL.count(u"\u30fb"), len(simp), u"".join(simp) or u"無"))
if simp or NEWALL.count(u"\u30fb"):
    bad.append((u"字形", u"".join(simp)))
seg = next(s for s in txt.split("\n") if K2_OLD[:12] in s)
print(u"鏡像段長｜今 %d・改後 %d（上限 320）" % (len(seg), len(seg) - len(K2_OLD) + len(K2_NEW) - len(K2_TAIL) + len(K2_TAIL_NEW)))
if bad:
    print(u"校目｜病：%s，停刀" % bad)
    sys.exit(1)
print(u"校目｜俱中%s" % (u"（乾跑）" if u"--go" not in sys.argv else u""))
if u"--go" in sys.argv:
    t2 = txt
    for _w, a, b in CUTS_B:
        t2 = t2.replace(a, b, 1)
    out = t2.replace("\n", "\r\n").encode("utf-8")
    io.open(HP.bakpath(u"r142c"), "wb").write(raw)
    io.open(HP.SRC, "wb").write(out)
    assert io.open(HP.SRC, "rb").read() == out, u"復讀不合"
    g2 = gtxt.replace(GEN_OLD, GEN_NEW, 1)
    io.open(u"_work/gen_appendix.py", "w", encoding="utf-8", newline="\n").write(g2)
    assert GEN_NEW in io.open(u"_work/gen_appendix.py", encoding="utf-8").read()
    print(u"落刀｜書 %d→%d B・產生器已改筆" % (len(raw), len(out)))
