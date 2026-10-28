# -*- coding: utf-8 -*-
"""第 91 輪・新兩章之引文歸真與降式樣：
  ① 壬（【律制】欄）四段無據者：三段歸真（補『……』或改原形）、一段降式樣
  ② 戊（粗體包引號）：逐段以『……』切分對語料；有一段無據者，去其粗體（存文，不存逐字之稱）
  ③ hlannot ④ 段長：逾 320 字者於句末補空行
用法：python -X utf8 _work/fix91.py [--go]
"""
import io
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "_work"))
import hulan_path as HP
import _tk

GO = u"--go" in sys.argv
NL = u"\r\n"
BOOK = HP.SRC
raw0 = io.open(BOOK, encoding="utf-8", newline=u"").read()
raw = raw0
PUNC = re.compile(u"[，、：；。（）「」『』…—·\\s\\*！？]")
T = _tk.VINAYA


def norm(s):
    return PUNC.sub(u"", s)


N = norm(T)


def ok(frag):
    parts = [p for p in frag.split(u"……") if norm(p)]
    return bool(parts) and all(norm(p) in N for p in parts)


LOG = []

# ── ① 壬：四段 ────────────────────────────────────────────────
rep = lambda o, n, tag: None


def sub(tag, old, new):
    global raw
    c = raw.count(old)
    assert c == 1, u"%s：命中 %d" % (tag, c)
    raw = raw.replace(old, new)
    LOG.append(tag)


# (a) 雜糅佛經：語料作「…而欲雜糅佛經佛言聽隨國俗…」，「佛言」為敘述語，以『……』代之；『！』去之
sub(u"壬a 雜糅佛經",
    u"**「汝等癡人！此乃是毀損，以外道言論而欲雜糅佛經。聽隨國俗言音所解誦習佛經。」**",
    u"**「汝等癡人，此乃是毀損，以外道言論而欲雜糅佛經。……聽隨國俗言音所解誦習佛經。」**")
# (b) 四種淨地：本地語料無此文 → 降式樣（不用引號，作義撮）
sub(u"壬b 四種淨地",
    u"> **【律制】：** **「若僧時到僧忍聽，僧今結某處作淨地。白如是。……有四種淨地：一者檀越分處、二者未施僧地、三者無籬障處、四者僧作白二羯磨結。」**",
    u"> **【律制】：** 律聽四種淨地——一者檀越分處、二者未施僧地、三者無籬障處、四者僧作白二羯磨結；結已，此處得積蓄飲食器物而無宿食之過。（此段之文，本地語料未見，今撮律家通說之義，不作逐字。）")
# (c) 覆鉢白文：語料作「清凈」「不相來往」
sub(u"壬c 覆鉢白文",
    u"**「此大離奢，沓婆摩羅子清淨，而以無根波羅夷法謗。若僧時到僧忍聽，僧今為此大離奢作覆鉢不相往來。白如是。」**",
    u"**「此大離奢，沓婆摩羅子清凈，而以無根波羅夷法謗。若僧時到僧忍聽，僧今為此大離奢作覆鉢不相來往，白如是。」**")
# (d) 廁外彈指：語料作「謦咳」
sub(u"壬d 廁外彈指",
    u"**「不應久忍大小便……彼至廁外應彈指若謦欬，若有人非人令知。……自今已去，為舊比丘制法，舊比丘應隨順。」**",
    u"**「不應久忍大小便……彼至廁外應彈指若謦咳若有人非人令知。……自今已去，為舊比丘制法，舊比丘應隨順。」**")

# ── ② 戊：粗體包引號逐段核 ──────────────────────────────────────
a = raw.find(u"# 第十一章")
b = raw.find(u"# 第十三章")
assert 0 < a < b, (a, b)
seg = raw[a:b]
pat = re.compile(u"\\*\\*「([^」]{2,})」\\*\\*")
n_keep = n_strip = 0


def one(m):
    global n_keep, n_strip
    if ok(m.group(1)):
        n_keep += 1
        return m.group(0)
    n_strip += 1
    return u"「%s」" % m.group(1)


seg2 = pat.sub(one, seg)
raw = raw[:a] + seg2 + raw[b:]
LOG.append(u"戊：粗體引號存 %d・降式樣 %d" % (n_keep, n_strip))

# ── ③ 段長：印面 >320 字者於句末補空行 ───────────────────────────
L = raw.split(NL)
ins = 0
out = []
for l in L:
    out.append(l)
    cur = l
    if len(cur) > 320 and not cur.startswith((u"#", u">", u"|", u"```", u"-", u"*", u"  ")):
        out.pop()
        while len(cur) > 320:
            k = cur.rfind(u"。", 0, 320)
            if k <= 120:
                break
            out.append(cur[:k + 1])
            out.append(u"")
            cur = cur[k + 1:].lstrip()
            ins += 1
        out.append(cur)
LOG.append(u"段長切分：%d 段" % ins)
raw = NL.join(out)

print(u"── 帳 ──")
for t in LOG:
    print(u"  " + (t if isinstance(t, str) else str(t)))
L0, L1 = raw0.split(NL), raw.split(NL)
print(u"行 %d → %d｜B %d → %d" % (len(L0), len(L1), len(raw0.encode()), len(raw.encode())))
if not GO:
    print(u"（乾跑：未寫檔）")
    sys.exit(0)
bk = HP.bakpath(u"91c")
io.open(bk, "wb").write(raw0.encode("utf-8"))
io.open(BOOK, "wb").write(raw.encode("utf-8"))
chk = io.open(BOOK, "rb").read().decode("utf-8")
assert chk == raw
print(u"已入冊｜備份 %s｜回讀全等" % os.path.relpath(bk, HP.ROOT))
