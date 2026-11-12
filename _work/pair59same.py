# -*- coding: utf-8 -*-
"""五部律升級續：同物異制・亡僧遺物與寄衣時效。"""
import io
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F2 = os.path.join(ROOT, u"如法推尋：僧伽憲政、法權審理與修復正義.txt")
BAK = os.path.join(ROOT, "_archive", u"備份", u"AI清理前")
WUF = os.path.join(ROOT, u"五分律")
WRITE = "--write" in sys.argv
NL = chr(13) + chr(10)
DISC = u"*（部派之鏡，不充本律逐字，不入百零二案之帳；引文已就本地語料覆核。）*"
ADD = [
    u"> **〔同物異制・亡僧遺物與寄衣時效〕** 《四分律》卷第三十八至四十九（亡比丘衣物法）以『亡者身物→現前僧應分；瞻病五法者→白二羯磨與之；臨終囑付→先從其言』為序；化地部《五分律》卷第二十一則立：「**若比丘舉衣經十二年，不還取者，應集僧平價，作四方僧用。若彼比丘後還，以四方僧物償，若不受者善！**」**二者非同一事**：四分所治者，**亡僧遺物**之歸屬；五分所治者，**生者寄衣**之遷延。一以「主已不在」而歸現前僧，一以「主尚可還」而歸四方僧並留補償；**物同而制異，以其事異也**。本冊據此立「**僧物三軸**」：一曰**主之在否**，二曰**物之來源**（亡物・寄物・常住物），三曰**時之遠近**（即分・十二年）。三軸既明，則「現前分」「四方用」「補償還」各得其位，不以後世「入常住」一語吞之。" + DISC,
    u"",
]
ANCHOR = u"### 【制度案卷 105】瞻病犍度：次第差看病與不肯者如法治"
QUOTE = u"若比丘舉衣經十二年，不還取者，應集僧平價，作四方僧用。若彼比丘後還，以四方僧物償，若不受者善！"

raw = u""
for fn in sorted(os.listdir(WUF)):
    if fn.endswith(".txt"):
        raw += io.open(os.path.join(WUF, fn), encoding="utf-8", errors="replace").read().replace(u"\r", u"").replace(u"\n", u"").replace(u"「", u"").replace(u"」", u"")
if QUOTE not in raw:
    raise SystemExit(u"✗ 五分語料未見引文")

body = io.open(F2, encoding="utf-8", newline="").read().replace(NL, u"\n")
if body.count(ANCHOR) != 1:
    raise SystemExit(u"✗ 錨不唯一：%d" % body.count(ANCHOR))
L = body.split(u"\n")
i = L.index(ANCHOR)
L[i:i] = ADD
text = u"\n".join(L)
print(u"■ 同物異制插於 L%d 前・%d 行" % (i + 1, len(ADD)))
if not WRITE:
    print(u"\n".join(ADD))
    print(u"\n（乾跑：未落盤）")
    raise SystemExit(0)
dst = os.path.join(BAK, os.path.basename(F2) + u".a59same")
if not os.path.exists(dst):
    io.open(dst, "wb").write(io.open(F2, "rb").read())
out = text.replace(u"\n", NL).encode("utf-8")
assert out.count(b"\n") == out.count(b"\r\n")
io.open(F2, "wb").write(out)
print(u"已落盤：%s・%d 行" % (os.path.basename(F2), len(L)))
