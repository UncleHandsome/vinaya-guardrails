# -*- coding: utf-8 -*-
"""157・乙刀：按語分段（hlannot 之紅：L1073 成 375 字，閾 320）。

治法依 148／151 之教：於**語意轉折處**分塊，不硬切、不削義。
  此按語本含四事：二不定・七滅諍・犍度（三者皆「同心圓外之法」）＋尼端名數之異。
  前三事同一義群，後一事別義，故於「又此五重之名…」前斷段，並冠以新按語之領句。
用法：python -X utf8 _work/fix157b.py [--go]
"""
import io
import os
import sys
import hashlib

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, u"_work"))
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
import hulan_path as HP  # noqa: E402
import _simpdict as SD  # noqa: E402
try:
    import _simpmap as SM
except Exception:
    SM = None
MAP = dict(SD.MAP)
if SM is not None:
    MAP.update(SM.MAP)
CR = chr(13) + chr(10)
GO = u"--go" in sys.argv[1:]

OLD = u"又此五重之名與條數皆從比丘戒本，比丘尼端"
NEW = (CR + CR + u"**按：此圖之名數專依比丘戒本。**" + u"比丘尼端")

raw = io.open(HP.SRC, encoding="utf-8", newline=u"").read()
L = raw.split(CR)
idx = [i for i, l in enumerate(L) if OLD in l]
assert len(idx) == 1, u"錨非唯一：%s" % idx
k = idx[0]
before = len(L[k])
L[k] = L[k].replace(OLD, NEW)
parts = L[k].split(CR + CR)
print(u"【一】L%d 斷為 %d 段｜原 %d 字" % (k + 1, len(parts), before))
for j, p in enumerate(parts):
    if p.strip():
        print(u"     段%d：%d 字｜%s" % (j + 1, len(p), p[:60]))
#  斷段後以 list 之元素計：本行今含 CR，故須展开回行列表
L = (CR.join(L)).split(CR)
out = CR.join(L)
assert out.count(chr(13)) == len(L) - 1 == out.count(chr(10)), u"CRLF 形制不合"
bad = [u"U+%04X %s" % (ord(c), c) for c in sorted({x for x in NEW if x in MAP})]
#  段長之閾屬 hlannot（其單位是印面字數，非 raw 字數）——此處不自造粗閾，寫後以真尺驗。
print(u"【檢】病 %d 事｜%s" % (len(bad), u"・".join(bad) or u"無"))
assert not bad, bad
if not GO:
    print(u"（乾跑・未寫檔）%d 行" % len(L))
    sys.exit(0)
BK = HP.bakpath(u"r157b")
io.open(BK, "wb").write(raw.encode("utf-8"))
io.open(HP.SRC, "wb").write(out.encode("utf-8"))
assert io.open(HP.SRC, encoding="utf-8", newline=u"").read() == out
print(u"【入冊】備份 %s・%d 行・%d B・sha %s" % (
    os.path.basename(BK), len(L), len(out.encode("utf-8")),
    hashlib.sha256(out.encode("utf-8")).hexdigest()[:12]))
