# -*- coding: utf-8 -*-
"""第 153 輪・散文缺文宣稱之重量與一刀（如草覆地『不記其辭』之說不實）。

量（`_work/_r153_a.py`・`_r153_b.py`・只讀）：全書散文（鏡像・多棱塊外）帶『律域×成套否定語』之句凡 24，
逐句向《四分律》語料重量——23 句如實，唯 L3163 稱「律中但立『如草覆地』之名而不記其辭」為假：
律於此法記其白（「僧今此諍事作草覆地懺悔」）、記其辭，並定義其義（「云何草覆地？不稱說罪名、
罪種懺悔者是。」），唯未出『糞穢』之喻（「應滅此諍猶如草覆」而止）。
本刀改其述，並把此句之『糞上覆草』明标為本書設喻（原本已是設喻，錯在緣由）。
用法：python -X utf8 _work/fix153.py [--go]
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
import corpslice as CS
import _simpdict as SD
try:
    import _simpmap as SM
except Exception:
    SM = None
MAP = dict(SD.MAP)
if SM is not None:
    MAP.update(SM.MAP)
CR = chr(13) + chr(10)
V = CS.V

OLD = (u"此時，佛陀啟動「如草覆地」：雙方各自推舉一位德高望重的長老代表，全體僧眾排班肅立。"
       u"長老向全體大眾宣讀和解宣言。律中但立「如草覆地」之名而不記其辭，此下乃本書設喻以明其效："
       u"「猶如在惡臭的糞穢之上，覆蓋上一層厚厚碧綠的青草」——所有人對於爭端期間的言語過失，"
       u"全體互不追究、全體一筆勾銷。大眾當場擁抱合掌，重新如水乳般和合。")
NEW = (u"此時，僧眾依佛所制之「如草覆地」滅諍法而行：雙方各推一位有智慧、堪能之長老為代表，"
       u"偏露右肩、右膝著地，合掌陳辭，得眾忍可，即彼此代為懺悔。律於此法記其白、記其辭，並定義其義：%s"
       u"謂不各別稱說罪名、罪種而懺，即是全體互不追究、一筆勾銷。"
       u"律又作%s，至若「猶如在惡臭的糞穢之上，覆蓋上一層厚厚碧綠的青草」之像，乃本書設喻以明其效"
       u"（律未及糞穢之文）。大眾當場合掌擁抱，重新如水乳般和合。"
       % (V(u"云何草覆地？不稱說罪名、罪種懺悔者是", True), V(u"應滅此諍猶如草覆", True)))

GO = u"--go" in sys.argv[1:]
raw = io.open(HP.SRC, encoding="utf-8", newline=u"").read()
L = raw.split(CR)
print(u"【起】%s 行・%d B・sha %s" % (len(L), len(raw.encode("utf-8")),
                                     hashlib.sha256(raw.encode("utf-8")).hexdigest()[:12]))
idx = [i for i, l in enumerate(L) if OLD in l]
assert len(idx) == 1, u"錨非唯一：%s" % idx
i = idx[0]
b0 = L[i].count(u"「") - L[i].count(u"」")
L[i] = L[i].replace(OLD, NEW)
b1 = L[i].count(u"「") - L[i].count(u"」")
assert b0 == b1, u"引號 balance 變 %d→%d" % (b0, b1)
out = CR.join(L)
l = L[i]
n = len(_tk.norm(re.sub(r"\s*", u"", l)))
bad = []
if l.count(u"**") % 2:
    bad.append(u"粗體奇數")
if u"\u30fb" in l:
    bad.append(u"U+30FB")
for ch in sorted(set(c for c in l if c in MAP)):
    bad.append(u"簡形 U+%04X %s" % (ord(ch), ch))
if n > 320:
    bad.append(u"段長 %d 字・逾 320" % n)
print(u"【L%d】%d 字・病 %d 事｜%s" % (i + 1, n, len(bad), u"・".join(bad) or u"無"))
print(u"【殘】不記其辭 %d" % out.count(u"不記其辭"))
print(u"【新文】\n%s" % L[i])
assert not bad
if not GO:
    print(u"（乾跑・未寫檔）")
    sys.exit(0)
BK = HP.bakpath(u"r153")
io.open(BK, "wb").write(raw.encode("utf-8"))
io.open(HP.SRC, "wb").write(out.encode("utf-8"))
assert io.open(HP.SRC, encoding="utf-8", newline=u"").read() == out
print(u"【入冊】%s・%s 行・%d B・sha %s" % (os.path.basename(BK), len(L), len(out.encode("utf-8")),
      hashlib.sha256(out.encode("utf-8")).hexdigest()[:12]))
