# -*- coding: utf-8 -*-
"""第 182 輪・修刀戊：回補我誤刪之真律文（尼115・偷羅難陀『覺其頭禿』一段）。

病因（我之自犯，以此為供狀）：修刀乙三以「查無即刪」除『摸禿頭』敘事，所搜之 needle
    全是我憑印象重打之形（「偷羅難陀比丘尼往詣其家」「著白衣家衣」），而律之實形作
    「到時著衣持鉢詣一居士家敷座而坐」「輒著他瓔珞衣服，在居士床上臥」「彼捫摸時，覺其頭禿」——
    形不合則命中 0，而 0 不等於無。negchk 久有「帳記其已搜之形」之約，我行刀時反忘之。
    **教：刪文之前須以『名＋物＋事』三軸各搜一遍，並把該條結戒句之上下文全段讀過；
    「查無」若不能列出「已搜之形」，其判即無效。**
今刀：依律之實形回補全段（逐字走 corpslice.Q），並改剖析第二項之說——律固記其羞辱，亦記其計數。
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
from corpslice import Q

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
GO = u"--go" in sys.argv
NL = u"\r\n"
BLK = NL + NL
raw = io.open(HP.SRC, "rb").read()
txt = raw.decode("utf-8-sig")

KEYS = [
    (u"到時詣家", u"到時著衣持鉢詣一居士家敷座而坐"),
    (u"婦脫瓔珞", u"脫身瓔珞衣服入後園洗浴"),
    (u"輒著他衣", u"輒著他瓔珞衣服，在居士床上臥"),
    (u"謂是己婦", u"卒見偷羅難陀，意謂是己婦，即便就臥，手捉捫摸嗚口"),
    (u"先出後還", u"先出行不在，後行還至家內"),
    (u"覺其頭禿", u"彼捫摸時，覺其頭禿"),
    (u"我是誰", u"我是偷羅難陀比丘尼"),
    (u"逐客", u"汝可速去！自今已去莫復更來入我家"),
    (u"嫌怪", u"云何入居士家，著他婦瓔珞衣服在床上臥，使居士嫌怪耶"),
    (u"115結戒", u"若比丘尼入白衣舍內，在小床、大床上，若坐、若臥，波逸提"),
    (u"釋床名", u"白衣舍者，村。小床者，坐床。大床者，臥床"),
    (u"一轉一罪", u"隨脇著床，一轉一一波逸提"),
    (u"獨坐床緣", u"有一獨坐床無人敢坐上者"),
]
S = {}
for k, v in KEYS:
    S[k] = Q(v)
# 律於問句自帶「」，若整句入我之「**…**」即成引號相疊；故只取其內之問語（仍自原檔回切，不重打）
_w = Q(u"彼捫摸時，覺其頭禿，方問言：汝是何人")
assert u"「" in _w, u"問語之回切形不合：%s" % _w
S[u"汝是何人"] = _w.split(u"「")[-1]
assert S[u"汝是何人"] == u"汝是何人", S[u"汝是何人"]
S[u"莫復更來"] = S[u"逐客"].split(u"自今已去")[-1]
assert S[u"莫復更來"] in S[u"逐客"] and S[u"莫復更來"], u"逐客句內無此四字"
print(u"【法源】律句 %d 枚俱回切原檔實形" % len(S))
for k, v in KEYS:
    if S[k] != v:
        print(u"  ⚠ 形異｜%s｜檔實作『%s』" % (k, S[k]))


def q1(k):
    """款①之式樣：「**律句**」（引號在外，粗體在內）。"""
    return u"「**" + S[k] + u"**」"


CUTS = []

a_old = (u"  * **著他婦之衣而臥（第115條）：** 同是偷羅難陀，律於此條呵作" + q1(u"嫌怪") + u"，"
         u"結戒" + q1(u"115結戒") + u"，並歷釋其名：" + q1(u"釋床名") + u"；"
         u"其犯相之細亦在此條：" + q1(u"一轉一罪") + u"——翻身之數即罪數，"
         u"非事後之懲，乃侵佔之計。")
a_new = (u"  * **著他婦之衣而臥（第115條）：** 同是偷羅難陀。律記她" + q1(u"到時詣家") + u"，"
         u"居士婦" + q1(u"婦脫瓔珞") + u"，她卻" + q1(u"輒著他衣") + u"。居士" + q1(u"先出後還") + u"，"
         + q1(u"謂是己婦") + u"——" + q1(u"覺其頭禿") + u"，"
         u"方問" + q1(u"汝是何人") + u"，她答" + q1(u"我是誰") + u"。"
         u"居士不待僧知，當下自封其門：" + q1(u"逐客") + u"。"
         u"諸尼聞而嫌責，世尊以此因緣集僧，呵作" + q1(u"嫌怪") + u"。")
a_new2 = (u"    律因此制" + q1(u"115結戒") + u"，並歷釋其名：" + q1(u"釋床名") + u"——"
          u"床之為坐為臥，律先定其名，才定其罪。犯相之細亦在此條：" + q1(u"一轉一罪") + u"，"
          u"翻身之數即罪數，不待事後之發覺。**頭禿一句不是笑話，是律親手留下的證據："
          u"服可換、身可臥，名藏不住；而施主之家亦有他自己的羯磨——『莫復更來』四字，"
          u"不待僧舉，門已先閉。**")
CUTS.append((u"戊一・回補 115 之全段（依律之實形逐字取）", a_old, a_new + BLK + a_new2))

b_old = (u"  2. **兩度『不語主人』背後的特權幻覺（第84、115條）：** 偷羅難陀之所以敢坐那張無人敢坐之床、"
         u"著他婦之瓔珞而臥，是因為長期的信施供養使她滋生了一種心理病態——"
         u"「把施主的家當作自己的道場，把施主的財產視為自己的特權」。"
         u"律此處不靠羞辱立界，而靠計數立界：坐臥不語主人結一罪，隨脇著床則一轉即又一罪。"
         u"**邊界一旦被視為理所當然，律便把每一次越界都數給你聽。**")
b_new = (u"  2. **兩度『不語主人』背後的特權幻覺（第84、115條）：** 偷羅難陀之所以敢坐那張"
         u"『無人敢坐』之床、著他婦之瓔珞而臥，是因為長期的信施供養使她滋生了一種心理病態——"
         u"「把施主的家當作自己的道場，把施主的財產視為自己的特權」。"
         u"律於此兩用其兵：**一面記盡其羞辱**（捫摸之下" + q1(u"覺其頭禿") + u"、居士自宣"
         + q1(u"莫復更來") + u"），"
         u"**一面以計數立界**（坐臥不語主人結一罪，隨脇著床則一轉即又一罪）。"
         u"羞辱使她無可狡辯，計數使罪有可計——**邊界一旦被視為理所當然，"
         u"律便一面讓她當場現形，一面把每一次越界都數給她聽。**")
CUTS.append((u"戊二・剖析第二項改從律之兩面（羞辱與計數並記）", b_old, b_new))

bad = 0
for tag, a, _b in CUTS:
    n = txt.count(a)
    if n != 1:
        bad += 1
    print(u"【%s】命中 %d" % (tag, n))
print(u"判｜刀 %d 事・不中 %d" % (len(CUTS), bad))
assert bad == 0, u"有刀不中，未寫檔"

import _simpmap
import _simpdict
try:
    import pairsimp
    WATCH = set(pairsimp.WATCH)
except Exception:
    WATCH = set(u"后台干里面服沉")
SIMP = (set(_simpmap.MAP.keys()) | set(_simpdict.MAP.keys())) - WATCH
n_simp = 0
for tag, _a, b in CUTS:
    for ch in sorted({c for c in (tag + b) if c in SIMP} | {c for c in b if c in u"・"}):
        n_simp += 1
        print(u"✗【%s】禁形『%s』U+%04X" % (tag, ch, ord(ch)))
assert n_simp == 0, u"新文有禁形，未寫檔"
QOP = chr(0x300C) + u"**"
for tag, _a, b in CUTS:
    if b.count(u"**") % 2:
        assert False, u"新文粗體不雙：%s" % tag
    for q in [j for j in range(len(b)) if b.startswith(QOP, j)]:
        if b[:q].count(u"**") % 2:
            assert False, u"新文粗體相疊：%s" % tag
    if u"「「" in b or u"」」" in b:
        assert False, u"新文自帶重引號：%s" % tag

if not GO:
    print(u"── 新文覆讀 ──")
    import hlpara
    for tag, _a, b in CUTS:
        print(u"  【%s】%d 字｜%s" % (tag, hlpara.cn(b), re.sub(u"\\s+", u"", b)))
    print(u"（試跑，未寫檔）")
    sys.exit(0)

bk = HP.bakpath(u"r182e")
io.open(bk, "wb").write(raw)
for tag, a, b in CUTS:
    txt = txt.replace(a, b, 1)
L2 = txt.split(NL)
assert txt.count(u"\r") == len(L2) - 1 == txt.count(u"\n"), u"CRLF 自證失敗"
body = txt.encode("utf-8")
if raw.startswith(b"\xef\xbb\xbf"):
    body = b"\xef\xbb\xbf" + body
io.open(HP.SRC, "wb").write(body)
assert io.open(HP.SRC, "rb").read() == body, u"回讀不合"
print(u"【書】%d 行｜%d B｜sha %s｜備檔 %s" % (
    len(L2), len(body), hashlib.sha256(body).hexdigest()[:12], os.path.basename(bk)))
import hlpara
apx0 = hlpara.apx_of(L2)
cen = hlpara.census(L2, apx0)
ov = [(c, n) for c, n in cen if c > 320 and u"十一條如次" not in L2[n - 1]]
print(u"覆量｜印面段落 %d・逾 320 字（除連綴豁免）%d 段" % (len(cen), len(ov)))
for c, n in ov:
    print(u"  長 L%-5d %d字｜%s" % (n, c, L2[n - 1][:44]))
print(u"覆量｜粗體不雙 %d 行・『覺其頭禿』今見 %d 處" % (
    len([1 for s in L2 if s.count(u"**") % 2]), u"".join(L2).count(u"覺其頭禿")))
