# -*- coding: utf-8 -*-
"""第 196 輪・絕對量詞範圍累積驗收（唯讀）。

管轄：正本形制、本輪新句／舊句、七項原文實證、abschk、十五張舊單、34 尺、PDF 積輪。
負測皆在記憶體副本；不寫正本、不重建 PDF。
用法：python -X utf8 _work/verify196.py
"""
import hashlib
import io
import os
import re
import subprocess
import sys

_R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
for _p in (_R, os.path.join(_R, "_work")):
    if _p not in sys.path:
        sys.path.insert(0, _p)
import hulan_path as HP
import hulan_shape as HS
import hlpara
import canonseg
import corpslice
import _tk

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
NL = chr(13) + chr(10)
raw = io.open(HP.SRC, "rb").read()
T = raw.decode("utf-8")
L = T.split(NL)
SH = hashlib.sha256(raw).hexdigest()
V = _tk.VINAYA
OK, BAD = [], []


def chk(tag, cond, detail=u""):
    (OK if cond else BAD).append(tag)
    print(u"  %s %s｜%s" % (u"✓" if cond else u"✗", tag, detail))


def run(name):
    p = subprocess.run([sys.executable, u"-X", u"utf8", os.path.join(_R, "_work", name + u".py")],
                       capture_output=True, cwd=_R)
    return p.returncode, p.stdout.decode("utf-8", "replace"), p.stderr.decode("utf-8", "replace")


def issues(text):
    out = []
    required = [
        u"四波羅夷的戒文與釋文中", u"比丘犯僧殘者，無論有無隱匿",
        u"比丘尼犯僧殘者，則須在二部僧中行半月摩那埵", u"尼三十捨墮法的三十條戒文則無羊毛一項",
        u"第十九條以下另有八處", u"除僧羯磨外，五衣中任何一件", u"就第87條與第133條而言",
        u"並非一切處分皆先三諫", u"初制諸戒常先記犯事因緣", u"此完整形凡二百九十六見，另有二十四處",
        u"比丘若知情而將已許僧物自求入己", u"不應在人不在現前時作呵責", u"三條升格、一條不設",
        u"比丘尼若詣官與人爭訟曲直", u"若有人教言「莫還」，犯突吉羅", u"比丘先與比丘衣",
        u"比丘知而妄語", u"比丘若知沙彌因惡見不捨", u"比丘若自手掘地或教人掘地",
        u"佛聽諸比丘詣羅閱城",
    ]
    for q in required:
        if q not in text:
            out.append(u"缺：" + q[:28])
    forbidden = [
        u"律文中從頭到尾，四條重戒", u"所有犯僧殘者必須", u"全數被乾淨俐落地刪除",
        u"在律中一律照比丘端而行，尼端不必重述", u"凡以言語責人者，律皆先問", u"律中凡處分皆有",
        u"每一條戒的開頭都是一個事故現場", u"每一條結戒前，佛陀都先說同一句話", u"任何人只要知情",
        u"嚴禁任何人在當事人缺席", u"全數改判", u"剝奪一切職權", u"凡向世俗官府告發他人者",
        u"任何人敢教言「莫還」", u"凡先已將衣服贈予他人", u"一個字都不能出口",
        u"凡收容、誘引被擯除之邪見沙彌者", u"凡故意破壞原生地面者", u"諸方比丘全部奔赴王舍城",
    ]
    for q in forbidden:
        if q in text:
            out.append(u"仍有：" + q)
    return out


print(u"== 甲・正本形制 ==")
chk(u"指紋", len(raw) == 907887 and SH == u"14251ac39b108579be24f29579a66df04492779b0985ffe52e5a6a0e6129c086",
    u"%d B・sha %s" % (len(raw), SH[:12]))
chk(u"CRLF", T.count(chr(13)) == T.count(chr(10)) == len(L) - 1,
    u"CR %d・LF %d" % (T.count(chr(13)), T.count(chr(10))))
