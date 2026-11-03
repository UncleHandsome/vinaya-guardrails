# -*- coding: utf-8 -*-
"""155・丙刀：『卷三十一一見』改作『卷三十一有一見』——加一界標之字，使器能讀其卷數。

由：negchk 丁帳今以「卷X有一見」為錨，向 canonvol 反查該形之卷而對帳；
   「三十一一見」連寫，數詞之界不明（貪多則得「三十一一」），故正文須留界標。
   形制被器所讀，改器即須平書——此第 154 輪「簡寫即改碼」一課之反面應用。
用法：python -X utf8 _work/fix155c.py [--go]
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
import _simpdict as SD
try:
    import _simpmap as SM
except Exception:
    SM = None
MAP = dict(SD.MAP)
if SM is not None:
    MAP.update(SM.MAP)
CR = chr(13) + chr(10)

OLD = u"唯根有卷三十一一見"
NEW = u"唯根有卷三十一有一見"

GO = u"--go" in sys.argv[1:]
raw = io.open(HP.SRC, encoding="utf-8", newline=u"").read()
L = raw.split(CR)
idx = [i for i, l in enumerate(L) if OLD in l]
assert len(idx) == 1, u"書中錨非唯一：%s" % idx
L[idx[0]] = L[idx[0]].replace(OLD, NEW)
print(u"【一・書】L%d｜%s → %s" % (idx[0] + 1, OLD, NEW))

t = io.open(os.path.join(ROOT, u"_work", u"negchk.py"), encoding="utf-8").read()
print(u"【二・帳】negchk 丁帳｜新形 %d 處・舊形 %d 處（宜 1・0）" % (t.count(NEW), t.count(OLD)))
assert t.count(NEW) == 1 and t.count(OLD) == 0

out = CR.join(L)
assert out.count(chr(13)) == len(L) - 1 == out.count(chr(10)), u"CRLF 形制不合"
bad = [u"U+%04X %s" % (ord(c), c) for c in sorted({x for x in L[idx[0]] if x in MAP})]
print(u"【檢】病 %d 事｜%s" % (len(bad), u"・".join(bad) or u"無"))
assert not bad
if not GO:
    print(u"（乾跑・未寫檔）")
    sys.exit(0)
BK = HP.bakpath(u"r155c")
io.open(BK, "wb").write(raw.encode("utf-8"))
io.open(HP.SRC, "wb").write(out.encode("utf-8"))
assert io.open(HP.SRC, encoding="utf-8", newline=u"").read() == out
print(u"【入冊】備份 %s・%s 行・%d B・sha %s" % (
    os.path.basename(BK), len(L), len(out.encode("utf-8")),
    hashlib.sha256(out.encode("utf-8")).hexdigest()[:12]))
