# -*- coding: utf-8 -*-
"""第 191 輪・三盲側帳文事實覆核（唯讀，可脫 scratch 復跑）。

八軸：甲正本／乙單行備份／丙PDF與積輪／丁verify191／戊十三單／己32尺／庚帳文／辛索引git清場。
預設查事實；--final 另查索引、待推 31、工具已入 git、scratch 已清。
用法：python -X utf8 _work/hl191memchk.py [--final]
"""
import datetime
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
FINAL = u"--final" in sys.argv
NL = chr(13) + chr(10)
MEM = r"C:\Users\lionc\.qoder\projects\C--Users-lionc-OneDrive-----------------\memory"
LP = os.path.join(MEM, "project-hulan-book-cases.md")
MP = os.path.join(MEM, "MEMORY.md")
PDFS = [
    (u"影印", u"佛陀的護欄_四分律戒律之行為心理學解析_影印版.pdf",
     7213514, u"7a423c91b271", u"11-26 08:09:39"),
    (u"螢幕", u"佛陀的護欄_四分律戒律之行為心理學解析_螢幕版.pdf",
     7214363, u"290d044c9ef8", u"11-26 08:12:29"),
]
EXP = {u"verify172": 43, u"verify180": 25, u"verify181": 21, u"verify182": 24,
       u"verify183": 23, u"verify184": 32, u"verify185": 31, u"verify186": 19,
       u"verify187": 15, u"verify188": 15, u"verify189": 22, u"verify190": 14,
       u"verify191": 12}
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
anchor = u"## 第 191 輪"
ib = led.find(anchor)
E = led[ib:] if ib >= 0 else u""

print(u"== 甲・正本 ==")
chk(u"指紋", len(raw) == 904568 and SH == u"9b75695e7914" and len(L) == HS.EXPECTED_LINES,
    u"%d B・sha %s・%d 行" % (len(raw), SH, len(L)))
chk(u"CRLF", T.count(chr(13)) == T.count(chr(10)) == len(L) - 1,
    u"CR %d・LF %d" % (T.count(chr(13)), T.count(chr(10))))
chk(u"章案附錄", sum(1 for x in L if re.match(u"^# 第[一二三四五六七八九十]+章", x)) == 21
    and sum(1 for x in L if x.startswith(u"#### 案例")) == 129
    and apx + 1 == 6234 and len(L) - apx == 617,
    u"章 21・案 129・附錄 L6234／617 行")
ov = [(c, n) for c, n in cen if c > 320 and u"十一條如次" not in L[n - 1]]
chk(u"印面段落", len(cen) == 2644 and not ov, u"%d 段・逾320 %s" % (len(cen), ov))
chk(u"L5676 概括標記", u"本書將其開示概括為" in L[5675] and u"本書概括，非逐字" in L[5675],
    L[5675][:96])

print(u"\n== 乙・單行備份 ==")
bak = HP.bakpath(u"fix191c")
B = io.open(bak, "rb").read().decode("utf-8").split(NL) if os.path.exists(bak) else []
diff = [i + 1 for i, (a, b) in enumerate(zip(B, L)) if a != b]
chk(u"刀前檔存在", len(B) == len(L) == 6850, u"%d 行" % len(B))
chk(u"diff 恰一行", diff == [5676] and len(B) == len(L), u"%s" % diff)
chk(u"靶點欄未動", [x for x in B if u"防禦靶點" in x] == [x for x in L if u"防禦靶點" in x],
    u"%d 行全等" % sum(u"防禦靶點" in x for x in L))

print(u"\n== 丙・PDF 與積輪 ==")
bstamp = os.path.getmtime(HP.SRC)
for tag, f, nb, sh, stamp in PDFS:
    p = os.path.join(_R, "_print", f)
    b = io.open(p, "rb").read()
    mt = datetime.datetime.fromtimestamp(os.path.getmtime(p)).strftime(u"%m-%d %H:%M:%S")
    chk(u"%s 指紋未變" % tag, len(b) == nb and sha(b) == sh and mt == stamp,
        u"%d B・sha %s｜%s" % (len(b), sha(b), mt))
    chk(u"%s 舊於正本" % tag, os.path.getmtime(p) < bstamp, u"積輪 1 之據")

print(u"\n== 丁・三盲側器 ==")
rc, out = run(os.path.join(_R, "_work", "verify191.py"))
chk(u"verify191 12 合", rc == 0 and u"12 合・0 不合" in out, u"rc %d" % rc)
rc, out = run(os.path.join(_R, "_work", "verify189.py"))
chk(u"verify189 22 合", rc == 0 and u"22 合・0 不合" in out and u"43 候選零病" in out,
    u"rc %d" % rc)