apx = hlpara.apx_of(L)
cen = hlpara.census(L, apx)
over = [(c, n) for c, n in cen if c > 320 and u"十一條如次" not in L[n - 1]]
chk(u"章案附錄段落", len(L) == HS.EXPECTED_LINES and apx + 1 == HS.EXPECTED_APX
    and len(L) - apx == HS.EXPECTED_APX_LINES and len(cen) == HS.EXPECTED_PARAS and not over,
    u"章 %d・案 %d・附錄 L%d／%d・段 %d・超長 %d" % (
        sum(1 for x in L if re.match(u"^# 第[一二三四五六七八九十]+章", x)),
        sum(1 for x in L if x.startswith(u"#### 案例")), apx + 1, len(L) - apx, len(cen), len(over)))

print(u"\n== 乙・本輪字句閉合 ==")
probs = issues(T)
chk(u"新句俱在・舊句除淨", not probs, u"%s" % probs)
five = corpslice.Q(u"若比丘尼衣已竟迦絺那衣已捨五衣中若離一一衣異處宿經一夜除僧羯磨尼薩耆波逸提", tail=True)
chk(u"五衣引文含例外且逐字", five in T, five)

print(u"\n== 丙・原文實證 ==")
initial = [m.start() for m in re.finditer(re.escape(_tk.norm(u"最初犯戒")), V)]
ten_ok = sum(_tk.norm(u"集十句義") in V[p:p + 120] for p in initial)
chk(u"十句義 320/320", len(initial) == 320 and ten_ok == 320, u"%d/%d" % (ten_ok, len(initial)))
chk(u"固定開場 296＋24", V.count(_tk.norm(u"多種有漏處最初犯戒")) == 296
    and V.count(_tk.norm(u"乃至最初犯戒")) == 24, u"296＋24")
a = V.find(_tk.norm(u"四波羅夷法"))
b = V.find(_tk.norm(u"十三僧殘法"), a)
zero4 = [V[a:b].count(_tk.norm(q)) for q in (u"懺悔", u"復位", u"原諒")]
chk(u"四波羅夷無治罰欄", 0 < a < b and zero4 == [0, 0, 0], u"界 %d–%d・%s" % (a, b, zero4))
chk(u"六夜與半月分流", V.count(_tk.norm(u"六夜摩那埵")) > 0
    and V.count(_tk.norm(u"應在二部僧中半月行摩那埵")) == 1, u"六夜 %d・半月 1" % V.count(_tk.norm(u"六夜摩那埵")))
_a, _b, nun = canonseg.window(u"尼三十捨墮之篇")
first18 = canonseg.rules(u"尼三十捨墮之篇", 18)
surrender18 = sum(_tk.norm(u"捨與僧") in _tk.norm(ch) for _k, _core, ch in first18)
chk(u"羊毛與捨罪分段", nun.count(_tk.norm(u"羊毛")) == 0
    and nun.count(_tk.norm(u"應捨與僧")) == 8 and surrender18 == 0,
    u"尼羊毛 0・應捨 8・前18捨罪 %d" % surrender18)
chk(u"七日藥全捨", V.count(_tk.norm(u"七日中所得藥盡")) == 1
    and V.count(_tk.norm(u"此尼薩耆當捨與僧")) > 0, u"盡藥 1・捨僧 %d" % V.count(_tk.norm(u"此尼薩耆當捨與僧")))
a = V.find(_tk.norm(u"有五法不應授人大戒"))
b = V.find(_tk.norm(u"若比丘調順無畏堪能語言"), a)
chk(u"收徒 21 組", 0 < a < b and V[a:b].count(_tk.norm(u"有五法不應授人大戒")) == 21
    and V[a:b].count(_tk.norm(u"有五法應授人大戒")) == 21, u"21／21")
a = V.find(_tk.norm(u"教授者八不可違法何等八"))
b = V.find(_tk.norm(u"於說戒時上座當問比丘尼眾遣何人來耶"), a)
chk(u"八敬閉句 8/8", 0 < a < b and V[a:b].count(_tk.norm(u"此法應尊重恭敬讚歎盡形壽不應違")) == 8,
    u"閉句 %d" % V[a:b].count(_tk.norm(u"此法應尊重恭敬讚歎盡形壽不應違")))

