# -*- coding: utf-8 -*-
"""第 200 輪・正文條文全量一致性驗收（唯讀）。

管轄：31 枚粗體條文、73 組初制重制、新尺 ruleformchk、附錄同齡、全尺與 PDF 積輪。
負測由 ruleformchk 內建三植；本單另驗第4／5／6／17／22條之實際落點。
用法：python -X utf8 _work/verify200.py
"""
import hashlib
import io
import os
import re
import subprocess
import sys

_R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
for _p in (_R, os.path.join(_R, u"_work")):
    if _p not in sys.path:
        sys.path.insert(0, _p)
import hulan_path as HP
import hulan_shape as HS
import hlpara
import chongzhi as CZ

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
NL = chr(13) + chr(10)
raw = io.open(HP.SRC, u"rb").read()
T = raw.decode("utf-8")
L = T.split(NL)
OK, BAD = [], []


def chk(tag, cond, detail=u""):
    (OK if cond else BAD).append(tag)
    print(u"  %s %s｜%s" % (u"✓" if cond else u"✗", tag, detail))


def run(name):
    p = subprocess.run([sys.executable, u"-X", u"utf8", os.path.join(_R, u"_work", name + u".py")],
                       capture_output=True, cwd=_R)
    return p.returncode, p.stdout.decode("utf-8", "replace")


print(u"== 甲・形制與條文尺 ==")
apx = hlpara.apx_of(L)
cen = hlpara.census(L, apx)
ov = [(c, n) for c, n in cen if c > 320 and u"十一條如次" not in L[n - 1]]
chk(u"形制", len(L) == HS.EXPECTED_LINES and apx + 1 == HS.EXPECTED_APX
    and len(L) - apx == HS.EXPECTED_APX_LINES and len(cen) == HS.EXPECTED_PARAS and not ov,
    u"%d 行・附錄 L%d／%d・段 %d" % (len(L), apx + 1, len(L) - apx, len(cen)))
rc, out = run(u"ruleformchk")
chk(u"ruleformchk 36／36", rc == 0 and u"粗體句 36 枚" in out and u"病 0" in out
    and u"負測｜語料無據 逮・重制漏標 逮・其他律文 逮" in out, u"rc %d" % rc)

print(u"\n== 乙・重制抽取變體與去重 ==")
rows, acct = CZ.table()
keys = [(r[3], r[4]) for r in rows]
chk(u"重制全定位不重列", len(rows) >= 80 and acct[u"附錄定位中"] == len(rows)
    and len(keys) == len(set(keys)), u"%s" % acct)
for num, want in ((4, 1), (5, 1), (6, 2), (17, 1)):
    got = [r for r in rows if r[0] == u"比" and r[1] == u"三十捨墮" and r[2] == str(num)]
    chk(u"捨墮第%d條入表" % num, len(got) == want, u"%d 組" % len(got))
chk(u"兩種新開頭已入法源", u"與(?:諸)?比丘結戒" in io.open(os.path.join(_R, u"_work", u"chongzhi.py"), encoding="utf-8").read()
    and u"欲說戒者[，]?當如是說" in io.open(os.path.join(_R, u"_work", u"chongzhi.py"), encoding="utf-8").read(),
    u"與比丘結戒／欲說戒者當如是說")

print(u"\n== 丙・正文五條落點 ==")
start7 = next(i for i, s in enumerate(L) if s.startswith(u"# 第七章"))
end7 = next(i for i in range(start7 + 1, len(L)) if L[i].startswith(u"# 第八章"))
for num, initial, revised in [
    (4, u"若比丘從比丘尼取衣者", u"若比丘從非親里比丘尼取衣者"),
    (5, u"若比丘令比丘尼浣故衣", u"若比丘令非親里比丘尼浣故衣"),
    (6, u"若比丘從居士索衣者", u"若比丘從非親里居士、若居士婦乞衣，除餘時"),
    (17, u"若比丘使比丘尼浣染擘羊毛者", u"若比丘使非親里比丘尼浣染擘羊毛者"),
]:
    i = next(i for i in range(start7, end7) if L[i].startswith(u"> **【第%d條 條文】" % num))
    chk(u"第%d條初制＋重制" % num, initial in L[i] and revised in L[i + 1]
        and u"重制戒文" in L[i + 1], u"L%d／L%d" % (i + 1, i + 2))
i22 = next(i for i in range(start7, end7) if L[i].startswith(u"> **【第22條 條文】"))
chk(u"第22條只錄初制", u"彼比丘應往僧中捨" not in L[i22]
    and u"若比丘畜鉢減五綴不漏" in L[i22], u"L%d" % (i22 + 1))

print(u"\n== 丁・附錄、舊輪與全尺 ==")
rc, out = run(u"apxchk")
chk(u"apxchk 同齡", rc == 0 and u"書對器：合" in out and u"檔對器：同齡" in out, u"rc %d" % rc)
rc, out = run(u"verify199")
chk(u"verify199 仍綠", rc == 0 and u"23 合・0 不合" in out, u"rc %d" % rc)
rc, out = run(u"hlbattery")
m = re.search(u"不合格 \\[([^\\]]*)\\]", out)
reds = sorted(x.strip().strip(u"'\"") for x in m.group(1).split(u",")) if m else []
chk(u"37 尺紅唯二", rc == 1 and u"37 尺" in out and reds == [u"hlgrid", u"srccchk"], u"%s" % reds)
for tag, f, nb, sh in [
    (u"影印", u"佛陀的護欄_四分律戒律之行為心理學解析_影印版.pdf", 7213579, u"56f91b7d92a5"),
    (u"螢幕", u"佛陀的護欄_四分律戒律之行為心理學解析_螢幕版.pdf", 7214428, u"d81ddf3d779c"),
]:
    data = io.open(os.path.join(_R, u"_print", f), u"rb").read()
    chk(u"%s PDF 積輪 1" % tag, len(data) == nb and hashlib.sha256(data).hexdigest().startswith(sh),
        u"%d B・sha %s" % (len(data), hashlib.sha256(data).hexdigest()[:12]))

print(u"\n== 第 200 輪條文一致性：%d 合・%d 不合 ==" % (len(OK), len(BAD)))
if BAD:
    print(u"不合者：%s" % BAD)
print(u"指紋｜%d B・sha %s" % (len(raw), hashlib.sha256(raw).hexdigest()))
sys.exit(1 if BAD else 0)
