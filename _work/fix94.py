# -*- coding: utf-8 -*-
"""第 94 輪（外路第卅九報之真者）：
  ① 38 案【案發現場】標籤補回右括號 】（與全書 87 處成例一致）
  ② 三處跨章指針：瞻病案改第十二章；『行款全貌』改第十一・十二章
  ③ 補回摩訶男自溺案之考據按語（出他典不充本律）
  ④ 四種淨地：依裁決升為逐字，並標大正藏卷四十三（本地語料為節本，未收此段）
用法：python -X utf8 _work/fix94.py [--go]
"""
import io
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import hulan_path as HP

GO = u"--go" in sys.argv
NL = u"\r\n"
BOOK = HP.SRC
raw0 = io.open(BOOK, encoding="utf-8", newline=u"").read()
raw = raw0
LOG = []

# ① 標籤】
pat = re.compile(u"\\* \\*\\*【案發現場（([^】\\n]{1,40})）：\\*\\*")
n1 = len(pat.findall(raw))
raw = pat.sub(lambda m: u"* **【案發現場（%s）】：**" % m.group(1), raw)
LOG.append((u"標籤補】", n1))
assert n1 == 38, n1


def sub(tag, old, new, n=1):
    global raw
    c = raw.count(old)
    assert c == n, u"%s：命中 %d（期 %d）" % (tag, c, n)
    raw = raw.replace(old, new)
    LOG.append((tag, n))


# ② 指針
sub(u"指針·瞻病", u"【與第十一章犍度「瞻病」案例互為表裡", u"【與第十二章犍度「瞻病」案例互為表裡")
sub(u"指針·憲法法院", u"於第十一章專敘其制", u"於第十一・十二章專敘其制")
sub(u"指針·行款全貌", u"那些行款的全貌在第十一章。", u"那些行款的全貌在第十一・十二章。")

# ③ 摩訶男按語
NOTE = (u"*（按：繫髮自溺之詳，出於他典所傳；本律衣犍度但記琉璃王見而慈心，嘆其「為親里故不惜身命」，"
        u"遂放釋種，以及釋種剝脫露形、諸比丘不敢與衣、佛言「借衣」之文。"
        u"此處取其義而足其文，不以他典之詳充本律。）*")
sub(u"補按語·摩訶男",
    u"佛陀震怒，降下最高指令：**「借衣！勿令露形來見我！」**  " + NL +
    u"* **【防禦靶點】：** 【第一重根本：殺戒之極致自我約束】",
    u"佛陀震怒，降下最高指令：**「借衣！勿令露形來見我！」**  " + NL + NL + NOTE + NL +
    u"* **【防禦靶點】：** 【第一重根本：殺戒之極致自我約束】")

# ④ 四種淨地
OLD4 = (u"> **【律制】：** 律聽四種淨地——一者檀越分處、二者未施僧地、三者無籬障處、四者僧作白二羯磨結；"
        u"結已，此處得積蓄飲食器物而無宿食之過。（此段之文，本地語料未見，今撮律家通說之義，不作逐字。）")
NEW4 = (u"> **【律制】：** **「有四種淨地：一者，檀越、若經營人作僧伽藍時，分處如是言：某處為僧作淨地；"
        u"第二者，若為僧作僧伽藍，未施僧；第三者，若半有籬障，若多無籬障，若都無籬障，若垣牆、若塹亦如是；"
        u"第四者，僧作白二羯磨結。」**（出《四分律》卷第四十三·房舍犍度，大正藏 T22n1428，頁874下；"
        u"本地語料僅存節本，未收此段，今依大正藏本錄之。）")
sub(u"淨地歸真", OLD4, NEW4)

print(u"── 帳 ──")
for t, c in LOG:
    print(u"  %-14s %d" % (t, c))
L0, L1 = raw0.split(NL), raw.split(NL)
print(u"行 %d → %d｜B %d → %d" % (len(L0), len(L1), len(raw0.encode()), len(raw.encode())))
if not GO:
    print(u"（乾跑：未寫檔）")
    sys.exit(0)
bk = HP.bakpath(u"94")
io.open(bk, "wb").write(raw0.encode("utf-8"))
io.open(BOOK, "wb").write(raw.encode("utf-8"))
chk = io.open(BOOK, "rb").read().decode("utf-8")
assert chk == raw
print(u"已入冊｜備份 %s｜回讀全等" % os.path.relpath(bk, HP.ROOT))
