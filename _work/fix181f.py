# -*- coding: utf-8 -*-
"""第 181 輪・修刀五：引號重疊十處（同 180 輪之病，再犯）。

病根：`qq()` 已輸出「**X**」，我在句中又包一層「…qq()…」，遂成「「**X**」」。
    本輪十處（頁44・58・58辨・142），punctchk 當場逮住。
治：全域替「「** → 「**、『**」」 → 『**」』式只傷重疊者；先試跑印數，逐處核後方寫。
    戒：`qq()` 之外不可再包「」——此式須立為鐵律，故本檔末自證「全書 0 見」。
"""
import os as _hp_os
import sys as _hp_sys

_ROOT = _hp_os.path.dirname(_hp_os.path.dirname(_hp_os.path.abspath(__file__)))
_hp_sys.path.insert(0, _ROOT)
_hp_sys.path.insert(1, _hp_os.path.join(_ROOT, "_work"))
import hulan_path as HP
import io
import os
import re
import sys
import hashlib

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
GO = u"--go" in sys.argv
NL = u"\r\n"
raw = io.open(HP.SRC, "rb").read()
txt = raw.decode("utf-8-sig")

n1, n2 = txt.count(u"「「"), txt.count(u"」」")
print(u"【重疊】「「 %d・」」 %d（宜俱 10，且俱為『「「**…）**」』之形）" % (n1, n2))
assert n1 == 10 and n2 == 10, u"重疊之數與預判不合——先查再改"
bad = len(re.findall(u"「「(?!\*\*)", txt)) + len(re.findall(u"(?<!\*\*)」」", txt))
print(u"【形制自證】非『「「**』・非『**」」』之重疊 %d（宜 0）" % bad)
assert bad == 0, u"有重疊不長這樣，不可全域替"

out = txt.replace(u"「「**", u"「**").replace(u"**」」", u"**」")
for i, s in enumerate(out.split(NL), 1):
    for m in re.finditer(u"「「|」」", s):
        print(u"  殘 L%d …%s…" % (i, s[max(0, m.start() - 26):m.end() + 26]))
assert u"「「" not in out and u"」」" not in out, u"仍有殘"
print(u"【自證】全書重引號 0 見")

L2 = out.split(NL)
assert out.count(u"\r") == len(L2) - 1 == out.count(u"\n"), u"CRLF 自證失敗"
body = out.encode("utf-8")
if raw.startswith(b"\xef\xbb\xbf"):
    body = b"\xef\xbb\xbf" + body
print(u"【書】%d 行｜%d B｜sha %s" % (len(L2), len(body), hashlib.sha256(body).hexdigest()[:12]))
if not GO:
    print(u"（試跑，未寫檔）")
    sys.exit(0)
bk = HP.bakpath(u"r181f")
io.open(bk, "wb").write(raw)
io.open(HP.SRC, "wb").write(body)
assert io.open(HP.SRC, "rb").read() == body, u"回讀不合"
print(u"已寫入；備檔 %s" % os.path.basename(bk))
