# -*- coding: utf-8 -*-
"""第 190 輪・帳文之事實覆核（唯讀，可脫 scratch 復跑）。

九軸：甲書身不變／乙產生器與草稿／丙六作普查／丁apxchk／戊十二單／己32尺／
      辛PDF與積輪／壬git／癸帳文數。
用法：python -X utf8 _work/hl190memchk.py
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
import _simpmap
import _simpdict
import pymupdf

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
NL = chr(13) + chr(10)
LP = os.path.join(r"C:\Users\lionc\.qoder\projects\C--Users-lionc-OneDrive-----------------\memory",
                  "project-hulan-book-cases.md")
OK, BAD = [], []
AUTHORS = {
    u"Nudge": (u"理查·塞勒（Richard Thaler）", u"卡斯·桑斯坦（Cass Sunstein"),
    u"Fogg Behavior Model": (u"BJ·福格（BJ Fogg）",),
    u"Atomic Habits": (u"詹姆斯·克利爾",),
    u"Ego Depletion": (u"羅伊·鮑邁斯特（Roy Baumeister）",),
    u"The Buddhist Monastic Code": (u"坦尼沙羅尊者（Thanissaro Bhikkhu）",),
    u"Broken Windows Theory": (u"喬治·凱林（George L. Kelling）", u"詹姆斯·威爾遜（James Q. Wilson）"),
}


def chk(tag, cond, detail=u""):
    (OK if cond else BAD).append(tag)
    print(u"  %s %s｜%s" % (u"✓" if cond else u"✗", tag, detail))


def sha(raw):
    return hashlib.sha256(raw).hexdigest()[:12]


def audit():
    td = tempfile.mkdtemp(prefix=u"hl190memaudit_")
    tsv = os.path.join(td, u"audit.tsv")
    env = dict(os.environ, MODERN190_TSV=tsv)
    p = subprocess.run([sys.executable, u"-X", u"utf8", os.path.join(_R, "_work", "probe190a.py")],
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
i190 = led.find(u"## 第 190 輪")
E = led[i190:] if i190 >= 0 else u""

print(u"== 甲・書身不變 ==")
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

print(u"\n== 乙・產生器與草稿 ==")
gen = os.path.join(_R, "_work", "gen_appendix.py")
gsrc = io.open(gen, encoding="utf-8", newline="").read()
chk(u"八作者錨在法源", u"AUTHOR_ANCHORS" in gsrc
    and all(a in gsrc for aa in AUTHORS.values() for a in aa), u"八枚逐一在源碼")
p = subprocess.run([sys.executable, u"-X", u"utf8", gen], capture_output=True, cwd=_R)
chk(u"產生器實跑", p.returncode == 0, u"rc %d" % p.returncode)
draft = io.open(os.path.join(_R, "_work", "appendix_jieben.md"), "rb").read()
chk(u"草稿指紋不漂", sha(draft) == u"dc648e002c53", u"%d B・sha %s" % (len(draft), sha(draft)))

print(u"\n== 丙・六作普查 ==")
rc, out, rows = audit()
bad = [r for r in rows if r[u"狀態"] != u"ok"]
chk(u"六作八作者全合", rc == 0 and len(rows) == 6 and not bad,
    u"%d 作｜病 %s" % (len(rows), [(r[u"作品"], r[u"狀態"]) for r in bad]))
chk(u"合著者逐枚", all(not r[u"缺作者"] for r in rows)
    and sum(len(r[u"作者錨"].split(u"｜")) for r in rows) == 8, u"八作者錨")

print(u"\n== 丁・apxchk ==")
p = subprocess.run([sys.executable, u"-X", u"utf8", os.path.join(_R, "_work", "apxchk.py")],
                   capture_output=True, cwd=_R)
aout = p.stdout.decode("utf-8", "replace")
chk(u"書對器同齡", p.returncode == 0 and u"書對器：合" in aout and u"檔對器：同齡" in aout,
    u"rc %d" % p.returncode)

print(u"\n== 戊・十二張驗收單 ==")
EXP = {u"verify172": 43, u"verify180": 25, u"verify181": 21, u"verify182": 24,
       u"verify183": 23, u"verify184": 32, u"verify185": 31, u"verify186": 19,
       u"verify187": 15, u"verify188": 15, u"verify189": 20, u"verify190": 14}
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
chk(u"十二單合計 282", TOT == 282, u"%d 目" % TOT)
chk(u"verify190 三植負測", u"負測三植俱逮" in outs[u"verify190"]
    and u"3/3" in outs[u"verify190"] and u"負測不誤傷" in outs[u"verify190"], u"三植各一點名")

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
chk(u"積輪由輪條實算", built == 183 and JILEI == [184, 185, 186, 187, 188, 189, 190],
    u"末次重建 %d｜其後 %s｜積輪 %d" % (built, JILEI, len(JILEI)))

print(u"\n== 壬・待推 ==")
g = subprocess.run([u"git", u"rev-list", u"--count", u"origin/main..HEAD"],
                   capture_output=True, cwd=_R)
NPUSH = int(g.stdout.decode().strip() or u"-1")
chk(u"待推筆數", NPUSH in (24, 26), u"%d 筆（入帳前 24・兩提交後 26）" % NPUSH)

print(u"\n== 癸・帳文之數對合 ==")
chk(u"帳有 190 節", i190 >= 0 and led.count(u"## 第 190 輪") == 1, u"帳有唯一一節")
chk(u"帳全 LF", led.count(chr(13)) == 0, u"CR 0・LF %d" % led.count(chr(10)))
CLAIMS = [
    (u"904,505 B", len(raw) == 904505), (u"da0e2e8a8a2d", SHA == u"da0e2e8a8a2d"),
    (u"6,850", len(L) == 6850), (u"282", TOT == 282), (u"積輪 7", len(JILEI) == 7),
    (u"dc648e002c53", sha(draft) == u"dc648e002c53"), (u"AUTHOR_ANCHORS", u"AUTHOR_ANCHORS" in gsrc),
]
for s, truth in CLAIMS:
    chk(u"帳稱 %s" % s, truth and s in E, u"數實 %s・帳內 %s"
        % (u"合" if truth else u"不合", u"有" if s in E else u"無"))
M = set(_simpmap.MAP) | set(_simpdict.MAP)
hits = sorted({c for c in E if c in M})
chk(u"帳文簡形 0", not hits, u"%s" % hits)

print(u"\n== 第 190 輪帳文覆核：%d 合・%d 不合 ==" % (len(OK), len(BAD)))
if BAD:
    print(u"不合者：%s" % BAD)
sys.exit(1 if BAD else 0)
