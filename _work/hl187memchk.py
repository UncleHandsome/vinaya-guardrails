# -*- coding: utf-8 -*-
"""第 187 輪・帳文之事實覆核（唯讀，可脫 scratch 復跑）。

九軸：甲今量／乙刀前刀後四行／丙全表普查／丁產生器同齡／戊九單／己32尺／
      辛PDF與積輪／壬git／癸帳文數。
用法：python -X utf8 _work/hl187memchk.py
"""
import ast
import csv
import datetime
import hashlib
import io
import os
import re
import subprocess
import sys
import tempfile

_R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
for _p in (_R, os.path.join(_R, "_work")):
    if _p not in sys.path:
        sys.path.insert(0, _p)
import hulan_path as HP
import hlpara
import corpslice as CS
import _tk
import _simpmap
import _simpdict
import pymupdf

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
NL = chr(13) + chr(10)
LP = os.path.join(r"C:\Users\lionc\.qoder\projects\C--Users-lionc-OneDrive-----------------\memory",
                  "project-hulan-book-cases.md")
OK, BAD = [], []
GLYPH_LINES = {u"6302", u"6513", u"6514", u"6527", u"6528", u"6546", u"6559", u"6590", u"6631"}


def chk(tag, cond, detail=u""):
    (OK if cond else BAD).append(tag)
    print(u"  %s %s｜%s" % (u"✓" if cond else u"✗", tag, detail))


def sha(raw):
    return hashlib.sha256(raw).hexdigest()[:12]


def audit():
    td = tempfile.mkdtemp(prefix=u"hl187memaudit_")
    tsv = os.path.join(td, u"audit.tsv")
    env = dict(os.environ, QUOTE187_TSV=tsv)
    p = subprocess.run([sys.executable, u"-X", u"utf8", os.path.join(_R, "_work", "probe187a.py")],
                       capture_output=True, cwd=_R, env=env)
    out = p.stdout.decode("utf-8", "replace")
    rows = []
    if os.path.exists(tsv):
        with io.open(tsv, encoding="utf-8", newline="") as fh:
            rows = list(csv.DictReader(fh, delimiter=chr(9)))
        os.remove(tsv)
    os.rmdir(td)
    return p.returncode, out, rows


raw = io.open(HP.SRC, "rb").read()
T = raw.decode("utf-8")
L = T.split(NL)
SHA = sha(raw)
apx = hlpara.apx_of(L)
cen = hlpara.census(L, apx)
ledraw = io.open(LP, "rb").read()
led = ledraw.decode("utf-8")
i187 = led.find(u"## 第 187 輪")
E = led[i187:] if i187 >= 0 else u""

print(u"== 甲・今產物實量 ==")
chk(u"今量指紋", len(raw) == 904290 and SHA == u"6c09d2e2de2e" and len(L) == 6848,
    u"%d B・sha %s・%d 行" % (len(raw), SHA, len(L)))
chk(u"CRLF", T.count(chr(13)) == T.count(chr(10)) == 6847,
    u"CR %d・LF %d" % (T.count(chr(13)), T.count(chr(10))))
chk(u"章案附錄", sum(1 for x in L if re.match(u"^# 第[一二三四五六七八九十]+章", x)) == 21
    and sum(1 for x in L if x.startswith(u"#### 案例")) == 129
    and apx + 1 == 6234 and len(L) - apx == 615,
    u"章 21・案 129・附錄 L6234／615 行")
ov = [(c, n) for c, n in cen if c > 320 and u"十一條如次" not in L[n - 1]]
chk(u"印面段落", len(cen) == 2644 and not ov, u"%d 段・逾320 %s" % (len(cen), ov))

print(u"\n== 乙・刀前刀後四行 ==")
bak = HP.bakpath(u"r187a")
braw = io.open(bak, "rb").read()
B = braw.decode("utf-8").split(NL)
chk(u"刀前指紋", len(braw) == 907293 and sha(braw) == u"e274ddb27df4" and len(B) == 6848,
    u"%d B・sha %s・%d 行" % (len(braw), sha(braw), len(B)))
diff = [i + 1 for i, (a, b) in enumerate(zip(B, L)) if a != b]
chk(u"diff 恰四行", diff == [6404, 6405, 6406, 6407], u"%s" % diff)
ptr_same = all(B[n - 1].split(u"｜書中：", 1)[1] == L[n - 1].split(u"｜書中：", 1)[1]
               for n in diff)
