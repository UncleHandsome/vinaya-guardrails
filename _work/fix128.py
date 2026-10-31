# -*- coding: utf-8 -*-
"""第 128 輪：丙案第四面【五部多棱鏡·四藥】＋凡例補《四分律》卷次之界說。

面：第七章案例十七末（化地部鏡像「四種含消藥」之後、案例十八之前）。
引文俱先以各部語料核，卷次俱以 canonvol 反查；刀內 chk() 不合即不舉刀。
用法：python -X utf8 _work/fix128.py [--go]
"""
import io
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hulan_path as HP
import canonvol as CV
import _tk
import pali
import wufen
import shisong
import sengqi

GO = u"--go" in sys.argv
NL = chr(13) + chr(10)
BOOK = HP.SRC
raw0 = io.open(BOOK, encoding="utf-8", newline=u"").read()
raw = raw0
LOG = []
MOD = {u"四分": None, u"五分": wufen, u"十誦": shisong, u"僧祇": sengqi, u"巴利": pali}


def hasq(canon, q):
    if canon == u"四分":
        return _tk.norm(q) in _tk.VINAYA
    return MOD[canon].has(q)


def chk(canon, vol, quotes):
    got = set()
    for q in quotes:
        assert hasq(canon, q), u"%s 無據：%s" % (canon, q[:26])
        got |= set(CV.vols(canon, q))
    assert vol in got, u"%s 卷 %d 不在實見 %s 之列" % (canon, vol, sorted(got))
    return u"、".join(CV.label(canon, x) for x in sorted(got))


def rep(tag, old, new):
    global raw
    n = raw.count(old)
    assert n == 1, u"%s 錨命中 %d（宜 1）" % (tag, n)
    raw = raw.replace(old, new)
    LOG.append(tag)


Q4 = {
    u"四分": [u"若時藥和時藥非時藥和時藥七日藥和時藥盡形壽藥和時藥應受作時藥"],
    u"五分": [u"若時藥非時藥合受應幾時服", u"應從時藥不得非時服"],
    u"十誦": [u"何等四種藥一時藥二時分藥三七日藥四盡形藥", u"未漉漿汁是名時藥",
              u"若淨漉漿汁是名時分藥", u"若和合一處此藥時應服非時不應服"],
    u"僧祇": [u"一者時藥二者夜分藥三者七日藥四者盡壽藥"],
    u"巴利": [u"yāvakālikaṁ yāvakāle nidahitvā bhuñjati",
              u"sattāhakālikaṁ sattāhaṁ nidahitvā bhuñjati"],
}
print(u"實見｜五分 %s｜十誦 %s｜僧祇 %s" % (
    chk(u"五分", 22, Q4[u"五分"]), chk(u"十誦", 26, Q4[u"十誦"]), chk(u"僧祇", 3, Q4[u"僧祇"])))
for q in Q4[u"四分"]:
    assert hasq(u"四分", q), u"四分無據：%s" % q
for q in Q4[u"巴利"]:
    assert pali.has(q), u"巴利無據：%s" % q

BLOCK = (u"> **【五部多棱鏡·四藥】** 藥分四限，五部異名而異切線，其中最嚴的一招卻三部共用："
         u"和合則從最短。四分不列名目而直判和合：『" + Q4[u"四分"][0] + u"』——四者相混，一律降為時藥。"
         u"五分（卷第二十二）設問而立答：優波離問『" + Q4[u"五分"][0] + u"』，佛言『" + Q4[u"五分"][1] + u"』。"
         u"十誦（卷第二十六）先列四名：『" + Q4[u"十誦"][0] + u"』，其切線只在一漉之間——『" + Q4[u"十誦"][1] +
         u"』、『" + Q4[u"十誦"][2] + u"』，濾過乃可隔宿；和合亦同判：『" + Q4[u"十誦"][3] + u"』。"
         u"僧祇（卷第三）不以此四限立藥法，而先立產權：盜戒計物，即列『" + Q4[u"僧祇"][0] + u"』。"
         u"巴利則以受蓄之刻定期限之始：『" + Q4[u"巴利"][0] + u"』、『" + Q4[u"巴利"][1] + u"』。"
         u"根有於本地之文未見四名並列之句，此題俟考。"
         u"**一盒混裝，全盒歸於最短的那個期限**——保鮮之法未立之前，律中已有失效之日期。")

_bare = re.sub(u"『[^』]*』", u"", BLOCK)
_lat = sorted(set(re.findall(u"[A-Za-z]", _bare)))
assert not _lat, u"新面夾拉丁：%s" % _lat

rep(u"甲・第四面四藥（案例十七末）", NL + NL + u"---" + NL + NL + u"#### 案例十八：斷僧物自入己戒",
    NL + NL + BLOCK + NL + NL + u"---" + NL + NL + u"#### 案例十八：斷僧物自入己戒")

rep(u"乙・凡例補四分卷次之界說",
    u"故二部於兩式內不標卷次。其處數隨文自見，此不別計。",
    u"故二部於兩式內不標卷次；書中別署《四分律》之卷次者，乃依大正藏原卷之次第標出，為備檢索而設，"
    u"本地語料無從覆核。其處數隨文自見，此不別計。")

print(u"共 %d 刀" % len(LOG))
for t in LOG:
    print(u"  " + t)
print(u"—— 新面全文（目視）——")
print(BLOCK)
L0, L1 = raw0.split(NL), raw.split(NL)
print(u"行 %d → %d｜B %d → %d" % (len(L0), len(L1), len(raw0.encode("utf-8")), len(raw.encode("utf-8"))))
if not GO:
    print(u"（乾跑：未寫檔）")
    sys.exit(0)
bk = HP.bakpath(u"128")
io.open(bk, "wb").write(raw0.encode("utf-8"))
io.open(BOOK, "wb").write(raw.encode("utf-8"))
assert io.open(BOOK, "rb").read().decode("utf-8") == raw
print(u"已入冊｜備份 %s｜回讀全等" % os.path.relpath(bk, HP.ROOT))
