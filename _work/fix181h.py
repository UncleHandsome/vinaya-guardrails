# -*- coding: utf-8 -*-
"""第 181 輪・修刀七：除兩处「論戰痕跡」之鋪陳（173 輪之例，179 輪我自破之）。

一・L5070（尼135）「（本書舊稿所敷演的私奔幽會諸事，律文全無，今削。）」
    ——本句已在 172 號驗收單的黑名单裡，歷 179・180 兩輪未回跑舊單，故紅了兩輪而我未見。
    上一句「案發現場別無另外的故事情節——律只記了這四層因果」已把話說盡，此括號是重複之鋪陳。
二・L3830（石蜜）「把糖水說成『會發酵污染環境』……抹掉了」
    ——同病：拿掉 artifact 之後不必再敘 artifact 曾存在。前句「都不是近人之環保」已足。

程序之教（入帳）：驗收單是累積的，每輪須全跑舊單，不可只跑本輪新單。
"""
import os as _hp_os
import sys as _hp_sys

_ROOT = _hp_os.path.dirname(_hp_os.path.dirname(_hp_os.path.abspath(__file__)))
_hp_sys.path.insert(0, _ROOT)
_hp_sys.path.insert(1, _hp_os.path.join(_ROOT, "_work"))
import hulan_path as HP
import io
import os
import sys
import hashlib

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
GO = u"--go" in sys.argv
NL = u"\r\n"
raw = io.open(HP.SRC, "rb").read()
txt = raw.decode("utf-8-sig")

CUTS = [
    (u"尼135 之痕跡鋪陳",
     u"（本書舊稿所敷演的私奔幽會諸事，律文全無，今削。）", u""),
    (u"石蜜之痕跡鋪陳",
     u"把糖水說成「會發酵污染環境」，是把聖跡改寫成處置規範，"
     u"也正好把律自己給的那句「何以故」抹掉了。", u""),
    (u"甲二・自辨句中勿引本書舊文",
     u"既勿以之改判罪級，亦勿如本書舊文之把對象輕改為「同修」。",
     u"既勿以之改判罪級，亦勿把本條之對象輕改作「同修」——對象一換，因緣與罪名兩俱不順。"),
]
for tag, a, b in CUTS:
    n = txt.count(a)
    print(u"【%s】命中 %d" % (tag, n))
    assert n == 1, (tag, n)
out = txt
for tag, a, b in CUTS:
    out = out.replace(a, b)

for w in [u"舊稿", u"今削", u"已削", u"削去", u"曾誤", u"舊說", u"舊文", u"发酵污染"]:
    n = out.count(w)
    print(u"  痕跡形『%s』%d 見%s" % (w, n, u"　←宜 0" if w in (u"舊稿", u"今削", u"削去", u"曾誤") else u""))
assert out.count(u"舊稿") == 0, u"舊稿仍有見"
assert out.count(u"今削") == 0, u"今削仍有見"
assert u"发酵污染" not in out and u"發酵污染環境" not in out, u"舊說之語仍在印面"

L2 = out.split(NL)
assert out.count(u"\r") == len(L2) - 1 == out.count(u"\n"), u"CRLF 自證失敗"
body = out.encode("utf-8")
if raw.startswith(b"\xef\xbb\xbf"):
    body = b"\xef\xbb\xbf" + body
print(u"【書】%d 行｜%d B｜sha %s" % (len(L2), len(body), hashlib.sha256(body).hexdigest()[:12]))
if not GO:
    print(u"（試跑，未寫檔）")
    sys.exit(0)
bk = HP.bakpath(u"r181h")
io.open(bk, "wb").write(raw)
io.open(HP.SRC, "wb").write(body)
assert io.open(HP.SRC, "rb").read() == body, u"回讀不合"
print(u"已寫入；備檔 %s" % os.path.basename(bk))
