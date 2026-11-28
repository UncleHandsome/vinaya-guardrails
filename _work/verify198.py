# -*- coding: utf-8 -*-
"""第 198 輪・比率、倍數與單位換算累積驗收（唯讀）。

管轄：正本形制、本輪新句／舊句、五項原文實證、ratiochk、十七張舊單、36 尺、PDF 積輪。
負測皆在記憶體副本；不寫正本、不重建 PDF。
用法：python -X utf8 _work/verify198.py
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
        u"三由旬（古印度路程單位，本書不換算現代距離）", u"五六由旬（古印度路程單位）",
        u"離衣六夜", u"限定六夜必須回防", u"半月摩那埵", u"遠高於男性",
        u"人類的視覺誘惑往往比語言更為迅速", u"第三方的監督信號便再弱一分",
        u"情感反撲的烈度會更猛烈地爆發", u"早已遠遠超越古代舍衛城與王舍城",
    ]
    for q in required:
        if q not in text:
            out.append(u"缺：" + q[:30])
    forbidden = [
        u"三由旬（約三日行程路距）", u"離衣六天", u"限定六天必須回防", u"半月摩那埵（十五日）",
        u"十倍於男性", u"快上一千倍", u"衰減一倍", u"以十倍爆發", u"百倍以上", u"五六由旬（數百里）",
    ]
    for q in forbidden:
        if q in text:
            out.append(u"仍有：" + q)
    return out


print(u"== 甲・正本形制 ==")
chk(u"指紋", len(raw) == 907680 and SH == u"80d69abe523a9f5f0b2b6c4a481b0b8a05fd3051aff677e5c0ee0a5b019e19e1",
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
chk(u"三處男性倍數同改", T.count(u"遠高於男性") == 3 and u"十倍於男性" not in T, u"3／0")

print(u"\n== 丙・原文實證 ==")
for q, want in [(u"三由旬", 13), (u"五六由旬", 4), (u"離衣宿乃至六夜", 1),
                (u"應在二部僧中半月行摩那埵", 1), (u"若有好惡當相參分", 1)]:
    got = V.count(_tk.norm(q))
    chk(u"律文 %s" % q, got == want, u"%d 見（宜 %d）" % (got, want))

print(u"\n== 丁・ratiochk 與負測 ==")
rc, out, err = run(u"ratiochk")
chk(u"ratiochk 綠", rc == 0 and u"硬候選 7・入帳 7・未入帳 0・歧義 0・陳舊鍵 0・實證敗 0" in out,
    u"rc %d" % rc)
chk(u"負測／豁免 7/7", all(x in out for x in (u"未入帳倍數｜逮", u"明確換算｜逮", u"引文｜逮",
    u"圍欄｜逮", u"百分比修辭｜逮", u"法律術語｜逮", u"結構序次｜逮")), u"七式俱逮")
bad = T.replace(u"遠高於男性", u"十倍於男性", 1)
chk(u"舊倍數復活紅", any(u"缺：遠高於男性" in x or u"仍有：十倍於男性" in x for x in issues(bad)),
    u"記憶體副本")
bad = T.replace(u"離衣六夜", u"離衣六天", 1)
chk(u"晝夜單位回退紅", any(u"缺：離衣六夜" in x or u"仍有：離衣六天" in x for x in issues(bad)),
    u"記憶體副本")

print(u"\n== 戊・十七張累積驗收單 ==")
EXP = {u"verify172": 43, u"verify180": 25, u"verify181": 21, u"verify182": 24,
       u"verify183": 23, u"verify184": 32, u"verify185": 31, u"verify186": 19,
       u"verify187": 15, u"verify188": 15, u"verify189": 21, u"verify190": 14,
       u"verify191": 12, u"verify192": 16, u"verify193": 11, u"verify196": 38,
       u"verify197": 33}
TOT = 0
for name, want in EXP.items():
    rc, out, err = run(name)
    ms = re.findall(r"(\d+)\s*合[・‧]\s*(\d+)\s*不合", out)
    got, badn = (int(ms[-1][0]), int(ms[-1][1])) if ms else (-1, -1)
    TOT += got
    chk(u"%s %d 目" % (name, want), rc == 0 and got == want and badn == 0,
        u"rc %d・%d 合・%d 不合" % (rc, got, badn))
chk(u"十七單合計 393", TOT == 393, u"%d 目" % TOT)

print(u"\n== 己・36 尺與 PDF 積輪 ==")
rc, bout, berr = run(u"hlbattery")
mred = re.search(u"不合格 \\[([^\\]]*)\\]", bout)
reds = sorted(x.strip().strip(u"'\"") for x in mred.group(1).split(u",")) if mred else []
chk(u"36 尺紅唯二", rc == 1 and reds == [u"hlgrid", u"srccchk"], u"%s" % reds)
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

print(u"\n== 第 198 輪累積驗收：%d 合・%d 不合 ==" % (len(OK), len(BAD)))
if BAD:
    print(u"不合者：%s" % BAD)
sys.exit(1 if BAD else 0)
