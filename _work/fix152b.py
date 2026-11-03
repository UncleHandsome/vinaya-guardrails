# -*- coding: utf-8 -*-
"""第 152 輪・刀二（fix152b）：體例之稱須與量齊——目錄・節題・兩處遠指。

152 主刀正其敘述，本刀平其『稱』：
  L4531 節題以『十八條純宣文』概全，而今量定第27條有全段因緣（純宣文者十七條）；
  L4790・L5082 遠指『第十四章那十八條之連誦無說』同此；
  L351 目錄條目須隨身改之節題（此款項非 tocsync 之管轄：器只覆『案例N』與節題，
      toccensus 亦明記『H4 子項 64 根不作要求』——故此处須親改，非兩抄）。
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
import _simpdict as SD
try:
    import _simpmap as SM
except Exception:
    SM = None
MAP = dict(SD.MAP)
if SM is not None:
    MAP.update(SM.MAP)
CR = chr(13) + chr(10)

OPS = [
    (351, u"十八條只在戒本裡連誦一遍（第1、3、4、5、6、7、8、9、10、11條，第12、13、14、15、16、17、18、27條）",
     u"十七條在連誦之段，第二十七條別起（第1、3、4、5、6、7、8、9、10、11條，第12、13、14、15、16、17、18條）", 1),
    (4531, u"#### （二） 同制與不共：十八條純宣文條目與十二條特設深解條目之辨",
     u"#### （二） 同制與不共：十八條與大僧同制、十二條女眾特設", 1),
    (None, u"非如第十四章那十八條之連誦無說", u"非如第十四章那十七條之連誦無說", 2),
]

GO = u"--go" in sys.argv[1:]
raw = io.open(HP.SRC, encoding="utf-8", newline=u"").read()
L = raw.split(CR)
print(u"【起】%s 行・sha %s" % (len(L), hashlib.sha256(raw.encode("utf-8")).hexdigest()[:12]))
n = 0
for ln, old, new, want in OPS:
    if ln is None:
        idx = [i for i, l in enumerate(L) if old in l]
        assert len(idx) == want, u"見數不合：%d≠%d" % (len(idx), want)
        for i in idx:
            L[i] = L[i].replace(old, new)
            n += 1
        print(u"   遠指 %d 處俱改：%s" % (len(idx), idx))
        continue
    i = ln - 1
    assert old in L[i], u"錨不中 L%d" % ln
    assert L[i].count(old) == want, u"非唯一 L%d" % ln
    L[i] = L[i].replace(old, new)
    n += 1
print(u"【刀】%d 事" % n)
out = CR.join(L)
bad = []
for i, l in enumerate(L, 1):
    if i in (351, 4531) or u"十七條之連誦無說" in l:
        if l.count(u"**") % 2:
            bad.append(u"粗體奇數 L%d" % i)
        for ch in sorted(set(c for c in l if c in MAP)):
            bad.append(u"簡形 U+%04X %s L%d" % (ord(ch), ch, i))
        nn = len(_tk.norm(re.sub(r"\s*", u"", l)))
        if nn > 320:
            bad.append(u"段長 %d L%d" % (nn, i))
print(u"【檢】病 %d 事｜%s" % (len(bad), u"・".join(bad) or u"無"))
print(u"【殘】十八條只在戒本 %d・十八條純宣文 %d・那十八條之連誦 %d" % (
    out.count(u"十八條只在戒本"), out.count(u"十八條純宣文"), out.count(u"那十八條之連誦")))
assert not bad
if not GO:
    for i in (351, 4531):
        print(u"\n—— L%d ——\n%s" % (i, L[i - 1]))
    sys.exit(0)
BK = HP.bakpath(u"r152b")
io.open(BK, "wb").write(raw.encode("utf-8"))
io.open(HP.SRC, "wb").write(out.encode("utf-8"))
assert io.open(HP.SRC, encoding="utf-8", newline=u"").read() == out
print(u"【入冊】%s・%s 行・%d B・sha %s" % (os.path.basename(BK), len(L),
      len(out.encode("utf-8")), hashlib.sha256(out.encode("utf-8")).hexdigest()[:12]))
