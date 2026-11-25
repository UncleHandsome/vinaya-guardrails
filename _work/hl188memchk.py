# -*- coding: utf-8 -*-
"""第 188 輪・帳文之事實覆核（唯讀，可脫 scratch 復跑）。

九軸：甲今量／乙刀前刀後兩行／丙嚴格普查／丁既有兩尺／戊十單／己32尺／
      辛PDF與積輪／壬git／癸帳文數。
用法：python -X utf8 _work/hl188memchk.py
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
import hlpara
import _simpmap
import _simpdict
import pymupdf

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
NL = chr(13) + chr(10)
LP = os.path.join(r"C:\Users\lionc\.qoder\projects\C--Users-lionc-OneDrive-----------------\memory",
                  "project-hulan-book-cases.md")
OK, BAD = [], []
EXEMPT = {
    (1397, u"波羅夷羯磨"), (1397, u"波羅夷戒"), (1397, u"不復成比丘"),
    (1464, u"人"), (1464, u"似人"), (1498, u"最上大賊"), (1498, u"最大賊"),
    (1711, u"調達"), (2540, u"數數食"), (2963, u"迴與餘人"),
    (3770, u"得施"), (3924, u"重罪"), (4927, u"生草"), (4927, u"看牆外"),
    (5538, u"跋闍子"), (5538, u"跋耆"), (5538, u"行十事"), (5538, u"十非法"),
    (5561, u"此形在此律 0 見"),
}


def chk(tag, cond, detail=u""):
    (OK if cond else BAD).append(tag)
    print(u"  %s %s｜%s" % (u"✓" if cond else u"✗", tag, detail))


def sha(raw):
    return hashlib.sha256(raw).hexdigest()[:12]


def audit():
    td = tempfile.mkdtemp(prefix=u"hl188memaudit_")
    tsv = os.path.join(td, u"audit.tsv")
    env = dict(os.environ, QUOTE188_TSV=tsv)
    p = subprocess.run([sys.executable, u"-X", u"utf8", os.path.join(_R, "_work", "probe188a.py")],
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
i188 = led.find(u"## 第 188 輪")
E = led[i188:] if i188 >= 0 else u""

print(u"== 甲・今產物實量 ==")
chk(u"今量指紋", len(raw) == 904290 and SHA == u"b1103c376f11" and len(L) == 6848,
    u"%d B・sha %s・%d 行" % (len(raw), SHA, len(L)))
chk(u"CRLF", T.count(chr(13)) == T.count(chr(10)) == 6847,
    u"CR %d・LF %d" % (T.count(chr(13)), T.count(chr(10))))
chk(u"章案附錄", sum(1 for x in L if re.match(u"^# 第[一二三四五六七八九十]+章", x)) == 21
    and sum(1 for x in L if x.startswith(u"#### 案例")) == 129
    and apx + 1 == 6234 and len(L) - apx == 615,
    u"章 21・案 129・附錄 L6234／615 行")
ov = [(c, n) for c, n in cen if c > 320 and u"十一條如次" not in L[n - 1]]
chk(u"印面段落", len(cen) == 2644 and not ov, u"%d 段・逾320 %s" % (len(cen), ov))

print(u"\n== 乙・刀前刀後兩行 ==")
bak = HP.bakpath(u"r188a")
braw = io.open(bak, "rb").read()
B = braw.decode("utf-8").split(NL)
chk(u"刀前指紋", len(braw) == 904290 and sha(braw) == u"6c09d2e2de2e" and len(B) == 6848,
    u"%d B・sha %s・%d 行" % (len(braw), sha(braw), len(B)))
diff = [i + 1 for i, (a, b) in enumerate(zip(B, L)) if a != b]
chk(u"diff 恰兩行", diff == [2963, 4222], u"%s" % diff)
stripq = lambda s: s.translate({ord(c): None for c in u"「」『』"})
chk(u"只改引號", stripq(T) == stripq(braw.decode("utf-8")), u"除引號外全文一字不易")

print(u"\n== 丙・嚴格普查 ==")
rc, out, rows = audit()
kind_counts, canon_counts = {}, {}
for r in rows:
    kind_counts.setdefault(r[u"類"], {}).setdefault(r[u"狀態"], 0)
    kind_counts[r[u"類"]][r[u"狀態"]] += 1
    canon_counts.setdefault(r[u"部"], {}).setdefault(r[u"狀態"], 0)
    canon_counts[r[u"部"]][r[u"狀態"]] += 1
exempt_rows = {(int(r[u"行"]), r[u"引文"]) for r in rows if r[u"狀態"] == u"exempt"}
bad = [r for r in rows if r[u"狀態"] in (u"miss", u"unrouted", u"empty")]
chk(u"106 枚零病", rc == 0 and len(rows) == 106
    and kind_counts == {u"mirror": {u"full": 48, u"exempt": 22}, u"prism": {u"full": 36}}
    and canon_counts == {u"四分": {u"full": 16, u"exempt": 5},
                         u"五分": {u"full": 44, u"exempt": 17},
                         u"十誦": {u"full": 8}, u"僧祇": {u"full": 7},
                         u"根有": {u"full": 4}, u"巴利": {u"full": 5}}
    and exempt_rows == EXEMPT and not bad,
    u"mirror %s｜prism %s｜病 %d" % (kind_counts.get(u"mirror"), kind_counts.get(u"prism"), len(bad)))
chk(u"22 豁免點名", exempt_rows == EXEMPT and sum(1 for r in rows if r[u"狀態"] == u"exempt") == 22,
    u"鍵 %d・記錄 22" % len(EXEMPT))

print(u"\n== 丁・既有兩尺 ==")
for name in (u"wufenchk", u"pentachk"):
    p = subprocess.run([sys.executable, u"-X", u"utf8", os.path.join(_R, "_work", name + u".py")],
                       capture_output=True, cwd=_R)
    chk(name, p.returncode == 0, u"rc %d" % p.returncode)

print(u"\n== 戊・十張驗收單 ==")
EXP = {u"verify172": 43, u"verify180": 25, u"verify181": 21, u"verify182": 24,
       u"verify183": 23, u"verify184": 32, u"verify185": 31, u"verify186": 19,
       u"verify187": 15, u"verify188": 16}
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
chk(u"十單合計 249", TOT == 249, u"%d 目" % TOT)
chk(u"verify188 三植負測", u"負測三植俱逮" in outs[u"verify188"]
    and u"3/3" in outs[u"verify188"] and u"負測不誤傷" in outs[u"verify188"], u"三植各一點名")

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
chk(u"積輪由輪條實算", built == 183 and JILEI == [184, 185, 186, 187, 188],
    u"末次重建 %d｜其後 %s｜積輪 %d" % (built, JILEI, len(JILEI)))

print(u"\n== 壬・待推 ==")
g = subprocess.run([u"git", u"rev-list", u"--count", u"origin/main..HEAD"],
                   capture_output=True, cwd=_R)
NPUSH = int(g.stdout.decode().strip() or u"-1")
chk(u"待推筆數", NPUSH in (20, 22), u"%d 筆（入帳前 20・兩提交後 22）" % NPUSH)

print(u"\n== 癸・帳文之數對合 ==")
chk(u"帳有 188 節", i188 >= 0 and led.count(u"## 第 188 輪") == 1, u"帳有唯一一節")
chk(u"帳全 LF", led.count(chr(13)) == 0, u"CR 0・LF %d" % led.count(chr(10)))
CLAIMS = [
    (u"904,290 B", len(raw) == 904290), (u"b1103c376f11", SHA == u"b1103c376f11"),
    (u"6c09d2e2de2e", sha(braw) == u"6c09d2e2de2e"), (u"106", len(rows) == 106),
    (u"249", TOT == 249), (u"積輪 5", len(JILEI) == 5), (u"L2963", 2963 in diff),
    (u"L4222", 4222 in diff),
]
for s, truth in CLAIMS:
    chk(u"帳稱 %s" % s, truth and s in E, u"數實 %s・帳內 %s"
        % (u"合" if truth else u"不合", u"有" if s in E else u"無"))
M = set(_simpmap.MAP) | set(_simpdict.MAP)
hits = sorted({c for c in E if c in M})
chk(u"帳文簡形 0", not hits, u"%s" % hits)

print(u"\n== 第 188 輪帳文覆核：%d 合・%d 不合 ==" % (len(OK), len(BAD)))
if BAD:
    print(u"不合者：%s" % BAD)
sys.exit(1 if BAD else 0)
