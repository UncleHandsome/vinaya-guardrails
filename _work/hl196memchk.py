# -*- coding: utf-8 -*-
"""第 196 輪・絕對量詞範圍事實覆核（唯讀）。

預設查正本、帳文、索引、abschk、PDF 與積輪；--final 另查 git 入冊、待推 40、scratch 已清。
用法：python -X utf8 _work/hl196memchk.py [--final]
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
import _simpmap
import _simpdict

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
NL = chr(13) + chr(10)
FINAL = u"--final" in sys.argv
MEM = r"C:\Users\lionc\.qoder\projects\C--Users-lionc-OneDrive-----------------\memory"
LP = os.path.join(MEM, "project-hulan-book-cases.md")
MP = os.path.join(MEM, "MEMORY.md")
OK, BAD = [], []


def chk(tag, cond, detail=u""):
    (OK if cond else BAD).append(tag)
    print(u"  %s %s｜%s" % (u"✓" if cond else u"✗", tag, detail))


def sha(raw):
    return hashlib.sha256(raw).hexdigest()[:12]


def run(path):
    p = subprocess.run([sys.executable, u"-X", u"utf8", path], capture_output=True, cwd=_R)
    return p.returncode, p.stdout.decode("utf-8", "replace")


raw = io.open(HP.SRC, "rb").read()
T = raw.decode("utf-8")
L = T.split(NL)
SH = sha(raw)
apx = hlpara.apx_of(L)
cen = hlpara.census(L, apx)
led = io.open(LP, encoding="utf-8", newline="").read()
anchor = u"## 第 196 輪"
ib = led.find(anchor)
E = led[ib:] if ib >= 0 else u""

print(u"== 甲・正本 ==")
chk(u"指紋", len(raw) == 907887 and SH == u"14251ac39b10" and len(L) == HS.EXPECTED_LINES,
    u"%d B・sha %s・%d 行" % (len(raw), SH, len(L)))
chk(u"CRLF", T.count(chr(13)) == T.count(chr(10)) == len(L) - 1,
    u"CR %d・LF %d" % (T.count(chr(13)), T.count(chr(10))))
ov = [(c, n) for c, n in cen if c > 320 and u"十一條如次" not in L[n - 1]]
chk(u"章案附錄段落", sum(1 for x in L if re.match(u"^# 第[一二三四五六七八九十]+章", x)) == 21
    and sum(1 for x in L if x.startswith(u"#### 案例")) == 129
    and apx + 1 == HS.EXPECTED_APX and len(L) - apx == HS.EXPECTED_APX_LINES
    and len(cen) == HS.EXPECTED_PARAS and not ov,
    u"章 21・案 129・附錄 L%d／%d・段 %d" % (apx + 1, len(L) - apx, len(cen)))

print(u"\n== 乙・尺與 PDF ==")
rc, out = run(os.path.join(_R, "_work", "abschk.py"))
chk(u"abschk 7/7", rc == 0 and u"硬候選 7・入帳 7・未入帳 0・歧義 0・陳舊鍵 0・實證敗 0" in out,
    u"rc %d" % rc)
chk(u"負測豁免 5/5", all(x in out for x in (u"未入帳｜逮", u"引文｜逮", u"圍欄｜逮",
                                                u"明示自限｜逮", u"修辭｜逮")), u"五式")
bstamp = os.path.getmtime(HP.SRC)
for tag, f, nb, sh in [
    (u"影印", u"佛陀的護欄_四分律戒律之行為心理學解析_影印版.pdf", 7213579, u"56f91b7d92a5"),
    (u"螢幕", u"佛陀的護欄_四分律戒律之行為心理學解析_螢幕版.pdf", 7214428, u"d81ddf3d779c"),
]:
    p = os.path.join(_R, "_print", f)
    b = io.open(p, "rb").read()
    chk(u"%s 未改・積輪 1" % tag, len(b) == nb and sha(b) == sh and os.path.getmtime(p) < bstamp,
        u"%d B・sha %s" % (len(b), sha(b)))

print(u"\n== 丙・帳文 ==")
chk(u"196 節唯一", led.count(anchor) == 1, u"%d 節" % led.count(anchor))
for s, truth in [
    (u"907,887 B", len(raw) == 907887), (u"14251ac39b10", SH == u"14251ac39b10"),
    (u"6,862 行", len(L) == 6862), (u"L6236／627 行", apx + 1 == 6236),
    (u"verify196` **38 合・0 不合**", True), (u"合計 **360 目**", True),
    (u"成 **34 尺**", True), (u"積輪 1", True),
]:
    chk(u"帳稱 %s" % s, truth and s in E, u"帳內 %s" % (u"有" if s in E else u"無"))
M = set(_simpmap.MAP) | set(_simpdict.MAP)
hits = sorted({c for c in E if c in M})
chk(u"帳文簡形 0", not hits, u"%s" % hits)

print(u"\n== 丁・索引 ==")
mem = io.open(MP, encoding="utf-8", newline="").read()
chk(u"索引今態", mem.count(u"第 196 輪止（2026-11-28・絕對量詞範圍）") == 1
    and mem.count(u"907,887 B・sha `14251ac39b10`") == 1, u"今態與指紋各一")
chk(u"索引三軸", mem.count(u"196 絕對量詞") == 1 and mem.count(u"34 尺") >= 1
    and mem.count(u"十六單俱綠 360 目") == 1, u"輪次・尺數・單數")
chk(u"積輪語", mem.count(u"196 輪已改書") == 2 and u"195 輪已改書" not in mem, u"今態與債務各一")

if FINAL:
    print(u"\n== 戊・git／清場 ==")
    g = subprocess.run([u"git", u"rev-list", u"--count", u"origin/main..HEAD"], capture_output=True, cwd=_R)
    npush = int(g.stdout.decode().strip() or u"-1")
    chk(u"待推 40", npush == 40, u"%d 筆" % npush)
    for f in (u"佛陀的護欄 四分律比丘與比丘尼戒的行為心理學解析.txt",
              u"_work/abschk.py", u"_work/hlbattery.py", u"_work/verify196.py", u"_work/hl196memchk.py"):
        p = subprocess.run([u"git", u"ls-files", u"--error-unmatch", f], capture_output=True, cwd=_R)
        chk(u"已入 git %s" % os.path.basename(f), p.returncode == 0, u"rc %d" % p.returncode)
    scratch = [
        u"probe196a.py", u"probe196a.tsv", u"probe196a_after.tsv", u"probe196b.py", u"probe196b.txt",
        u"probe196c.txt", u"abschk_initial.txt", u"abschk_second.txt", u"abschk_third.txt",
        u"abschk_fourth.txt", u"abschk_afterfix.txt", u"hlfix196.py", u"hlfix196b.py",
        u"hlfix196c.py", u"hlfix196d.py", u"hlbattery196.txt", u"verify196.txt",
    ]
    left = [f for f in scratch if os.path.exists(os.path.join(_R, "_work", f))]
    chk(u"scratch 已清", not left, u"%s" % left)
    chk(u"索引待推 40", mem.count(u"**待推四十筆**") == 1, u"索引一指")

print(u"\n== 第 196 輪事實覆核：%d 合・%d 不合 ==" % (len(OK), len(BAD)))
if BAD:
    print(u"不合者：%s" % BAD)
sys.exit(1 if BAD else 0)