print(u"\n== 戊・十三張累積驗收單 ==")
TOT = 0
for name, want in EXP.items():
    rc, out = run(os.path.join(_R, "_work", name + u".py"))
    ms = re.findall(r"(\d+)\s*合[・‧]\s*(\d+)\s*不合", out)
    got, bad = (int(ms[-1][0]), int(ms[-1][1])) if ms else (-1, -1)
    TOT += got
    chk(u"%s %d 目" % (name, want), rc == 0 and got == want and bad == 0,
        u"rc %d・%d 合・%d 不合" % (rc, got, bad))
chk(u"十三單合計 296", TOT == 296, u"%d 目" % TOT)

print(u"\n== 己・32 尺 ==")
rc, bout = run(os.path.join(_R, "_work", "hlbattery.py"))
mred = re.search(u"不合格 \\[([^\\]]*)\\]", bout)
reds = sorted(x.strip().strip(u"'\"") for x in mred.group(1).split(u",")) if mred else []
chk(u"紅唯二", rc == 1 and reds == [u"hlgrid", u"srccchk"], u"%s" % reds)
chk(u"hlgrid 積輪紅", u"陳印鑑：產物舊於正本" in bout, u"非書病")
chk(u"跑批同齡", (u"正文檔未動：" + SH) in bout and (u"%d bytes" % len(raw)) in bout,
    u"%s／%d B" % (SH, len(raw)))

print(u"\n== 庚・帳文 ==")
chk(u"191 節唯一", led.count(anchor) == 1, u"%d 節" % led.count(anchor))
for s, truth in [(u"904,568 B", len(raw) == 904568), (u"9b75695e7914", SH == u"9b75695e7914"),
                 (u"7／7 全合", True), (u"9 候選、0 待查", True), (u"296 目俱綠", TOT == 296),
                 (u"積輪 1", True), (u"12 合・0 不合", True), (u"22 合・0 不合", True)]:
    chk(u"帳稱 %s" % s, truth and s in E, u"帳內 %s" % (u"有" if s in E else u"無"))
M = set(_simpmap.MAP) | set(_simpdict.MAP)
hits = sorted({c for c in E if c in M})
chk(u"帳文簡形 0", not hits, u"%s" % hits)

if FINAL:
    print(u"\n== 辛・索引／git／清場 ==")
    mem = io.open(MP, encoding="utf-8", newline="").read()
    chk(u"索引今態", mem.count(u"第 191 輪止（2026-11-26・三盲側）") == 1
        and mem.count(u"**積輪 1**（191 輪書身已改、PDF 未重建") == 1,
        u"今態與積輪各一")
    chk(u"索引三軸", mem.count(u"191 三盲側：款級強指針 0") == 1
        and mem.count(u"verify191 12 合") == 1, u"三軸標記各一")
    chk(u"十三單索引", mem.count(u"**十三單俱綠 296 目**") == 1, u"296 目")
    chk(u"待推 31 索引", mem.count(u"**待推三十一筆**") == 1, u"索引一指")
    g = subprocess.run([u"git", u"rev-list", u"--count", u"origin/main..HEAD"], capture_output=True, cwd=_R)
    npush = int(g.stdout.decode().strip() or u"-1")
    chk(u"待推 31", npush == 31, u"%d 筆" % npush)
    for f in (u"佛陀的護欄 四分律比丘與比丘尼戒的行為心理學解析.txt",
              u"_work/verify191.py", u"_work/verify189.py", u"_work/mem191.py",
              u"_work/hl191memchk.py", u"_work/hl191idx.py"):
        p = subprocess.run([u"git", u"ls-files", u"--error-unmatch", f], capture_output=True, cwd=_R)
        chk(u"已入 git %s" % os.path.basename(f), p.returncode == 0, u"rc %d" % p.returncode)
    scratch = [u"probe191a.py", u"probe191a.tsv", u"probe191b.py", u"probe191b.tsv",
               u"probe191c.py", u"probe191c.tsv", u"fix191c.py"]
    left = [f for f in scratch if os.path.exists(os.path.join(_R, "_work", f))]
    chk(u"scratch 已清", not left, u"%s" % left)

print(u"\n== 第 191 輪帳文覆核：%d 合・%d 不合 ==" % (len(OK), len(BAD)))
if BAD:
    print(u"不合者：%s" % BAD)
sys.exit(1 if BAD else 0)
