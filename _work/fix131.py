# -*- coding: utf-8 -*-
"""第 131 輪：鏡像 22 塊敘事通讀之果——三塊歸真（階次・賊名・忽起長者之因）。

通讀法（130 立）：逐塊拆為名・數・事・限四類，回語料查。本輪所得三病，皆在「數」與「事」：
甲・戒斷四階：面題作四階，正文卻云「次第開三階」；五分律之文實四層
    （令嗅酒器→以酒著餅中→若羹粥中令噉→聽以酒與之）。名相亦須記：此典作「沙竭陀」，本律作「娑伽陀」。
乙・五賊之最：舊云「兩典用詞如一」；實則本律作『最上大賊』（1 見）、化地部作「最大賊」（2 見），
    同為賊中之最，一字異耳——「如一」之說過之。
丙・忽起長者：舊云「適逢商隊求購」；五分律卷第七實作：座中商賈歎其無求，「即斂百千兩金以酬其施」，
    又以其父為彼師「與百千兩金以敦舊情」，王舍大臣及所賃主亦各送金——是酬施與敦舊，非買賣。
自查四關（130 之教：刀之自校清單須隨形制之約而全）：
    『』／「」引文逐條對語料・新句不得含 U+30FB・不得夾拉丁（引文除外）・不得帶簡形（MAP 掃）。
用法：python -X utf8 _work/fix131.py [--go]
"""
import io
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _simpmap
import _simpdict

import hulan_path as HP
import _tk
import wufen
import propernames as PN

GO = u"--go" in sys.argv
NL = chr(13) + chr(10)
BOOK = HP.SRC
raw0 = io.open(BOOK, encoding="utf-8", newline=u"").read()
raw = raw0
LOG = []
MAP = {}
MAP.update(getattr(_simpdict, "MAP", {}))
MAP.update(getattr(_simpmap, "MAP", {}))

KNIFE = []          # (標, 舊片段, 新片段)

KNIFE.append((u"甲・戒斷四階・名相", u"《五分律》卷第八記此案之後半：娑伽陀受制不敢復飲",
              u"《五分律》卷第八記此案之後半：娑伽陀（此典作沙竭陀）受制不敢復飲"))
KNIFE.append((u"甲・戒斷四階・階次", u"佛乃次第開三階——", u"佛乃次第開四階——"))
KNIFE.append((u"乙・五賊之最・詞非如一",
              u"本律此案亦言「最上大賊」，兩典用詞如一，非本書之創。",
              u"本律此案作『最上大賊』，彼但作「最大賊」——同為賊中之最，一字異耳，非本書之創。"))
KNIFE.append((u"丙・忽起長者・因非買賣",
              u"貧者傾其工錢設食供僧，適逢商隊求購，一日之間「瓶沙王復拜為大臣，一日之中，蔚然富貴，國人號為忽起長者」；",
              u"貧者傾其工錢設食供僧，座中商賈歎希，「即斂百千兩金以酬其施」，王舍大臣及賃主亦各送金；"
              u"於是「瓶沙王復拜為大臣，一日之中，蔚然富貴，國人號為忽起長者」；"))

for tag, old, new in KNIFE:
    n = raw.count(old)
    assert n == 1, u"%s 錨命中 %d（宜 1）" % (tag, n)
    raw = raw.replace(old, new)
    LOG.append(tag)

# ── 自查四關（於新成之塊上，非於改稿之空言）────────────────────────
import re

L = raw.split(NL)
blocks = [l for l in L if l.startswith(u"> **【化地部鏡像")]
unich = chr


def _qq(line, o, c):
    return re.findall(o + u"([^" + c + u"]+)" + c, line)


print(u"關一・引文有據（鏡像 22 塊・「」歸五分／『』歸四分）")
bad = 0
for l in blocks:
    for q in _qq(l, u"『", u"』"):
        if len(_tk.norm(q)) >= 6 and _tk.norm(q) not in _tk.VINAYA:
            print(u"   × 四分無據：%s" % q[:30])
            bad += 1
    for q in _qq(l, u"「", u"」"):
        n = len(wufen.norm(q))
        if n >= 10 and not wufen.has(q):
            print(u"   × 五分無據：%s" % q[:30])
            bad += 1
        elif 4 <= n < 10 and not (wufen.has(q) or wufen.norm(q) in _tk.VINAYA):
            if u"此形在此律 0 見" not in q:
                print(u"   × 兩典俱無（短引）：%s" % q[:30])
                bad += 1
print(u"   小計病 %d（宜 0）" % bad)

print(u"關二・分隔符（U+30FB 全書須 0）｜今 %d 枚" % raw.count(unich(0x30FB)))
print(u"關三・簡形（MAP 掃新三塊）")
simp = 0
for l in L:
    if l.startswith(u"> **【化地部鏡像") and (u"戒斷四階" in l or u"五賊之最" in l or u"忽起長者" in l):
        h = sorted({c for c in l if c in MAP})
        for c in h:
            print(u"   × U+%04X %s->%s" % (ord(c), c, MAP[c]))
        simp += len(h)
print(u"   小計 %d 枚（宜 0）" % simp)

print(u"關四・專名同段共見")
pm = 0
for l in L:
    if l.startswith(u"> **【化地部鏡像"):
        qs = [q for q in _qq(l, u"「", u"」") if len(wufen.norm(q)) >= 6]
        n, miss, un = PN.cooccur(u"五分", l, qs)
        if miss:
            print(u"   × %s｜%s" % (l[8:22], u"、".join(miss)))
            pm += len(miss)
print(u"   小計 %d 枚（宜 0）" % pm)
assert bad == 0 and raw.count(unich(0x30FB)) == 0 and simp == 0 and pm == 0, u"自查未過"

for tag in (u"戒斷四階", u"五賊之最", u"忽起長者"):
    for l in L:
        if l.startswith(u"> **【化地部鏡像·" + tag):
            print(u"—— 目視・%s ——\n%s" % (tag, l))
L0 = raw0.split(NL)
print(u"行 %d → %d｜B %d → %d" % (len(L0), len(L), len(raw0.encode("utf-8")), len(raw.encode("utf-8"))))
print(u"共 %d 刀" % len(LOG))
for t in LOG:
    print(u"  " + t)
if not GO:
    print(u"（乾跑：未寫檔）")
    sys.exit(0)
bk = HP.bakpath(u"131")
io.open(bk, "wb").write(raw0.encode("utf-8"))
io.open(BOOK, "wb").write(raw.encode("utf-8"))
assert io.open(BOOK, "rb").read().decode("utf-8") == raw
print(u"已入冊｜備份 %s｜回讀全等" % os.path.relpath(bk, HP.ROOT))