chk(u"書中指標不動", ptr_same, u"四行指標逐字相同")
for n in diff:
    s = L[n - 1]
    chk(u"L%d 只留初制" % n, u"是法名悔過法。" in s
        and all(x not in s for x in (u"如是世尊與", u"比丘義如上", u"咽咽波羅提提舍尼")),
        u"%d 字" % len(s))

print(u"\n== 丙・全表普查 ==")
rc, out, rows = audit()
counts = {k: sum(1 for r in rows if r[u"狀態"] == k) for k in (u"full", u"ellipsis", u"glyph", u"miss")}
numbered = sum(1 for r in rows if r[u"號"] != u"未繫號")
unnumbered = sum(1 for r in rows if r[u"號"] == u"未繫號")
glyph_lines = {r[u"行"] for r in rows if r[u"狀態"] == u"glyph"}
narrative = [r[u"行"] for r in rows if any(x in r[u"淨文"] for x in
             (u"如是世尊與", u"比丘義如上", u"咽咽波羅提提舍尼"))]
m = re.search(u"總表戒文引文 (\\d+) 枚＝full (\\d+)＋ellipsis (\\d+)＋glyph (\\d+)＋miss (\\d+)", out)
summary = tuple(int(x) for x in m.groups()) if m else (-1, -1, -1, -1, -1)
mu = re.search(u"無引文名稱／範圍行 (\\d+)｜節外說明引文 (\\d+)", out)
unq = tuple(int(x) for x in mu.groups()) if mu else (-1, -1)
chk(u"全表 366", rc == 0 and summary == (366, 357, 0, 9, 0)
    and counts == {u"full": 357, u"ellipsis": 0, u"glyph": 9, u"miss": 0},
    u"%s" % (summary,))
chk(u"356＋10 與排除數", numbered == 356 and unnumbered == 10 and unq == (37, 5),
    u"有號 %d・未繫號 %d・名稱 %d・說明 %d" % (numbered, unnumbered, unq[0], unq[1]))
chk(u"九格組字點名", glyph_lines == GLYPH_LINES and not narrative,
    u"%s｜敘事混入 %s" % (sorted(glyph_lines), narrative))

print(u"\n== 丁・產生器同齡 ==")
gen = os.path.join(_R, "_work", "gen_appendix.py")
gsrc = io.open(gen, encoding="utf-8", newline="").read()
ast.parse(gsrc)
chk(u"提舍尼專支在產生器", u"if cat == u\"提舍尼\":" in gsrc
    and u"是法名悔過法。" in gsrc and u"欲說戒者當如是說" in gsrc,
    u"pick 專支＋ast OK")
draft = os.path.join(_R, "_work", "appendix_jieben.md")
chk(u"草稿存在", os.path.exists(draft), u"appendix_jieben.md")
p = subprocess.run([sys.executable, u"-X", u"utf8", os.path.join(_R, "_work", "apxchk.py")],
                   capture_output=True, cwd=_R)
aout = p.stdout.decode("utf-8", "replace")
chk(u"apxchk 同齡", p.returncode == 0 and u"書對器：合" in aout and u"檔對器：同齡" in aout,
    u"rc %d" % p.returncode)

print(u"\n== 戊・九張驗收單 ==")
EXP = {u"verify172": 43, u"verify180": 25, u"verify181": 21, u"verify182": 24,
       u"verify183": 23, u"verify184": 32, u"verify185": 31, u"verify186": 19, u"verify187": 17}
TOT = 0
outs = {}
for name, want in EXP.items():
    p = subprocess.run([sys.executable, u"-X", u"utf8", os.path.join(_R, "_work", name + u".py")],
                       capture_output=True, cwd=_R)
    out = p.stdout.decode("utf-8", "replace")
    outs[name] = out
    ms = re.findall(r"(\d+)\s*合[・‧]\s*(\d+)\s*不合", out)
    got, bad = (int(ms[-1][0]), int(ms[-1][1])) if ms else (-1, -1)
    TOT += got
    chk(u"%s %d 目" % (name, want), p.returncode == 0 and got == want and bad == 0,
        u"rc %d・%d 合・%d 不合" % (p.returncode, got, bad))
chk(u"九單合計 235", TOT == 235, u"%d 目" % TOT)
chk(u"verify187 三植負測", u"負測三植俱逮" in outs[u"verify187"]
    and u"3/3" in outs[u"verify187"] and u"負測不誤傷" in outs[u"verify187"], u"三植各一點名")

