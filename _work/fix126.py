# -*- coding: utf-8 -*-
"""第 126 輪：丙案第三面【五部多棱鏡·屏處】入冊＋凡例部派之稱歸真。

三刀：甲・凡例「部派對照」一條（今唯《五分律》→ 兩式）；
      乙・凡例「校核之底」一條（四部未入正文 → 今已各依其語入面）；
      丙・第八章案例五末入第三面（六部定「私密」之六種算法）。
用法：python -X utf8 _work/fix126.py [--go]
"""
import io
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hulan_path as HP
import _tk
import pali
import wufen
import shisong
import sengqi
import genyou

GO = u"--go" in sys.argv
CR, LF = chr(13), chr(10)
NL = CR + LF
BOOK = HP.SRC
raw0 = io.open(BOOK, encoding="utf-8", newline=u"").read()
raw = raw0
LOG = []


def hasq(canon, q):
    if canon == u"四分":
        return _tk.norm(q) in _tk.VINAYA
    return {u"五分": wufen, u"十誦": shisong, u"僧祇": sengqi, u"根有": genyou,
            u"巴利": pali}[canon].has(q)


def rep(tag, old, new):
    global raw
    n = raw.count(old)
    assert n == 1, u"%s 錨命中 %d（宜 1）" % (tag, n)
    raw = raw.replace(old, new)
    LOG.append(tag)


# ── 甲・凡例：部派對照一式 → 兩式 ──────────────────────────────
rep(u"甲・凡例部派對照",
    u"**（部派對照一例）本書以《四分律》為骨架；凡引他部律典（今唯《五分律》）者，另立【化地部鏡像】一欄。**"
    u"欄內之引文不加粗體——粗體與引號相合之形仍專屬《四分律》；其逐字之核，別以《五分律》三十卷本文為尺，"
    u"不與四分律語料相混：兩典異譯，形不可互冒，義可以相參。",
    u"**（部派對照兩式）本書以《四分律》為骨架；凡引他部律典，以兩式入冊：一比一之【化地部鏡像】（專對《五分律》），"
    u"與一面並列數部之【五部多棱鏡】。**兩式欄內之引文皆不加粗體——粗體與引號相合之形仍專屬《四分律》；"
    u"其逐字之核，各以其部之本文為尺，不與四分律語料相混：諸典異譯，形不可互冒，義可以相參。")

# ── 乙・凡例：校核之底（四部未入正文 → 今已入面）──────────────
rep(u"乙・凡例校核之底",
    u"本書正文所引，今唯四分、五分二典；然比較之業，不當止此。校核之底，另備四部：",
    u"本書正文所引之律典，今唯四分、五分、十誦、僧祇、根有、巴利六部；比較之業既不止一面，"
    u"校核之底亦俱已入冊為尺：")
rep(u"乙・凡例未入正文",
    u"四部今止為校核之底，未入正文；",
    u"四部之文今各依其語入【五部多棱鏡】，一面之中，某部之言只取自某部之語料；")

# ── 丙・第三面：屏處 ───────────────────────────────────────────
Q = {
    u"四分": [u"屏處者，見屏處、聞屏處", u"障者，若樹、若牆、若籬、若衣"],
    u"五分": [u"屏處者：眼所不見處"],
    u"十誦": [u"屏處者，是處有壁、有籬席障、薄障、衣幔障"],
    u"僧祇": [u"室者，同障同覆", u"有覆半障，越毘尼罪", u"有覆無障，無罪",
              u"設有餘人，若眠、若狂、若嬰兒、非人、畜生，亦名獨"],
    u"根有": [u"若在屏障中，堪行婬欲處，及在非障處，無有第三人"],
    u"巴利": [u"mātugāmena saddhiṁ raho paṭicchanne āsane nisajjaṁ kappeyya"],
}
for canon, qs in Q.items():
    for q in qs:
        assert hasq(canon, q), u"%s 部無據：%s" % (canon, q[:30])

BLOCK = (u"> **【五部多棱鏡·屏處】** 「與女人獨坐」一戒，六部同禁，而「私密」二字的算法各異。"
         u"四分以見、聞兩軸立法：『" + Q[u"四分"][0] + u"』，連障體之材質亦列：『" + Q[u"四分"][1] + u"』。"
         u"五分於此只立一眼：『" + Q[u"五分"][0] + u"』。"
         u"十誦把定義交給土木：『" + Q[u"十誦"][0] + u"』。"
         u"僧祇開出一張覆障之矩陣：『" + Q[u"僧祇"][0] + u"』，再依完整度分檔——『" + Q[u"僧祇"][1] +
         u"』、『" + Q[u"僧祇"][2] + u"』，並定見證人之資格：『" + Q[u"僧祇"][3] + u"』。"
         u"根有以四句之頌總括：『" + Q[u"根有"][0] + u"』。"
         u"巴利則以雙詞分掌兩軸：『" + Q[u"巴利"][0] + u"』——raho 言其暗，paṭicchanne 言其覆。"
         u"六部六算：見聞、一眼、牆料、矩陣、四句、雙詞；**同一個坐處，六種查法**。"
         u"而僧祇那一句最冷：睡著的人、瘋的人、嬰兒，在律中俱等於不在場。")

# 新面之西文只可出巴利一欄（引文與譯詞），餘處不得夾拉丁（第 290 輪之教：亂碼由目視得，器不識）
_bare = re.sub(u"『[^』]*』", u"", BLOCK)
for _w in (u"raho", u"paṭicchanne"):
    _bare = _bare.replace(_w, u"")
_lat = sorted(set(re.findall(u"[A-Za-z]", _bare)))
assert not _lat, u"新面夾拉丁字母：%s" % _lat

lines = raw.split(NL)
hi = [i for i, l in enumerate(lines) if l.startswith(u"#### 案例六：同行的嫌疑與見證")]
assert len(hi) == 1, u"錨 %d" % len(hi)
i = hi[0]
assert lines[i - 1] == u"" and lines[i - 2] == u"---" and lines[i - 3] == u"", \
    u"案例六前之形不如其文：%r" % lines[i - 3:i]
lines[i - 3:i - 3] = [BLOCK, u""]
LOG.append(u"丙・第三面屏處（案例五末）")
raw = NL.join(lines)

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
bk = HP.bakpath(u"126")
io.open(bk, "wb").write(raw0.encode("utf-8"))
io.open(BOOK, "wb").write(raw.encode("utf-8"))
chk = io.open(BOOK, "rb").read().decode("utf-8")
assert chk == raw
print(u"已入冊｜備份 %s｜回讀全等" % os.path.relpath(bk, HP.ROOT))
