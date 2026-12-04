# -*- coding: utf-8 -*-
"""第 205 輪 H 案（半實修順）：七葉窟標記・凡夫視角・論戰詞・地名。"""
import io
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hulan_path as HP  # noqa: E402
from corpslice import V  # noqa: E402

GO = u"--go" in sys.argv
L = io.open(HP.SRC, encoding="utf-8", newline="").read().split(u"\r\n")

E = [
    (3960, u"得叉尸羅大學", u"得叉尸羅（古印度著名學術重鎮）"),
    (5459, u"一場在聖者之間爆發的激烈大爭論，瞬間在七葉窟內引爆：",
     u"以下四派之辯，係**若以現代法理還原其爭執焦點**，非律文原有之派系與台詞；律文所記，止於大眾%s與大迦葉之共立制限。一場圍繞微細戒邊界的爭論，遂在七葉窟內展開："
     % V(u"言各不定")),
    (5468, u"五百位已經徹底斷盡煩惱、親見空性的阿羅漢，面對具體的「法律條文邊界」，竟然四派各執，無一共同之議。",
     u"五百位已經斷盡煩惱、親見空性的阿羅漢，面對具體的「法律條文邊界」，所見各異，一時難有共議。"),
    (5577, u"大迦葉則以鐵血護法的凡夫視角", u"大迦葉則以立足於凡夫處境的護法視角"),
    (5689, u"但整個傳戒過程已經徹底淪為了一場「毫無靈魂的宗教雜耍」：",
     u"但整個傳戒過程多已流於形式，淪為「缺乏制意內涵的宗教儀軌」："),
    (753, u"最愚蠢的方法", u"最難奏效的方法"),
    (5843, u"最愚蠢的方法", u"最難奏效的方法"),
    (5942, u"建立在一個荒謬透頂的迷信之上", u"建立在一個過度樂觀的假設之上"),
    (6037, u"這是現代人自欺欺人最深的精神幻覺。", u"這往往是一種容易落空的期待。"),
    (6078, u"這種低幼的道德說教", u"這種單純的道德說教"),
]

bad = []
for ln, old, new in E:
    s = L[ln - 1]
    base = s.rstrip(u" ")
    c = base.count(old) if old == base else s.count(old)
    if c != 1:
        bad.append((ln, u"錨點 %d 見：%s" % (c, old[:46])))
if bad:
    print(u"✗ 錨點不合 %d 處：" % len(bad))
    for x in bad:
        print(u"  L%s｜%s" % x)
    sys.exit(1)

print(u"H 案 %d 處｜乾跑：" % len(E))
for ln, old, new in E:
    print(u"L%-5d 舊｜%s" % (ln, old[:70]))
    print(u"      新｜%s" % new[:70])
if not GO:
    print(u"（未加 --go，未寫檔）")
    sys.exit(0)

bak = HP.bakpath("205h")
io.open(bak, "wb").write(io.open(HP.SRC, "rb").read())
for ln, old, new in E:
    s = L[ln - 1]
    base = s.rstrip(u" ")
    L[ln - 1] = (new + s[len(base):]) if old == base else s.replace(old, new, 1)
out = u"\r\n".join(L)
assert out.count(u"\r") == len(L) - 1 == out.count(u"\n"), u"形制不合"
io.open(HP.SRC, "wb").write(out.encode("utf-8"))
print(u"✓ 已寫入 %d 處｜備份 %s" % (len(E), bak))
print(u"形制｜行 %d・CR %d・LF %d" % (len(L), out.count(u"\r"), out.count(u"\n")))