print(u"\n== 丁・abschk 與負測 ==")
rc, out, err = run(u"abschk")
chk(u"abschk 綠", rc == 0 and u"硬候選 7・入帳 7・未入帳 0・歧義 0・陳舊鍵 0・實證敗 0" in out,
    u"rc %d" % rc)
chk(u"負測／豁免 5/5", u"未入帳｜逮" in out and u"引文｜逮" in out and u"圍欄｜逮" in out
    and u"明示自限｜逮" in out and u"修辭｜逮" in out, u"五式俱逮")
bad = T.replace(u"比丘犯僧殘者，無論有無隱匿", u"所有犯僧殘者", 1)
chk(u"舊總稱復活紅", any(u"缺：比丘犯僧殘者" in x for x in issues(bad)), u"記憶體副本")
bad = T.replace(u"除僧羯磨外，五衣中任何一件", u"五衣中任何一件", 1)
chk(u"例外刪除紅", any(u"缺：除僧羯磨外" in x for x in issues(bad)), u"記憶體副本")

print(u"\n== 戊・十五張累積驗收單 ==")
EXP = {u"verify172": 43, u"verify180": 25, u"verify181": 21, u"verify182": 24,
       u"verify183": 23, u"verify184": 32, u"verify185": 31, u"verify186": 19,
       u"verify187": 15, u"verify188": 15, u"verify189": 21, u"verify190": 14,
       u"verify191": 12, u"verify192": 16, u"verify193": 11}
TOT = 0
for name, want in EXP.items():
    rc, out, err = run(name)
    ms = re.findall(r"(\d+)\s*合[・‧]\s*(\d+)\s*不合", out)
    got, badn = (int(ms[-1][0]), int(ms[-1][1])) if ms else (-1, -1)
    TOT += got
    chk(u"%s %d 目" % (name, want), rc == 0 and got == want and badn == 0,
        u"rc %d・%d 合・%d 不合" % (rc, got, badn))
chk(u"十五單合計 322", TOT == 322, u"%d 目" % TOT)

print(u"\n== 己・34 尺與 PDF 積輪 ==")
rc, bout, berr = run(u"hlbattery")
mred = re.search(u"不合格 \\[([^\\]]*)\\]", bout)
reds = sorted(x.strip().strip(u"'\"") for x in mred.group(1).split(u",")) if mred else []
chk(u"34 尺紅唯二", rc == 1 and reds == [u"hlgrid", u"srccchk"], u"%s" % reds)
chk(u"hlgrid 積輪紅", u"陳印鑑：產物舊於正本" in bout, u"非書病")
chk(u"跑批同齡", (u"正文檔未動：" + SH[:16]) in bout and (u"%d bytes" % len(raw)) in bout,
    u"%s／%d B" % (SH[:12], len(raw)))
bstamp = os.path.getmtime(HP.SRC)
for tag, f, nb, sh in [
    (u"影印", u"佛陀的護欄_四分律戒律之行為心理學解析_影印版.pdf", 7213579, u"56f91b7d92a5"),
    (u"螢幕", u"佛陀的護欄_四分律戒律之行為心理學解析_螢幕版.pdf", 7214428, u"d81ddf3d779c"),
]:
    p = os.path.join(_R, "_print", f)
    data = io.open(p, "rb").read()
    chk(u"%s 未改・積輪 1" % tag, len(data) == nb and hashlib.sha256(data).hexdigest().startswith(sh)
        and os.path.getmtime(p) < bstamp, u"%d B・sha %s" % (len(data), hashlib.sha256(data).hexdigest()[:12]))

print(u"\n== 第 196 輪累積驗收：%d 合・%d 不合 ==" % (len(OK), len(BAD)))
if BAD:
    print(u"不合者：%s" % BAD)
sys.exit(1 if BAD else 0)
