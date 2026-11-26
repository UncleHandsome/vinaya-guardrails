# -*- coding: utf-8 -*-
"""第 190 輪補二・PDF 獨立驗收事實覆核（可脫 scratch 復跑）。

八軸：甲正本／乙兩式PDF／丙三軸驗收／丁七檢／戊32尺／己十二單／庚帳文／辛索引與git。
預設只查事實；--final 另查索引、待推數、工具已入 git、TSV 已清。
用法：python -X utf8 _work/hl190pdfacceptchk.py [--final]
"""
import ast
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
import pymupdf

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
FINAL = u"--final" in sys.argv
LP = os.path.join(r"C:\Users\lionc\.qoder\projects\C--Users-lionc-OneDrive-----------------\memory",
                  "project-hulan-book-cases.md")
MP = os.path.join(r"C:\Users\lionc\.qoder\projects\C--Users-lionc-OneDrive-----------------\memory", "MEMORY.md")
PDFS = [
    (u"影印", u"佛陀的護欄_四分律戒律之行為心理學解析_影印版.pdf",
     7213514, u"7a423c91b271", u"11-26 08:09:39"),
    (u"螢幕", u"佛陀的護欄_四分律戒律之行為心理學解析_螢幕版.pdf",
     7214363, u"290d044c9ef8", u"11-26 08:12:29"),
]
EXP = {u"verify172": 43, u"verify180": 25, u"verify181": 21, u"verify182": 24,
       u"verify183": 23, u"verify184": 32, u"verify185": 31, u"verify186": 19,
       u"verify187": 15, u"verify188": 15, u"verify189": 20, u"verify190": 14}
OK, BAD = [], []


def chk(tag, cond, detail=u""):
    (OK if cond else BAD).append(tag)
    print(u"  %s %s｜%s" % (u"✓" if cond else u"✗", tag, detail))


def sha(raw):
    return hashlib.sha256(raw).hexdigest()[:12]


def run(name, args=()):
    p = subprocess.run([sys.executable, u"-X", u"utf8", os.path.join(_R, name)] + list(args),
                       capture_output=True, cwd=_R)
    return p.returncode, p.stdout.decode("utf-8", "replace"), p.stderr.decode("utf-8", "replace")


raw = io.open(HP.SRC, "rb").read()
S = raw.decode("utf-8")
L = S.split(chr(13) + chr(10))
SH = sha(raw)

print(u"== 甲・正本 ==")
chk(u"指紋不變", len(raw) == 904505 and SH == u"da0e2e8a8a2d" and len(L) == HS.EXPECTED_LINES,
    u"%d B・sha %s・%d 行" % (len(raw), SH, len(L)))

print(u"\n== 乙・兩式 PDF ==")
bstamp = os.path.getmtime(HP.SRC)
for tag, f, nb, sh, stamp in PDFS:
    p = os.path.join(_R, "_print", f)
    b = io.open(p, "rb").read()
    d = pymupdf.open(p)
    npage, ntoc = len(d), len(d.get_toc())
    d.close()
    mt = datetime.datetime.fromtimestamp(os.path.getmtime(p)).strftime(u"%m-%d %H:%M:%S")
    chk(u"%s 指紋" % tag, len(b) == nb and sha(b) == sh and npage == 257 and ntoc == 408
        and mt == stamp and os.path.getmtime(p) > bstamp,
        u"%d B・sha %s｜%d 頁・%d 書籤｜%s" % (len(b), sha(b), npage, ntoc, mt))

print(u"\n== 丙・PDF 三軸 ==")
ap = os.path.join(_R, "_work", "pdfaccept190.py")
ast.parse(io.open(ap, encoding="utf-8-sig").read(), filename=ap)
rc, out, err = run(u"_work/pdfaccept190.py")
chk(u"三軸 6 合", rc == 0 and u"PDF 獨立驗收：6 合・0 不合" in out and not err,
    u"rc %d" % rc)
for tag in (u"甲・全書籤", u"乙・全目錄", u"丙・PDF 結構"):
    chk(u"%s 兩式" % tag, out.count(u"✓ " + tag) == 2, u"命中 %d" % out.count(u"✓ " + tag))

