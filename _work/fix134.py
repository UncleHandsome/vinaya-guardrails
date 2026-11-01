# -*- coding: utf-8 -*-
"""第 134 輪・喻體歸屬五刀（K1–K5）。

落刀前自校四目（第 133 輪之教）：①新增之「」逐字段須在四分語料連寫可見；②U+30FB 須 0；
③簡形（兩張字典合一）須 0；④新增指針（『第九章案例五』）須書中實存。
用法：python -X utf8 _work/fix134.py         # 乾跑（只印校目與錨命中數）
      python -X utf8 _work/fix134.py --go    # 落刀（備份入 _archive/備份/護欄/）
"""
import io
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
import hulan_path as HP
import _tk
import _simpmap as SM
import _simpdict as SD
MAP = dict(SD.MAP)
MAP.update(SM.MAP)

SRC = HP.SRC
raw = io.open(SRC, "rb").read()
txt = raw.decode("utf-8-sig").replace("\r\n", "\n")
L = txt.split("\n")

CUTS = [
    (u"K1・酒誡標今譯",
     u"嚴厲教誡：「酒能亂性，能生無量過患，破壞一切善法。自今已後，若言是我弟子者，乃至以草頭點酒入口，皆犯波逸提！」",
     u"嚴厲教誡（此段乃本書今譯其意，逐字之文見第九章案例五）：「酒能亂性，能生無量過患，破壞一切善法。"
     u"從今而後，凡以我為師者——哪怕用草莖蘸一滴酒送進口中，也不允許！」"),
    (u"K2・零容忍改逐字",
     u"**「草木頭點酒入口」的零容忍：**",
     u"**「以草木頭內著酒中而入口」的零容忍：**"),
    (u"K3・覆糞之喻標書設",
     u"長老向全體大眾宣讀和解宣言，「如同在惡臭的糞穢之上，覆蓋上一層厚厚碧綠的青草」——所有人對於爭端期間的言語過失，",
     u"長老向全體大眾宣讀和解宣言。律中但立「如草覆地」之名而不記其辭，此下乃本書設喻以明其效：「猶如在惡臭的糞穢之上，"
     u"覆蓋上一層厚厚碧綠的青草」——所有人對於爭端期間的言語過失，"),
    (u"K4・內戰段同標",
     u"隨後宣告：如同在惡臭骯髒的排泄物之上，覆蓋上一層厚厚碧綠的青草，所有人對於這場內戰期間相互犯下的所有言語口過、微細枝節罪名，",
     u"隨後高聲宣告。本書設一喻以明其效：「猶如在惡臭骯髒的排泄物之上，覆蓋上一層厚厚碧綠的青草」——"
     u"所有人對於這場內戰期間相互犯下的所有言語口過、微細枝節罪名，"),
    (u"K5・譏嫌附律文",
     u"居士又譏嫌其「華麗純淨，宛如國王與大臣」。",
     u"居士又譏嫌其「華麗純淨，宛如國王與大臣」（律文作**「似王若王大臣」**六字）。"),
]

VERBATIM = [u"以草木頭內著酒中而入口", u"似王若王大臣"]     # 新增之自稱逐字段
POINTERS = [u"第九章案例五"]                                # 新增之書中指針

bad = []
for who, a, b in CUTS:
    n = txt.count(a)
    print(u"%-14s｜錨命中 %d" % (who, n))
    if n != 1:
        bad.append((who, u"錨不唯一"))
for q in VERBATIM:
    ok = _tk.norm(q) in _tk.VINAYA
    print(u"逐字｜%s｜norm 連寫見於四分：%s" % (q, u"是" if ok else "否"))
    if not ok:
        bad.append((q, u"語料無據"))
NEWALL = u"".join(b for _a, _x, b in CUTS)
dots = NEWALL.count(u"\u30fb")
simp = sorted({c for c in NEWALL if c in MAP})
print(u"禁形｜U+30FB %d 枚" % dots)
print(u"簡形｜%d 枚：%s" % (len(simp), u"".join(simp) or u"無"))
if dots:
    bad.append((u"U+30FB", u"%d 枚" % dots))
if simp:
    bad.append((u"簡形", u"".join(simp)))
def pointer_ok(p):
    m = re.match(u"第([一二三四五六七八九十]+)章案例([一二三四五六七八九十]+)$", p)
    ch, cs = m.group(1), m.group(2)
    i0 = next((i for i, s in enumerate(L) if s.startswith(u"# 第%s章" % ch)), None)
    if i0 is None:
        return False
    i1 = next((i for i in range(i0 + 1, len(L)) if s_stop(L[i])), len(L))
    return any(L[i].startswith(u"#### 案例%s" % cs) for i in range(i0, i1))


def s_stop(s):
    return s.startswith(u"# 第") or s.startswith(u"# 附錄")


for p in POINTERS:
    hit = pointer_ok(p)
    print(u"指針｜%s｜書中實存：%s" % (p, u"是" if hit else "否"))
    if not hit:
        bad.append((p, u"查無"))
for who, a, b in CUTS:
    print(u"段長｜%-14s｜舊 %d → 新 %d" % (who, len(a), len(b)))
if bad:
    print(u"校目｜病 %d 事，停刀" % len(bad))
    for x in bad:
        print(u"   %s｜%s" % x)
    sys.exit(1)
print(u"校目｜四目俱中（逐字・禁形・簡形・指針）%s" % (u"｜未落刀（乾跑）" if u"--go" not in sys.argv else u""))

if u"--go" in sys.argv:
    t2 = txt
    for _w, a, b in CUTS:
        t2 = t2.replace(a, b, 1)
    for _w, a, b in CUTS:
        assert a not in t2, u"舊文未淨：%s" % a
        assert t2.count(b) == 1, u"新文不唯一：%s" % a[:14]
    out = t2.replace("\n", "\r\n").encode("utf-8")
    bak = HP.bakpath(u"r134")
    with io.open(bak, "wb") as f:
        f.write(raw)
    with io.open(SRC, "wb") as f:
        f.write(out)
    r = io.open(SRC, "rb").read()
    assert r == out, u"復讀不合"
    assert r.count(b"\r\n") == raw.count(b"\r\n"), u"行數漂"
    print(u"落刀｜備份 %s" % os.path.basename(bak))
    print(u"      行 %d→%d｜位元組 %d→%d" % (raw.count(b"\r\n"), r.count(b"\r\n"), len(raw), len(r)))
    for _w, _a, b in CUTS:
        i = r.decode("utf-8-sig").replace("\r\n", "\n").split("\n")
        ln = next(k + 1 for k, s in enumerate(i) if b[:24] in s)
        print(u"      L%-5d %s" % (ln, i[ln - 1].strip()[:100]))