print(u"\n== 己・32 尺自跑 ==")
bp = subprocess.run([sys.executable, u"-X", u"utf8", os.path.join(_R, "_work", "hlbattery.py")],
                    capture_output=True, cwd=_R)
bout = bp.stdout.decode("utf-8", "replace")
mred = re.search(u"不合格 \\[([^\\]]*)\\]", bout)
reds = sorted(x.strip().strip(u"'\"") for x in mred.group(1).split(u",")) if mred else []
chk(u"跑批程序可讀", bp.returncode in (0, 1) and u"護欄跑批" in bout, u"rc %d" % bp.returncode)
chk(u"紅唯二", reds == [u"hlgrid", u"srccchk"], u"%s" % reds)
chk(u"尺數 32", u"32 尺" in bout, u"跑批自印")
chk(u"跑批同齡", (u"正文檔未動：" + SHA) in bout and (u"%d bytes" % len(raw)) in bout,
    u"%s／%d B" % (SHA, len(raw)))

print(u"\n== 辛・PDF 與積輪 ==")
pdfs = [os.path.join(_R, "_print", u"佛陀的護欄_四分律戒律之行為心理學解析_影印版.pdf"),
        os.path.join(_R, "_print", u"佛陀的護欄_四分律戒律之行為心理學解析_螢幕版.pdf")]
pages, stamps = [], []
for pth in pdfs:
    d = pymupdf.open(pth)
    pages.append(len(d))
    stamps.append(datetime.datetime.fromtimestamp(os.path.getmtime(pth)))
    d.close()
bstamp = datetime.datetime.fromtimestamp(os.path.getmtime(HP.SRC))
chk(u"兩式 257 頁", pages == [257, 257], u"%s" % pages)
chk(u"兩式時戳", [x.strftime(u"%m-%d %H:%M") for x in stamps] == [u"11-17 20:53", u"11-17 20:55"],
    u"%s" % [x.strftime(u"%m-%d %H:%M") for x in stamps])
chk(u"產物舊於正本", all(x < bstamp for x in stamps), u"產物均早於書身")
BUILDS, DATED = [], []
for m in re.finditer(u"^## 第 (\\d+) 輪(.*)$", led, re.M):
    n, rest = int(m.group(1)), m.group(2)
    if rest.startswith(u"補・印面重建"):
        BUILDS.append(n)
    elif rest.startswith(u"（2026-"):
        DATED.append(n)
built = max(BUILDS) if BUILDS else 0
JILEI = [n for n in DATED if n > built]
chk(u"積輪由輪條實算", built == 183 and JILEI == [184, 185, 186, 187],
    u"末次重建 %d｜其後 %s｜積輪 %d" % (built, JILEI, len(JILEI)))

print(u"\n== 壬・待推 ==")
g = subprocess.run([u"git", u"rev-list", u"--count", u"origin/main..HEAD"],
                   capture_output=True, cwd=_R)
NPUSH = int(g.stdout.decode().strip() or u"-1")
chk(u"待推筆數", NPUSH in (18, 20), u"%d 筆（入帳前 18・兩提交後 20）" % NPUSH)

print(u"\n== 癸・帳文之數對合 ==")
chk(u"帳有 187 節", i187 >= 0 and led.count(u"## 第 187 輪") == 1, u"帳有唯一一節")
chk(u"帳全 LF", led.count(chr(13)) == 0, u"CR 0・LF %d" % led.count(chr(10)))
CLAIMS = [
    (u"904,290 B", len(raw) == 904290), (u"6c09d2e2de2e", SHA == u"6c09d2e2de2e"),
    (u"907,293 B", len(braw) == 907293), (u"e274ddb27df4", sha(braw) == u"e274ddb27df4"),
    (u"366", summary[0] == 366), (u"235", TOT == 235), (u"積輪 4", len(JILEI) == 4),
    (u"L6404", 6404 in diff), (u"r187apx", os.path.exists(HP.bakpath(u"r187apx"))),
]
for s, truth in CLAIMS:
    chk(u"帳稱 %s" % s, truth and s in E, u"數實 %s・帳內 %s"
        % (u"合" if truth else u"不合", u"有" if s in E else u"無"))
M = set(_simpmap.MAP) | set(_simpdict.MAP)
hits = sorted({c for c in E if c in M})
chk(u"帳文簡形 0", not hits, u"%s" % hits)

print(u"\n== 第 187 輪帳文覆核：%d 合・%d 不合 ==" % (len(OK), len(BAD)))
if BAD:
    print(u"不合者：%s" % BAD)
sys.exit(1 if BAD else 0)