print(u"\n== 丁・七檢 ==")
for tag, f, _nb, _sh, _stamp in PDFS:
    rc, out, err = run(u"_print/verify_hulan.py", (os.path.join(_R, "_print", f),))
    chk(u"%s 七檢" % tag, rc == 0 and u"七檢俱中" in out, u"rc %d" % rc)

print(u"\n== 戊・32 尺 ==")
rc, bout, berr = run(u"_work/hlbattery.py")
mred = re.search(u"不合格 \\[([^\\]]*)\\]", bout)
reds = sorted(x.strip().strip(u"'\"") for x in mred.group(1).split(u",")) if mred else []
chk(u"紅唯 srccchk", rc == 1 and reds == [u"srccchk"], u"rc %d・%s" % (rc, reds))
chk(u"hlgrid 綠", u"hlgrid" in bout and u"總判：綠" in bout, u"跑批自印")
chk(u"跑批同齡", (u"正文檔未動：" + SH) in bout and (u"%d bytes" % len(raw)) in bout,
    u"%s／%d B" % (SH, len(raw)))

print(u"\n== 己・十二張累積驗收單 ==")
TOT = 0
for name, want in EXP.items():
    rc, out, err = run(u"_work/" + name + u".py")
    ms = re.findall(r"(\d+)\s*合[・‧]\s*(\d+)\s*不合", out)
    got, bad = (int(ms[-1][0]), int(ms[-1][1])) if ms else (-1, -1)
    TOT += got
    chk(u"%s %d 目" % (name, want), rc == 0 and got == want and bad == 0,
        u"rc %d・%d 合・%d 不合" % (rc, got, bad))
chk(u"十二單合計 282", TOT == 282, u"%d 目" % TOT)

print(u"\n== 庚・帳文 ==")
led = io.open(LP, encoding="utf-8", newline="").read()
anchor = u"## 第 190 輪補二・PDF 獨立驗收"
ib = led.find(anchor)
E = led[ib:] if ib >= 0 else u""
chk(u"驗收節唯一", led.count(anchor) == 1, u"%d 節" % led.count(anchor))
for s in (u"408＝中介 md 重算 408", u"cache 311＝印面重算 311＝PDF 右緣數字 311",
          u"594.96×841.92pt", u"11 種字型全嵌", u"6 合・0 不合",
          u"da0e2e8a8a2d", u"7a423c91b271", u"290d044c9ef8", u"282 目俱綠"):
    chk(u"帳稱 %s" % s[:18], s in E, u"帳內 %s" % (u"有" if s in E else u"無"))

if FINAL:
    print(u"\n== 辛・索引／git／清場 ==")
    mem = io.open(MP, encoding="utf-8", newline="").read()
    MARK = (u"190 補二・PDF 獨立驗收：兩式 408／408 書籤逐頁命中・"
            u"311／311 目錄三序列一致・結構／字型／幾何零病")
    chk(u"索引驗收標記", mem.count(MARK) == 1, u"%d 見" % mem.count(MARK))
    chk(u"索引今態", mem.count(u"第 190 輪止（2026-11-26・補印面重建＋PDF驗收）") == 1
        and mem.count(u"**待推二十九筆**") == 1, u"今態與待推各一")
    g = subprocess.run([u"git", u"rev-list", u"--count", u"origin/main..HEAD"], capture_output=True, cwd=_R)
    npush = int(g.stdout.decode().strip() or u"-1")
    chk(u"待推 29", npush == 29, u"%d 筆" % npush)
    for f in (u"_work/pdfaccept190.py", u"_work/mem190pdfaccept.py", u"_work/hl190pdfacceptchk.py",
              u"_work/hl190pdfacceptidx.py", u"_work/hl190rebuildchk.py"):
        p = subprocess.run([u"git", u"ls-files", u"--error-unmatch", f], capture_output=True, cwd=_R)
        chk(u"已入 git %s" % os.path.basename(f), p.returncode == 0, u"rc %d" % p.returncode)
    chk(u"TSV 已清", not os.path.exists(os.path.join(_R, "_work", "pdfaccept190.tsv")), u"暫存明細不在")

print(u"\n== 第 190 輪補二・PDF 獨立驗收覆核：%d 合・%d 不合 ==" % (len(OK), len(BAD)))
if BAD:
    print(u"不合者：%s" % BAD)
sys.exit(1 if BAD else 0)
