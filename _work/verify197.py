# -*- coding: utf-8 -*-
"""第 197 輪・優先與獨占宣稱累積驗收（唯讀）。

管轄：正本形制、本輪新句／舊句、三度修訂與唯一但書、priochk、十六張舊單、35 尺、PDF 積輪。
負測皆在記憶體副本；不寫正本、不重建 PDF。
用法：python -X utf8 _work/verify197.py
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
        u"女性法治自治體的制度範式", u"第一次只寫「犯不淨行行婬欲法」", u"他們盤算的不只是教義，更是供給", u"律中已見的互刷結構",
        u"就本案所涉的場合而言", u"四波羅夷中唯一一處佛陀親手補的縫", u"僧伽陷入一場大分裂",
        u"律中少見的**催告演算法**", u"律藏中少見的", u"酒精進入人體後，會抑制",
        u"這樁冤案爆發的直接根源", u"律中已見的「官方道歉特使機制」",
        u"律中已見的「公共衛生與客宿標準作業程序（SOP）」", u"佛教制度中的**女性自治法治共同體**",
        u"這使女性得以在佛教制度中合法地", u"可見度（Visibility）是清白的關鍵擔保",
        u"本案的防線不在定力", u"其核心社會價值", u"一種關鍵解法", u"當代「欲望大爆炸」時代",
        u"「拒絕缺席審判」的正當法律程序", u"佛陀將這座道場界定為", u"它是一套以最高法律形式",
        u"以神足通著稱的蓮華色比丘尼", u"佛陀為全人類女性親手奠基的「完全獨立",
        u"以頭陀行著稱的大迦葉尊者", u"舉行了七葉窟五百結集",
    ]
    for q in required:
        if q not in text:
            out.append(u"缺：" + q[:30])
    forbidden = [
        u"文獻所見最早的女性法治自治體", u"他們最先算的不是教義", u"最早的互刷結構",
        u"僧團唯一允許的自陳", u"斷頭門上唯一一處", u"成立以來的第一次大分裂",
        u"人類法制史上絕無僅有", u"律藏中絕無僅有", u"首先麻醉癱瘓", u"爆發的唯一根源",
        u"律中所見最早的官方道歉特使機制", u"律中所見最早的公共衛生與客宿標準作業程序",
        u"佛教史上最早的女性獨立自治法治共同體", u"這在佛教的制度內是第一次",
        u"清白的唯一擔保", u"唯一的防線不是她的定力", u"其唯一的社會價值", u"故唯一解法",
        u"人類歷史上前所未有的欲望大爆炸", u"僧團史上第一套", u"第一座道場",
        u"人類文明史上，第一套", u"神足通第一", u"親手奠基的第一個", u"頭陀第一",
        u"佛教歷史上第一次神聖的經典與律藏結集",
    ]
    for q in forbidden:
        if q in text:
            out.append(u"仍有：" + q)
    return out


print(u"== 甲・正本形制 ==")
chk(u"指紋", len(raw) == 907677 and SH == u"bea28cdc4bd58e7fff791234960b3dc5a026330c844a0aa195def36224dd3d64",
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
chk(u"標題兩處同步", T.count(u"女性法治自治體的制度範式") == 2, u"目錄＋正文")

print(u"\n== 丙・原文實證 ==")
seq = [u"若比丘犯不淨行行婬欲法", u"若比丘共比丘同戒若不捨戒",
       u"若比丘共比丘同戒若不還戒", u"乃至共畜生"]
pos = [V.find(_tk.norm(q)) for q in seq]
chk(u"三度修訂序列", all(p >= 0 for p in pos) and pos == sorted(pos) and len(set(pos)) == 4,
    u"%s" % pos)
a = V.find(_tk.norm(u"四波羅夷法"))
b = V.find(_tk.norm(u"十三僧殘法"), a)
chk(u"四波羅夷唯一增上慢但書", 0 < a < b and V[a:b].count(_tk.norm(u"除增上慢")) == 1,
    u"界 %d–%d・除增上慢 %d" % (a, b, V[a:b].count(_tk.norm(u"除增上慢"))))

print(u"\n== 丁・priochk 與負測 ==")
rc, out, err = run(u"priochk")
chk(u"priochk 綠", rc == 0 and u"硬候選 2・入帳 2・未入帳 0・歧義 0・陳舊鍵 0・實證敗 0" in out,
    u"rc %d" % rc)
chk(u"負測／豁免 7/7", all(x in out for x in (u"未入帳｜逮", u"引文｜逮", u"圍欄｜逮",
    u"結構序次｜逮", u"敘事｜逮", u"明示自限｜逮", u"外部優先｜逮")), u"七式俱逮")
bad = T.replace(u"四波羅夷中唯一一處佛陀親手補的縫", u"斷頭門上唯一一處佛陀親手補的縫", 1)
chk(u"舊獨占復活紅", any(u"缺：四波羅夷中唯一一處" in x or u"仍有：斷頭門上唯一一處" in x for x in issues(bad)),
    u"記憶體副本")
bad = T.replace(u"第一次只寫「犯不淨行行婬欲法」", u"最早只寫「犯不淨行行婬欲法」", 1)
chk(u"序列首句改寫紅", any(u"缺：第一次只寫" in x for x in issues(bad)),
    u"記憶體副本")

print(u"\n== 戊・十六張累積驗收單 ==")
EXP = {u"verify172": 43, u"verify180": 25, u"verify181": 21, u"verify182": 24,
       u"verify183": 23, u"verify184": 32, u"verify185": 31, u"verify186": 19,
       u"verify187": 15, u"verify188": 15, u"verify189": 21, u"verify190": 14,
       u"verify191": 12, u"verify192": 16, u"verify193": 11, u"verify196": 38}
TOT = 0
for name, want in EXP.items():
    rc, out, err = run(name)
    ms = re.findall(r"(\d+)\s*合[・‧]\s*(\d+)\s*不合", out)
    got, badn = (int(ms[-1][0]), int(ms[-1][1])) if ms else (-1, -1)
    TOT += got
    chk(u"%s %d 目" % (name, want), rc == 0 and got == want and badn == 0,
        u"rc %d・%d 合・%d 不合" % (rc, got, badn))
chk(u"十六單合計 360", TOT == 360, u"%d 目" % TOT)

print(u"\n== 己・35 尺與 PDF 積輪 ==")
rc, bout, berr = run(u"hlbattery")
mred = re.search(u"不合格 \\[([^\\]]*)\\]", bout)
reds = sorted(x.strip().strip(u"'\"") for x in mred.group(1).split(u",")) if mred else []
chk(u"35 尺紅唯二", rc == 1 and reds == [u"hlgrid", u"srccchk"], u"%s" % reds)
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

print(u"\n== 第 197 輪累積驗收：%d 合・%d 不合 ==" % (len(OK), len(BAD)))
if BAD:
    print(u"不合者：%s" % BAD)
sys.exit(1 if BAD else 0)
