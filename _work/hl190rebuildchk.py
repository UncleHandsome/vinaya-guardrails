# -*- coding: utf-8 -*-
"""第 190 輪補・印面重建事實覆核（唯讀，可脫 scratch 復跑）。

九軸：甲正本不變／乙重建前備份／丙新PDF／丁七檢／戊字型與空白／己32尺／
      庚十二單／辛積輪與帳文／壬git。
用法：python -X utf8 _work/hl190rebuildchk.py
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
NL = chr(13) + chr(10)
LP = os.path.join(r"C:\Users\lionc\.qoder\projects\C--Users-lionc-OneDrive-----------------\memory",
                  "project-hulan-book-cases.md")
OK, BAD = [], []
PDFS = [
    (u"影印", u"佛陀的護欄_四分律戒律之行為心理學解析_影印版.pdf",
     7213514, u"7a423c91b271", u"11-26 08:09:39"),
    (u"螢幕", u"佛陀的護欄_四分律戒律之行為心理學解析_螢幕版.pdf",
     7214363, u"290d044c9ef8", u"11-26 08:12:29"),
]
OLDS = [
    (u"佛陀的護欄_四分律戒律之行為心理學解析_影印版.pdf", 7206626, u"88cd5ddfe8f3"),
    (u"佛陀的護欄_四分律戒律之行為心理學解析_螢幕版.pdf", 7207475, u"2028a596993a"),
]


def chk(tag, cond, detail=u""):
    (OK if cond else BAD).append(tag)
    print(u"  %s %s｜%s" % (u"✓" if cond else u"✗", tag, detail))


def sha(raw):
    return hashlib.sha256(raw).hexdigest()[:12]


raw = io.open(HP.SRC, "rb").read()
T = raw.decode("utf-8")
L = T.split(NL)
SHA = sha(raw)
apx = hlpara.apx_of(L)
cen = hlpara.census(L, apx)
led = io.open(LP, encoding="utf-8", newline="").read()
ib = led.find(u"## 第 190 輪補・印面重建")
E = led[ib:] if ib >= 0 else u""

print(u"== 甲・正本不變 ==")
chk(u"今量指紋", len(raw) == 904505 and SHA == u"da0e2e8a8a2d" and len(L) == HS.EXPECTED_LINES,
    u"%d B・sha %s・%d 行" % (len(raw), SHA, len(L)))
chk(u"章案附錄", sum(1 for x in L if re.match(u"^# 第[一二三四五六七八九十]+章", x)) == 21
    and sum(1 for x in L if x.startswith(u"#### 案例")) == 129
    and apx + 1 == 6234 and len(L) - apx == 617,
    u"章 21・案 129・附錄 L6234／617 行")
ov = [(c, n) for c, n in cen if c > 320 and u"十一條如次" not in L[n - 1]]
chk(u"印面段落", len(cen) == 2644 and not ov, u"%d 段・逾320 %s" % (len(cen), ov))

print(u"\n== 乙・重建前備份 ==")
bakdir = os.path.join(_R, "_archive", u"備份", u"護欄", u"PDF重建前_20261126")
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
    blank = [i + 1 for i, pg in enumerate(d) if len(pg.get_text().strip()) < 5]
    fonts = {}
    for pg in d:
        for x in pg.get_fonts(full=True):
            base, ext, typ = x[3], x[1], x[2]
            fonts[(base, ext, typ)] = 1
    unembedded = [k for k in fonts if k[2] == u"Type0" and k[1] in (u"", u"n/a")]
    mt = datetime.datetime.fromtimestamp(os.path.getmtime(p)).strftime(u"%m-%d %H:%M:%S")
    d.close()
    chk(u"%s 指紋" % tag, len(b) == nb and sha(b) == sh and npage == 257 and ntoc == 408
        and mt == stamp and os.path.getmtime(p) > bstamp,
        u"%d B・sha %s｜%d 頁・%d 書籤｜%s" % (len(b), sha(b), npage, ntoc, mt))
    chk(u"%s 字型／空白" % tag, not unembedded and not blank,
        u"Type0 %d・未嵌 %s｜全白頁 %s" % (len(fonts), unembedded, blank))

print(u"\n== 丁・七檢 ==")
for tag, f, _nb, _sh, _stamp in PDFS:
    p = subprocess.run([sys.executable, u"-X", u"utf8", os.path.join(_R, "_print", "verify_hulan.py"),
                        os.path.join(_R, "_print", f)], capture_output=True, cwd=_R)
    out = p.stdout.decode("utf-8", "replace")
    chk(u"%s 七檢" % tag, p.returncode == 0 and u"七檢俱中" in out, u"rc %d" % p.returncode)

print(u"\n== 己・32 尺 ==")
bp = subprocess.run([sys.executable, u"-X", u"utf8", os.path.join(_R, "_work", "hlbattery.py")],
                    capture_output=True, cwd=_R)
bout = bp.stdout.decode("utf-8", "replace")
mred = re.search(u"不合格 \\[([^\\]]*)\\]", bout)
reds = sorted(x.strip().strip(u"'\"") for x in mred.group(1).split(u",")) if mred else []
chk(u"紅唯 srccchk", reds == [u"srccchk"], u"%s" % reds)
chk(u"hlgrid 綠", u"hlgrid" in bout and u"總判：綠" in bout, u"跑批自印")
chk(u"跑批同齡", (u"正文檔未動：" + SHA) in bout and (u"%d bytes" % len(raw)) in bout,
    u"%s／%d B" % (SHA, len(raw)))

print(u"\n== 庚・十二張驗收單 ==")
EXP = {u"verify172": 43, u"verify180": 25, u"verify181": 21, u"verify182": 24,
       u"verify183": 23, u"verify184": 32, u"verify185": 31, u"verify186": 19,
       u"verify187": 15, u"verify188": 15, u"verify189": 20, u"verify190": 14}
TOT = 0
for name, want in EXP.items():
    p = subprocess.run([sys.executable, u"-X", u"utf8", os.path.join(_R, "_work", name + u".py")],
                       capture_output=True, cwd=_R)
    out = p.stdout.decode("utf-8", "replace")
    ms = re.findall(r"(\d+)\s*合[・‧]\s*(\d+)\s*不合", out)
    got, bad = (int(ms[-1][0]), int(ms[-1][1])) if ms else (-1, -1)
    TOT += got
    chk(u"%s %d 目" % (name, want), p.returncode == 0 and got == want and bad == 0,
        u"rc %d・%d 合・%d 不合" % (p.returncode, got, bad))
chk(u"十二單合計 282", TOT == 282, u"%d 目" % TOT)

print(u"\n== 辛・積輪與帳文 ==")
BUILDS, DATED = [], []
for m in re.finditer(u"^## 第 (\\d+) 輪(.*)$", led, re.M):
    n, rest = int(m.group(1)), m.group(2)
    if rest.startswith(u"補・印面重建"):
        BUILDS.append(n)
    elif rest.startswith(u"（2026-"):
        DATED.append(n)
built = max(BUILDS) if BUILDS else 0
JILEI = [n for n in DATED if n > built]
chk(u"積輪歸零", built == 190 and not JILEI, u"末次重建 %d｜其後 %s" % (built, JILEI))
chk(u"重建節唯一", ib >= 0 and led.count(u"## 第 190 輪補・印面重建") == 1, u"帳有唯一一節")
for s, truth in [(u"7,213,514 B", True), (u"7a423c91b271", True),
                 (u"7,214,363 B", True), (u"290d044c9ef8", True),
                 (u"257 頁", True), (u"408 書籤", True), (u"282 目", TOT == 282),
                 (u"積輪 0", not JILEI)]:
    chk(u"帳稱 %s" % s, truth and s in E, u"帳內 %s" % (u"有" if s in E else u"無"))

print(u"\n== 壬・待推 ==")
g = subprocess.run([u"git", u"rev-list", u"--count", u"origin/main..HEAD"],
                   capture_output=True, cwd=_R)
NPUSH = int(g.stdout.decode().strip() or u"-1")
chk(u"待推筆數", NPUSH in (26, 28, 29), u"%d 筆（入帳前 26・重建兩提交後 28・驗收器一提交後 29）" % NPUSH)

print(u"\n== 第 190 輪補・印面重建覆核：%d 合・%d 不合 ==" % (len(OK), len(BAD)))
if BAD:
    print(u"不合者：%s" % BAD)
sys.exit(1 if BAD else 0)
