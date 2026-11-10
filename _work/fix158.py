# -*- coding: utf-8 -*-
"""第 158 輪・甲一：城郭之喻改平行雙翼——名之 sweep（十四處）。

由：157 已改全景圖之實（雙翼並列），今平其名。先量而後改：
    「第三重／第四重」全書各 26／21 行，其中**城牆義只五處**（圖・圖注・二節題・辨名按語），
    餘皆波羅夷之次（第三重戒＝殺戒・第四重戒＝大妄語）、第九章之「重鎮」、
    第十四章尼捨墮板塊之序、第二十一章意志力防線之序——四者俱不動，且於辨名按語中一併辨明。
    「內城門／外城牆」之散文用法 14 處俱改（目錄兩處俟 tocsync 重生）。
口徑：圖欄之代換以原字數補白，保其格寬；每處錨須唯一（或明記其數）。
用法：python -X utf8 _work/fix158.py [--go]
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

raw = io.open(HP.SRC, encoding="utf-8", newline=u"").read()
L = raw.split(CR)
N0 = len(L)
print(u"【起】%d 行・%d B・sha %s" % (N0, len(raw.encode("utf-8")),
                                    hashlib.sha256(raw.encode("utf-8")).hexdigest()[:12]))

# ── 圖欄：保字數 ────────────────────────────────────────────
i = [k for k, l in enumerate(L) if l.startswith(u"│ 第四重：外城牆")]
assert len(i) == 1, i
k = i[0]
cells = L[k].split(u"│")
assert len(cells) == 4, cells
lc, rc = cells[1], cells[2]
nl = u" 西翼：身口動態牆與警戒陣地"
nr = u" 東翼：資財管制門與物資閘"
assert len(nl) <= len(lc) and len(nr) <= len(rc), u"新欄過長"
L[k] = u"│" + nl.ljust(len(lc)) + u"│" + nr.ljust(len(rc)) + u"│"
assert len(L[k]) == len(cells[0]) + len(lc) + len(rc) + 3 + len(cells[3])
print(u"【一・圖欄】L%d｜%d 字→%d 字（格寬不變）" % (k + 1, len(u"│".join(cells)), len(L[k])))
print(u"      %s" % L[k])

CUTS = [
    (u"二・圖注", u"第三重與第四重在律中同屬", u"東翼與西翼在律中同屬", 1),
    (u"三・東翼節題", u"#### 第三重：物資軍械管制與內城門——三十捨墮法",
     u"#### 東翼：資財管制門——三十捨墮法（物資軍械管制）", 1),
    (u"四・西翼節題", u"#### 第四重：外城牆與動態警戒陣地——九十單提法",
     u"#### 西翼：身口動態牆——九十單提法（動態警戒陣地）", 1),
    (u"五・按語之喻名", u"本書以「內城門／外城牆」為喻", u"本書以「東翼／西翼」為喻", 1),
    (u"六・破城第二階段", u"第二階段：外城牆與內城門同失", u"第二階段：西翼與東翼同失", 1),
    (u"七・弓弩手與管制哨", u"外城牆上的弓弩手（單提）與內城門的物資管制哨（捨墮）",
     u"西翼城牆上的弓弩手（單提）與東翼的物資管制哨（捨墮）", 1),
    (u"八・護城河與城牆", u"如果沒有護城河與外城牆", u"如果沒有護城河與雙翼城牆", 1),
    (u"九・三處總述", u"外城牆與內城門（單提、捨墮）", u"平行雙翼（單提管身口、捨墮管物資）", 3),
    (u"十・第七章結語題", u"宮牆修好了，還要守住內城門", u"宮牆修好了，還要守住資財之門", 2),
    (u"十一・第八章導言", u"佛陀在三十捨墮這道內城門之外，架設了一座覆蓋面更加遼闊、警戒更加敏銳的重型火網",
     u"佛陀於管物資的三十捨墮（東翼）之外，別立管身口的一道防線，覆蓋面更加遼闊、警戒更加敏銳，是為重型火網", 1),
]
for tag, old, new, want in CUTS:
    n = sum(l.count(old) for l in L)
    assert n == want, u"%s：錨見 %d（應 %d）" % (tag, n, want)
    for j, l in enumerate(L):
        if old in l:
            L[j] = l.replace(old, new)
    print(u"【%s】%d 處｜%d 字→%d 字" % (tag, n, len(old), len(new)))

# ── 辨名按語全改 ────────────────────────────────────────────
OLD_AN = u"**另辨一名：本書兩處用『重』字不同義。**"
i = [k for k, l in enumerate(L) if l.startswith(OLD_AN)]
assert len(i) == 1, i
NEW_AN = (u"**另辨一名：本書用『重』字有數義，不可混讀。** 城郭之喻今作「核心（第一重・波羅夷）"
          u"—宮牆（第二重・僧殘）—平行雙翼（東翼捨墮・西翼單提）—外圍護城河（第五重・眾學與提舍尼）」；"
          u"雙翼不與上下為縱深，故不稱第三重、第四重。各案例【防禦靶點】中所稱『第N重戒』或『第N重根本』，"
          u"指四波羅夷之次（第三重戒是殺戒、第四重戒是大妄語），與城郭之喻無涉。"
          u"又第九章之『第N重鎮』乃該章板塊之序，第二十一章之『第N重』乃意志力防線之序，"
          u"第十四章之『第三重』乃尼捨墮板塊之序——三者各就地立名，皆非城郭之重。讀者據上下文自辨。")
L[i[0]] = NEW_AN
print(u"【十二・辨名按語】L%d｜%d 字→%d 字" % (i[0] + 1, len(raw.split(CR)[i[0]]), len(NEW_AN)))

out = CR.join(L)
assert out.count(chr(13)) == len(L) - 1 == out.count(chr(10)), u"CRLF 形制不合"
assert len(L) == N0, u"行數忽變"
import difflib
bad, hunks = [], 0
MARK = [u"西翼", u"東翼", u"雙翼", u"資財之門", u"不可混讀"]
for tag, a1, a2, b1, b2 in difflib.SequenceMatcher(None, raw.split(CR), L, autojunk=False).get_opcodes():
    if tag == u"equal":
        continue
    hunks += 1
    seg = u"\n".join(L[b1:b2])
    if not any(m in seg for m in MARK):
        bad.append(u"意外之改 %s L%d" % (tag, b1 + 1))
    for c in sorted({x for x in seg if x in MAP}):
        bad.append(u"簡形 U+%04X %s" % (ord(c), x))
    for l in L[b1:b2]:
        if l.count(u"**") % 2:
            bad.append(u"粗體奇數 L%d" % (b1 + 1))
print(u"【檢】%d hunks・病 %d｜%s" % (hunks, len(bad), u"・".join(bad[:10]) if bad else u"無"))
assert not bad, bad
if not GO:
    print(u"（乾跑・未寫檔）")
    sys.exit(0)
BK = HP.bakpath(u"r158")
io.open(BK, "wb").write(raw.encode("utf-8"))
io.open(HP.SRC, "wb").write(out.encode("utf-8"))
assert io.open(HP.SRC, encoding="utf-8", newline=u"").read() == out
print(u"【入冊】備份 %s・%d 行・%d B・sha %s" % (
    os.path.basename(BK), len(L), len(out.encode("utf-8")),
    hashlib.sha256(out.encode("utf-8")).hexdigest()[:12]))
