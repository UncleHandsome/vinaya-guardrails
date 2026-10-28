# -*- coding: utf-8 -*-
"""第 89 輪之四刀：B1 改圍籬式樣（避散文半形斜線）＋兩段逾 320 字者於語意轉折處分段。
用法：python -X utf8 _work/hlfix89d.py [--go]
"""
import io
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import hulan_path as HP

GO = u"--go" in sys.argv
NL = u"\r\n"
BOOK = HP.SRC
raw0 = io.open(BOOK, encoding="utf-8", newline=u"").read()
raw = raw0
EDITS = []


def rep(tag, old, new, n=1):
    global raw
    c = raw.count(old)
    assert c == n, u"%s：命中 %d（期 %d）" % (tag, c, n)
    raw = raw.replace(old, new)
    EDITS.append((tag, len(new) - len(old)))


# ── B1：原始 HTML 換 pandoc 圍籬 div（尺不容散文半形斜線）──────────
rep(u"B1 改圍籬",
    u"<p class=\"alias\">（本書題名《佛陀的護欄》，以遮衛性為全書宗綱）</p>",
    u"::: {.alias}" + NL + u"（本書題名《佛陀的護欄》，以遮衛性為全書宗綱）" + NL + u":::")

# ── hlannot ④：兩段逾 320 字者分段（語意轉折處，一字不動）─────────
rep(u"分段·三義",
    u"投入於對微細心念與起心動念之「念念分明（正念）」。其三，**驗證成本**",
    u"投入於對微細心念與起心動念之「念念分明（正念）」。" + NL + NL + u"其三，**驗證成本**")
rep(u"分段·兩柱",
    u"以之為一面定期擦亮的鏡子，則真有效。**必須嚴肅告誡",
    u"以之為一面定期擦亮的鏡子，則真有效。" + NL + NL + u"**必須嚴肅告誡")

print(u"共 %d 刀" % len(EDITS))
for t, d in EDITS:
    print(u"  %-12s %+5d 字" % (t, d))
L0 = raw0.split(NL)
L1 = raw.split(NL)
print(u"行數 %d → %d（%+d）" % (len(L0), len(L1), len(L1) - len(L0)))
if not GO:
    print(u"（乾跑：未寫檔）")
    sys.exit(0)
bk = HP.bakpath(u"89d")
io.open(bk, "wb").write(raw0.encode("utf-8"))
io.open(BOOK, "wb").write(raw.encode("utf-8"))
chk = io.open(BOOK, "rb").read().decode("utf-8")
assert chk == raw, u"回讀不等！備份 %s" % bk
print(u"已入冊｜備份 %s｜回讀全等" % os.path.relpath(bk, HP.ROOT))
