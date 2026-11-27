# -*- coding: utf-8 -*-
"""第 193 輪補・印面重建事實覆核（唯讀，可脫 scratch 復跑）。

八軸：甲正本／乙舊備份／丙新PDF／丁七檢／戊獨立驗收／己32尺／庚十四單／辛帳文索引git。
預設查事實；--final 另查索引、待推 33、工具已入 git。
用法：python -X utf8 _work/hl193rebuildchk.py [--final]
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
import pymupdf

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
FINAL = u"--final" in sys.argv
NL = chr(13) + chr(10)
MEM = r"C:\Users\lionc\.qoder\projects\C--Users-lionc-OneDrive-----------------\memory"
LP = os.path.join(MEM, "project-hulan-book-cases.md")
MP = os.path.join(MEM, "MEMORY.md")
PDFS = [
    (u"影印", u"佛陀的護欄_四分律戒律之行為心理學解析_影印版.pdf",
     7213579, u"56f91b7d92a5", u"11-26 12:37:11"),
    (u"螢幕", u"佛陀的護欄_四分律戒律之行為心理學解析_螢幕版.pdf",
     7214428, u"d81ddf3d779c", u"11-26 12:38:34"),
]
OLDS = [
    (u"佛陀的護欄_四分律戒律之行為心理學解析_影印版.pdf", 7213514, u"7a423c91b271"),
    (u"佛陀的護欄_四分律戒律之行為心理學解析_螢幕版.pdf", 7214363, u"290d044c9ef8"),
]
EXP = {u"verify172": 43, u"verify180": 25, u"verify181": 21, u"verify182": 24,
       u"verify183": 23, u"verify184": 32, u"verify185": 31, u"verify186": 19,
       u"verify187": 15, u"verify188": 15, u"verify189": 22, u"verify190": 14,
       u"verify191": 12, u"verify192": 16}
OK, BAD = [], []


def chk(tag, cond, detail=u""):
    (OK if cond else BAD).append(tag)
    print(u"  %s %s｜%s" % (u"✓" if cond else u"✗", tag, detail))


def sha(raw):
    return hashlib.sha256(raw).hexdigest()[:12]


def run(path, args=()):
    p = subprocess.run([sys.executable, u"-X", u"utf8", path] + list(args), capture_output=True, cwd=_R)
    return p.returncode, p.stdout.decode("utf-8", "replace")


raw = io.open(HP.SRC, "rb").read()
T = raw.decode("utf-8")
L = T.split(NL)
SH = sha(raw)
apx = hlpara.apx_of(L)
cen = hlpara.census(L, apx)
led = io.open(LP, encoding="utf-8", newline="").read()
anchor = u"## 第 193 輪補・印面重建"
ib = led.find(anchor)
E = led[ib:] if ib >= 0 else u""

print(u"== 甲・正本 ==")
chk(u"指紋", len(raw) == 904568 and SH == u"9b75695e7914" and len(L) == HS.EXPECTED_LINES,
    u"%d B・sha %s・%d 行" % (len(raw), SH, len(L)))
chk(u"CRLF", T.count(chr(13)) == T.count(chr(10)) == len(L) - 1,
    u"CR %d・LF %d" % (T.count(chr(13)), T.count(chr(10))))
ov = [(c, n) for c, n in cen if c > 320 and u"十一條如次" not in L[n - 1]]
chk(u"章案附錄", sum(1 for x in L if re.match(u"^# 第[一二三四五六七八九十]+章", x)) == 21
    and sum(1 for x in L if x.startswith(u"#### 案例")) == 129
    and apx + 1 == 6234 and len(L) - apx == 617 and len(cen) == 2644 and not ov,
    u"章 21・案 129・附錄 617 行・段 2644")

print(u"\n== 乙・舊備份 ==")
bakdir = os.path.join(_R, "_archive", u"備份", u"護欄", u"PDF重建前_20261126_第2次")
for f, nb, sh in OLDS:
    p = os.path.join(bakdir, f)
    b = io.open(p, "rb").read() if os.path.exists(p) else b""
    chk(u"舊 %s" % f[-10:], len(b) == nb and sha(b) == sh, u"%d B・sha %s" % (len(b), sha(b)))

print(u"\n== 丙・新 PDF ==")
bstamp = os.path.getmtime(HP.SRC)
for tag, f, nb, sh, stamp in PDFS:
    p = os.path.join(_R, "_print", f)
    b = io.open(p, "rb").read()
    d = pymupdf.open(p)
    npage, ntoc = len(d), len(d.get_toc())
    fonts = {}
    for pg in d:
        for ft in pg.get_fonts(full=True):
            fonts[(ft[3], ft[1], ft[2])] = bool(d.extract_font(ft[0])[3])
    blank = [i + 1 for i, pg in enumerate(d) if len(pg.get_text().strip()) < 5]
    mt = datetime.datetime.fromtimestamp(os.path.getmtime(p)).strftime(u"%m-%d %H:%M:%S")
    d.close()
    chk(u"%s 指紋" % tag, len(b) == nb and sha(b) == sh and npage == 257 and ntoc == 408
        and mt == stamp and os.path.getmtime(p) > bstamp,
        u"%d B・sha %s｜%d 頁・%d 書籤｜%s" % (len(b), sha(b), npage, ntoc, mt))
    chk(u"%s 字型／空白" % tag, len(fonts) == 11 and all(fonts.values()) and not blank,
        u"字型 %d・全嵌 %s｜白頁 %s" % (len(fonts), all(fonts.values()), blank))

print(u"\n== 丁・七檢 ==")
for tag, f, _nb, _sh, _stamp in PDFS:
    rc, out = run(os.path.join(_R, "_print", "verify_hulan.py"), (os.path.join(_R, "_print", f),))
    chk(u"%s 七檢" % tag, rc == 0 and u"七檢俱中" in out, u"rc %d" % rc)

print(u"\n== 戊・獨立驗收 ==")
rc, out = run(os.path.join(_R, "_work", "pdfaccept190.py"))
chk(u"PDF 三軸 6 合", rc == 0 and u"PDF 獨立驗收：6 合・0 不合" in out, u"rc %d" % rc)

print(u"\n== 己・32 尺 ==")
rc, bout = run(os.path.join(_R, "_work", "hlbattery.py"))
mred = re.search(u"不合格 \\[([^\\]]*)\\]", bout)
reds = sorted(x.strip().strip(u"'\"") for x in mred.group(1).split(u",")) if mred else []
chk(u"紅唯 srccchk", rc == 1 and reds == [u"srccchk"], u"%s" % reds)
chk(u"hlgrid 綠", u"hlgrid" in bout and u"總判：綠" in bout, u"積輪 0")
chk(u"跑批同齡", (u"正文檔未動：" + SH) in bout and (u"%d bytes" % len(raw)) in bout,
    u"%s／%d B" % (SH, len(raw)))

print(u"\n== 庚・十四張驗收單 ==")
TOT = 0
for name, want in EXP.items():
    rc, out = run(os.path.join(_R, "_work", name + u".py"))
    ms = re.findall(r"(\d+)\s*合[・‧]\s*(\d+)\s*不合", out)
    got, bad = (int(ms[-1][0]), int(ms[-1][1])) if ms else (-1, -1)
    TOT += got
    chk(u"%s %d 目" % (name, want), rc == 0 and got == want and bad == 0,
        u"rc %d・%d 合・%d 不合" % (rc, got, bad))
chk(u"十四單合計 312", TOT == 312, u"%d 目" % TOT)

print(u"\n== 辛・帳文與積輪 ==")
chk(u"重建節唯一", led.count(anchor) == 1, u"%d 節" % led.count(anchor))
BUILDS, DATED = [], []
for m in re.finditer(u"^## 第 (\\d+) 輪(.*)$", led, re.M):
    n, rest = int(m.group(1)), m.group(2)
    if rest.startswith(u"補・印面重建"):
        BUILDS.append(n)
    elif rest.startswith(u"（2026-"):
        DATED.append(n)
built = max(BUILDS) if BUILDS else 0
JILEI = [n for n in DATED if n > built]
chk(u"積輪歸零", built == 193 and not JILEI, u"末次重建 %d｜其後 %s" % (built, JILEI))
for s, truth in [(u"7,213,579 B", True), (u"56f91b7d92a5", True),
                 (u"7,214,428 B", True), (u"d81ddf3d779c", True),
                 (u"257 頁", True), (u"408 書籤", True), (u"312 目俱綠", TOT == 312),
                 (u"積輪 0", not JILEI)]:
    chk(u"帳稱 %s" % s, truth and s in E, u"帳內 %s" % (u"有" if s in E else u"無"))
M = set(_simpmap.MAP) | set(_simpdict.MAP)
hits = sorted({c for c in E if c in M})
chk(u"帳文簡形 0", not hits, u"%s" % hits)

if FINAL:
    print(u"\n== 壬・索引／git ==")
    mem = io.open(MP, encoding="utf-8", newline="").read()
    chk(u"索引今態", mem.count(u"第 193 輪止（2026-11-26・印面重建）") == 1
        and mem.count(u"**積輪 0**（193 輪補重建；`hlgrid` 綠）") == 1,
        u"今態與積輪各一")
    chk(u"索引新 PDF", mem.count(u"193 補・印面重建：影印 7,213,579 B／`56f91b7d92a5`") == 1
        and mem.count(u"螢幕 7,214,428 B／`d81ddf3d779c`") == 1, u"兩式指紋各一")
    chk(u"待推 33 索引", mem.count(u"**待推三十三筆**") == 1, u"索引一指")
    g = subprocess.run([u"git", u"rev-list", u"--count", u"origin/main..HEAD"], capture_output=True, cwd=_R)
    npush = int(g.stdout.decode().strip() or u"-1")
    chk(u"待推 33", npush == 33, u"%d 筆" % npush)
    for f in (u"_work/mem193rebuild.py", u"_work/hl193rebuildchk.py", u"_work/hl193rebuildidx.py"):
        p = subprocess.run([u"git", u"ls-files", u"--error-unmatch", f], capture_output=True, cwd=_R)
        chk(u"已入 git %s" % os.path.basename(f), p.returncode == 0, u"rc %d" % p.returncode)
    chk(u"無暫存明細", not os.path.exists(os.path.join(_R, "_work", "pdfaccept190.tsv")), u"TSV 不在")

print(u"\n== 第 193 輪補・印面重建覆核：%d 合・%d 不合 ==" % (len(OK), len(BAD)))
if BAD:
    print(u"不合者：%s" % BAD)
sys.exit(1 if BAD else 0)
