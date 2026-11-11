# -*- coding: utf-8 -*-
"""第 163 輪補刀：①二尺之偵測字串隨改名歸位（toccensus・claimchk 仍錨『十一線地圖』→StopIteration）
②導言漏改之『重排十一遍』（第十線已抽入附錄，實為十遍）——此為 claimchk 第四式之管轄，
   尺因錨失效而啞，故病與尺須同輪治。
用法：python -X utf8 _work/fix163b.py [--go]
"""
import os as _hp_os, sys as _hp_sys; _hp_sys.path.insert(0, _hp_os.path.dirname(_hp_os.path.dirname(_hp_os.path.abspath(__file__)))); import hulan_path as HP  # hulan-path
import io
import os
import sys
import hashlib

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = _hp_os.path.dirname(_hp_os.path.dirname(_hp_os.path.abspath(__file__)))
GO = u"--go" in sys.argv
NL = u"\r\n"
OLD = u"十一線地圖"
NEW = u"三層檢索模組"

# ── ① 二尺之錨與報語 ──────────────────────────────────────────
for fn, want in ((u"toccensus.py", 6), (u"claimchk.py", 1)):
    p = os.path.join(ROOT, u"_work", fn)
    s = io.open(p, encoding="utf-8").read()
    n = s.count(OLD)
    assert n == want, (fn, n, want)
    s2 = s.replace(OLD, NEW)
    assert OLD not in s2
    print(u"【尺】%s：%d 處『%s』→『%s』" % (fn, n, OLD, NEW))
    if GO:
        io.open(p, "w", encoding="utf-8", newline=u"").write(s2)

# ── ② 導言漏改之遍數 ──────────────────────────────────────────
raw = io.open(HP.SRC, "rb").read()
txt = raw.decode("utf-8-sig")
L = txt.split(NL)
A = u"重排十一遍"
B = u"重排十遍"
hit = [i for i, s in enumerate(L) if A in s]
assert len(hit) == 1, hit
i = hit[0]
print(u"【書】L%d 遍數：%s → %s" % (i + 1, A, B))
print(u"    原文：%s" % L[i][:120])
L[i] = L[i].replace(A, B)
assert sum(s.count(B) for s in L) == 1
out = NL.join(L)
assert out.count(u"\r") == len(L) - 1 == out.count(u"\n"), u"CRLF 自證失敗"
b = out.encode("utf-8")
if raw.startswith(b"\xef\xbb\xbf"):
    b = b"\xef\xbb\xbf" + b
print(u"    %d 行｜%d B｜sha %s" % (len(L), len(b), hashlib.sha256(b).hexdigest()[:12]))
if GO:
    bk = HP.bakpath(u"r163b")
    io.open(bk, "wb").write(raw)
    io.open(HP.SRC, "wb").write(b)
    back = io.open(HP.SRC, "rb").read()
    assert back == b, u"回讀不合"
    print(u"    已寫入；備檔 %s" % os.path.basename(bk))