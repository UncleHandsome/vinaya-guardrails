# -*- coding: utf-8 -*-
"""155・乙刀：改正自犯之卷次（L5981 作『根有卷三十二』，canonvol 反查實在卷三十一）。

口徑：根有之卷題在正文之前（31-40 檔行首十題：卷三十一@0／卷三十二@9817，
     『遠離邪定』@9804 在卷三十二之題前，故屬卷三十一）。
連動：negchk 丁帳之片段同改（帳與書須同辭），且丁帳今起自證卷次——卷數取自身之句，不另打。
用法：python -X utf8 _work/fix155b.py [--go]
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
import canonvol  # noqa: E402
import _simpdict as SD
try:
    import _simpmap as SM
except Exception:
    SM = None
MAP = dict(SD.MAP)
if SM is not None:
    MAP.update(SM.MAP)
CR = chr(13) + chr(10)

OLD = u"『邪定』唯根有卷三十二一見"
NEW = u"『邪定』唯根有卷三十一一見"
FRAG_OLD = u"唯根有卷三十二一見"
FRAG_NEW = u"唯根有卷三十一一見"
VOLS = canonvol.vols(u"根有", u"遠離邪定")
print(u"【證】canonvol 反查『遠離邪定』→ 根有 %s" % (u"・".join(canonvol.label(u"根有", v) for v in VOLS) or u"無卷"))
assert VOLS == [31], u"卷次之反查不合：%s" % VOLS

GO = u"--go" in sys.argv[1:]
raw = io.open(HP.SRC, encoding="utf-8", newline=u"").read()
L = raw.split(CR)
idx = [i for i, l in enumerate(L) if OLD in l]
assert len(idx) == 1, u"錨非唯一：%s" % idx
L[idx[0]] = L[idx[0]].replace(OLD, NEW)
print(u"【一・書】L%d 改卷次（%d 字→%d 字）" % (idx[0] + 1, len(OLD), len(NEW)))

p = os.path.join(ROOT, u"_work", u"negchk.py")
t = io.open(p, encoding="utf-8").read()
c = t.count(FRAG_OLD) + t.count(FRAG_NEW)
assert c == 1, u"negchk：帳錨見 %d 處（應 1）" % c
if t.count(FRAG_OLD):
    io.open(p, "wb").write(t.replace(FRAG_OLD, FRAG_NEW).encode("utf-8"))
    print(u"【二・帳】_work/negchk.py｜丁帳片段已同改")
else:
    print(u"【二・帳】_work/negchk.py｜已是新形")

out = CR.join(L)
assert out.count(chr(13)) == len(L) - 1 == out.count(chr(10)), u"CRLF 形制不合"
bad = [u"U+%04X %s" % (ord(ch), ch) for ch in sorted({x for x in L[idx[0]] if x in MAP})]
bad += [] if L[idx[0]].count(u"**") % 2 == 0 else [u"粗體奇數"]
print(u"【檢】病 %d 事｜%s" % (len(bad), u"・".join(bad) or u"無"))
assert not bad
if not GO:
    print(u"（乾跑・未寫檔）")
    sys.exit(0)
BK = HP.bakpath(u"r155b")
io.open(BK, "wb").write(raw.encode("utf-8"))
io.open(HP.SRC, "wb").write(out.encode("utf-8"))
assert io.open(HP.SRC, encoding="utf-8", newline=u"").read() == out
print(u"【入冊】備份 %s・%s 行・%d B・sha %s" % (
    os.path.basename(BK), len(L), len(out.encode("utf-8")),
    hashlib.sha256(out.encode("utf-8")).hexdigest()[:12]))
