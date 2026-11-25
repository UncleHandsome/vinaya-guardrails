# -*- coding: utf-8 -*-
"""第 189 輪・帳文之事實覆核（唯讀，可脫 scratch 復跑）。

九軸：甲今量／乙正文兩行／丙署名普查／丁附錄同齡／戊十一單／己32尺／
      辛PDF與積輪／壬git／癸帳文數。
用法：python -X utf8 _work/hl189memchk.py
"""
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
import hulan_shape as HS
import hlpara
import hlregister
import _simpmap
import _simpdict
import pymupdf

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
NL = chr(13) + chr(10)
LP = os.path.join(r"C:\Users\lionc\.qoder\projects\C--Users-lionc-OneDrive-----------------\memory",
                  "project-hulan-book-cases.md")
OK, BAD = [], []


def chk(tag, cond, detail=u""):
    (OK if cond else BAD).append(tag)
    print(u"  %s %s｜%s" % (u"✓" if cond else u"✗", tag, detail))


def sha(raw):
    return hashlib.sha256(raw).hexdigest()[:12]


def audit():
    td = tempfile.mkdtemp(prefix=u"hl189memaudit_")
    tsv = os.path.join(td, u"audit.tsv")
    env = dict(os.environ, SIGNED189_TSV=tsv)
    p = subprocess.run([sys.executable, u"-X", u"utf8", os.path.join(_R, "_work", "probe189a.py")],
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
i189 = led.find(u"## 第 189 輪")
E = led[i189:] if i189 >= 0 else u""

print(u"== 甲・今產物實量 ==")
chk(u"今量指紋", len(raw) == 904505 and SHA == u"da0e2e8a8a2d" and len(L) == HS.EXPECTED_LINES,
    u"%d B・sha %s・%d 行" % (len(raw), SHA, len(L)))
chk(u"CRLF", T.count(chr(13)) == T.count(chr(10)) == len(L) - 1,
    u"CR %d・LF %d" % (T.count(chr(13)), T.count(chr(10))))
chk(u"章案附錄", sum(1 for x in L if re.match(u"^# 第[一二三四五六七八九十]+章", x)) == 21
    and sum(1 for x in L if x.startswith(u"#### 案例")) == 129
    and apx + 1 == 6234 and len(L) - apx == 617,
    u"章 21・案 129・附錄 L6234／617 行")
ov = [(c, n) for c, n in cen if c > 320 and u"十一條如次" not in L[n - 1]]
chk(u"印面段落", len(cen) == 2644 and not ov, u"%d 段・逾320 %s" % (len(cen), ov))

print(u"\n== 乙・正文兩行 ==")
bak = HP.bakpath(u"r189a")
braw = io.open(bak, "rb").read()
B = braw.decode("utf-8").split(NL)
chk(u"刀前指紋", len(braw) == 904290 and sha(braw) == u"b1103c376f11" and len(B) == 6848,
    u"%d B・sha %s・%d 行" % (len(braw), sha(braw), len(B)))
diff = [i + 1 for i, (a, b) in enumerate(zip(B[:apx], L[:apx])) if a != b]
chk(u"正文 diff 恰兩行", diff == [3026, 5624], u"%s" % diff)

print(u"\n== 丙・署名普查 ==")
tj, zy = hlregister.scan(HP.SRC)
chk(u"登記 12＋10", len(tj) == 12 and len(zy) == 10, u"題詞 %d・自撰 %d" % (len(tj), len(zy)))
chk(u"兩新標記", u"本書撮舉之喻" in hlregister.MARKS and u"此據其義，非" in hlregister.MARKS,
    u"hlregister.MARKS")
rc, out, rows = audit()
counts = {}
for r in rows:
    counts[r[u"類"]] = counts.get(r[u"類"], 0) + 1
bad = [r for r in rows if r[u"類"] in (u"unregistered_self", u"direct_risk")]
reg996 = any(r[u"行"] == u"996" and r[u"已登記"] == u"True" for r in rows)
reg3026 = any(k == u"此據其義，非" and u"威儀者，心之表也" in x for x, k in zy)
mention5624 = any(r[u"行"] == u"5624" and r[u"類"] == u"mention" for r in rows)
chk(u"42 候選零病", rc == 0 and len(rows) == 42
    and counts == {u"mention": 35, u"title": 4, u"source": 1, u"self": 2} and not bad,
    u"%d 枚｜%s｜病 %d" % (len(rows), counts, len(bad)))
chk(u"L996／3026 已登記", reg996 and reg3026, u"兩枚新自撰入帳")
chk(u"L5624 本書概括", mention5624, u"不再直接歸屬")

print(u"\n== 丁・附錄同齡 ==")
p = subprocess.run([sys.executable, u"-X", u"utf8", os.path.join(_R, "_work", "apxchk.py")],
                   capture_output=True, cwd=_R)
aout = p.stdout.decode("utf-8", "replace")
chk(u"apxchk 同齡", p.returncode == 0 and u"書對器：合" in aout and u"檔對器：同齡" in aout,
    u"rc %d" % p.returncode)
chk(u"登記表 10 條", u"自稱自撰之喻與今譯 10 條" in T, u"附錄自算")

print(u"\n== 戊・十一張驗收單 ==")
EXP = {u"verify172": 43, u"verify180": 25, u"verify181": 21, u"verify182": 24,
       u"verify183": 23, u"verify184": 32, u"verify185": 31, u"verify186": 19,
       u"verify187": 15, u"verify188": 15, u"verify189": 20}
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
chk(u"十一單合計 268", TOT == 268, u"%d 目" % TOT)
chk(u"verify189 三植負測", u"負測三植俱逮" in outs[u"verify189"]
    and u"3/3" in outs[u"verify189"] and u"負測不誤傷" in outs[u"verify189"], u"三植各一點名")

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
chk(u"積輪由輪條實算", built == 183 and JILEI == [184, 185, 186, 187, 188, 189],
    u"末次重建 %d｜其後 %s｜積輪 %d" % (built, JILEI, len(JILEI)))

print(u"\n== 壬・待推 ==")
g = subprocess.run([u"git", u"rev-list", u"--count", u"origin/main..HEAD"],
                   capture_output=True, cwd=_R)
NPUSH = int(g.stdout.decode().strip() or u"-1")
chk(u"待推筆數", NPUSH in (22, 24), u"%d 筆（入帳前 22・兩提交後 24）" % NPUSH)

print(u"\n== 癸・帳文之數對合 ==")
chk(u"帳有 189 節", i189 >= 0 and led.count(u"## 第 189 輪") == 1, u"帳有唯一一節")
chk(u"帳全 LF", led.count(chr(13)) == 0, u"CR 0・LF %d" % led.count(chr(10)))
CLAIMS = [
    (u"904,505 B", len(raw) == 904505), (u"da0e2e8a8a2d", SHA == u"da0e2e8a8a2d"),
    (u"904,290 B", len(braw) == 904290), (u"b1103c376f11", sha(braw) == u"b1103c376f11"),
    (u"6,850", len(L) == 6850), (u"268", TOT == 268), (u"積輪 6", len(JILEI) == 6),
    (u"L3026", 3026 in diff), (u"L5624", 5624 in diff),
]
for s, truth in CLAIMS:
    chk(u"帳稱 %s" % s, truth and s in E, u"數實 %s・帳內 %s"
        % (u"合" if truth else u"不合", u"有" if s in E else u"無"))
M = set(_simpmap.MAP) | set(_simpdict.MAP)
hits = sorted({c for c in E if c in M})
chk(u"帳文簡形 0", not hits, u"%s" % hits)

print(u"\n== 第 189 輪帳文覆核：%d 合・%d 不合 ==" % (len(OK), len(BAD)))
if BAD:
    print(u"不合者：%s" % BAD)
sys.exit(1 if BAD else 0)
