# -*- coding: utf-8 -*-
"""第 186 輪・帳文之事實覆核（唯讀，可脫 scratch 復跑）。

十軸：甲今量／乙刀前刀後八行／丙前後普查／丁組字與器盲／戊八行舊形／己八單／
      庚32尺／辛PDF與積輪／壬git／癸帳文數。
用法：python -X utf8 _work/hl186memchk.py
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
import pairsimp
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


def audit(src=None):
    td = tempfile.mkdtemp(prefix=u"hl186memaudit_")
    tsv = os.path.join(td, u"audit.tsv")
    env = dict(os.environ, QUOTE_AUDIT_TSV=tsv)
    if src:
        env["HULAN_SRC"] = src
    p = subprocess.run([sys.executable, u"-X", u"utf8",
                        os.path.join(_R, "_work", "probe186a.py")],
                       capture_output=True, cwd=_R, env=env)
    out = p.stdout.decode("utf-8", "replace")
    rows = []
    if os.path.exists(tsv):
        with io.open(tsv, encoding="utf-8", newline="") as fh:
            rows = list(csv.DictReader(fh, delimiter=chr(9)))
        os.remove(tsv)
    os.rmdir(td)
    m = re.search(u"逐字宣稱 (\\d+) 枚＝full (\\d+)＋ellipsis (\\d+)＋miss (\\d+)", out)
    meta = re.search(u"凡例非例豁免 (\\d+)", out)
    counts = {k: sum(1 for r in rows if r[u"狀態"] == k)
              for k in (u"full", u"ellipsis", u"miss", u"partial", u"outer")}
    summary = tuple(int(x) for x in m.groups()) if m else (-1, -1, -1, -1)
    return p.returncode, out, rows, counts, summary, int(meta.group(1)) if meta else -1


raw = io.open(HP.SRC, "rb").read()
T = raw.decode("utf-8")
L = T.split(NL)
SHA = sha(raw)
bak = HP.bakpath(u"r186a")
braw = io.open(bak, "rb").read()
B = braw.decode("utf-8").split(NL)
apx = hlpara.apx_of(L)
cen = hlpara.census(L, apx)
ledraw = io.open(LP, "rb").read()
led = ledraw.decode("utf-8")
i186 = led.find(u"## 第 186 輪")
E = led[i186:] if i186 >= 0 else u""

print(u"== 甲・今產物實量 ==")
chk(u"今量指紋", len(raw) == 907293 and SHA == u"e274ddb27df4" and len(L) == 6848,
    u"%d B・sha %s・%d 行" % (len(raw), SHA, len(L)))
chk(u"CRLF", T.count(chr(13)) == T.count(chr(10)) == 6847,
    u"CR %d・LF %d" % (T.count(chr(13)), T.count(chr(10))))
chk(u"章案附錄", sum(1 for x in L if re.match(u"^# 第[一二三四五六七八九十]+章", x)) == 21
    and sum(1 for x in L if x.startswith(u"#### 案例")) == 129
    and apx + 1 == 6234 and len(L) - apx == 615,
    u"章 21・案 129・附錄 L6234／615 行")
ov = [(c, n) for c, n in cen if c > 320 and u"十一條如次" not in L[n - 1]]
chk(u"印面段落", len(cen) == 2644 and not ov, u"%d 段・逾320 %s" % (len(cen), ov))

print(u"\n== 乙・刀前刀後八行 ==")
chk(u"刀前指紋", len(braw) == 907372 and sha(braw) == u"c270acf87f29" and len(B) == 6848,
    u"%d B・sha %s・%d 行" % (len(braw), sha(braw), len(B)))
diff = [i + 1 for i, (a, b) in enumerate(zip(B, L)) if a != b]
chk(u"diff 恰八行", diff == [1158, 1463, 2239, 3140, 3827, 3919, 3922, 4042], u"%s" % diff)
M = set(_simpmap.MAP) | set(_simpdict.MAP)
for n in diff:
    s = L[n - 1]
    mh = [c for c in s if c in M]
    bal = all(s.count(a) == s.count(b) for a, b in ((u"「", u"」"), (u"『", u"』"), (u"（", u"）")))
    chk(u"L%d 形制" % n, not mh and bal and s.count(u"**") % 2 == 0,
        u"MAP %s・引號括號平衡 %s・粗體 %d" % (mh, bal, s.count(u"**")))

print(u"\n== 丙・前後普查 ==")
rc0, out0, rows0, cnt0, sum0, meta0 = audit(bak)
rc1, out1, rows1, cnt1, sum1, meta1 = audit()
chk(u"刀前普查", rc0 == 0 and sum0 == (701, 664, 18, 19)
    and cnt0[u"partial"] == 6 and cnt0[u"outer"] == 400 and meta0 == 7,
    u"%s｜partial %d・outer %d・meta %d" % (sum0, cnt0[u"partial"], cnt0[u"outer"], meta0))
chk(u"刀後普查", rc1 == 0 and sum1 == (704, 671, 18, 15)
    and cnt1[u"partial"] == 5 and cnt1[u"outer"] == 400 and meta1 == 7,
    u"%s｜partial %d・outer %d・meta %d" % (sum1, cnt1[u"partial"], cnt1[u"outer"], meta1))
max0 = max([len(r[u"缺口"]) for r in rows0 if r[u"狀態"] == u"ellipsis"] or [0])
max1 = max([len(r[u"缺口"]) for r in rows1 if r[u"狀態"] == u"ellipsis"] or [0])
chk(u"巨缺口除", max0 == 87771 and max1 == 804, u"%d→%d" % (max0, max1))
TERMS = {
    (u"707", u"開、遮、持、犯"), (u"762", u"制戒因緣（Nidāna）"),
    (u"848", u"遮止、阻攔、預防"), (u"893", u"飲酒戒"),
    (u"1034", u"極惡、斷頭、不可悔"), (u"1060", u"動態雷達"),
    (u"1151", u"結戒十句義"), (u"1256", u"終極無崩潰系統"),
    (u"5901", u"成癮性演算法"), (u"5942", u"自我耗損理論（Ego Depletion）"),
    (u"5993", u"靈性逃避（Spiritual Bypassing）"), (u"6054", u"系統工程問題"),
    (u"6115", u"透明度原則（Transparency）"),
}
GLYPH = {
    (u"6794", u"若比丘尼，度他與童男男子相敬愛、愁憂瞋恚女人受具足戒，波逸提。"),
    (u"6794", u"若比丘尼，知女人與童男男子相敬愛、愁憂瞋恚女人，度令出家受具足戒者，波逸提。"),
}
miss1 = {(r[u"行"], r[u"淨文"]) for r in rows1 if r[u"狀態"] == u"miss"}
chk(u"15 豁免點名", miss1 == TERMS | GLYPH, u"術語 %d・組字 %d・意外 %s"
    % (len(TERMS), len(GLYPH), sorted(miss1 - TERMS - GLYPH)))
sentence_gap, glyph_false = [], []
for r in rows1:
    if r[u"狀態"] == u"full":
        if sum(r[u"原檔跨度"].count(c) for c in u"。！？") > sum(r[u"淨文"].count(c) for c in u"。！？"):
            sentence_gap.append(r[u"行"])
        if u"[" in r[u"原檔跨度"] and u"[" not in r[u"淨文"]:
            glyph_false.append(r[u"行"])
chk(u"跨句與組字假綠", sentence_gap == [u"3859", u"4110", u"5395"] and not glyph_false,
    u"句末差 %s・未定組字改字 %s" % (sentence_gap, glyph_false))

print(u"\n== 丁・組字與器盲 ==")
rawglyph = next(t for _f, t, _n, _m in CS.FILES if u"愁憂[真/心]恚女人受具足戒" in t)
chk(u"整句 norm 同口徑", _tk.norm(u"愁憂[真/心]恚女人受具足戒")
    == _tk.norm(u"愁憂瞋恚女人受具足戒") == u"愁憂瞋恚女人受具足戒",
    u"[真/心]→瞌")
chk(u"corpslice 已知盲", CS.slice_raw(u"愁憂瞋恚女人受具足戒")[0] is None
    and u"[真/心]" in rawglyph,
    u"逐字元建圖查無，原檔實有組字碼")
chk(u"書有組字成例", u"[真/心]" in L[6241] and u"瞋" in L[6241]
    and u"無正字可折" in L[6241], u"L6242")

print(u"\n== 戊・八行舊形除 ==")
OLD = [
    u"世尊爾時以此因緣集比丘僧……無數方便呵責已",
    u"瞻病者厭患，與非所應食令斷命",
    u"此癡人多種有漏處，最初犯戒。自今已去，與比丘結戒……若比丘斷僧物",
    u"僧伽藍內，著一重革屣",
    u"佛答：**「聽。**」",
    u"暗中給予病僧不宜食用的有害飲食",
]
for s in OLD:
    chk(u"舊形 0｜%s" % s[:24], s not in T, u"全檔")

print(u"\n== 己・八張驗收單 ==")
EXP = {u"verify172": 43, u"verify180": 25, u"verify181": 21, u"verify182": 24,
       u"verify183": 23, u"verify184": 32, u"verify185": 31, u"verify186": 20}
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
chk(u"八單合計 219", TOT == 219, u"%d 目" % TOT)
chk(u"verify186 三植負測", u"負測三植俱逮" in outs[u"verify186"]
    and u"3/3" in outs[u"verify186"] and u"負測不誤傷" in outs[u"verify186"],
    u"三植各一點名")

print(u"\n== 庚・32 尺自跑 ==")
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
chk(u"產物舊於正本", all(x < bstamp for x in stamps),
    u"產 %s｜源 %s" % (u"／".join(x.strftime(u"%m-%d %H:%M") for x in stamps),
                      bstamp.strftime(u"%m-%d %H:%M")))
BUILDS, DATED = [], []
for m in re.finditer(u"^## 第 (\\d+) 輪(.*)$", led, re.M):
    n, rest = int(m.group(1)), m.group(2)
    if rest.startswith(u"補・印面重建"):
        BUILDS.append(n)
    elif rest.startswith(u"（2026-"):
        DATED.append(n)
built = max(BUILDS) if BUILDS else 0
JILEI = [n for n in DATED if n > built]
chk(u"積輪由輪條實算", built == 183 and JILEI == [184, 185, 186],
    u"末次重建 %d｜其後 %s｜積輪 %d" % (built, JILEI, len(JILEI)))

print(u"\n== 壬・待推 ==")
g = subprocess.run([u"git", u"rev-list", u"--count", u"origin/main..HEAD"],
                   capture_output=True, cwd=_R)
NPUSH = int(g.stdout.decode().strip() or u"-1")
chk(u"待推筆數", NPUSH in (16, 18), u"%d 筆（入帳前 16・兩提交後 18）" % NPUSH)

print(u"\n== 癸・帳文之數對合 ==")
chk(u"帳有 186 節", i186 >= 0 and led.count(u"## 第 186 輪") == 1,
    u"L%s" % (led[:i186].count(NL) + 1 if i186 >= 0 else u"—"))
chk(u"帳全 LF", led.count(chr(13)) == 0, u"CR 0・LF %d" % led.count(chr(10)))
CLAIMS = [
    (u"907,293 B", len(raw) == 907293), (u"e274ddb27df4", SHA == u"e274ddb27df4"),
    (u"907,372 B", len(braw) == 907372), (u"c270acf87f29", sha(braw) == u"c270acf87f29"),
    (u"704", sum1[0] == 704), (u"219", TOT == 219), (u"積輪 3", len(JILEI) == 3),
    (u"87,771", max0 == 87771), (u"804", max1 == 804), (u"L3922", 3922 in diff),
    (u"r186e", os.path.exists(os.path.join(_R, "_work", "fix186e.py"))),
]
for s, truth in CLAIMS:
    chk(u"帳稱 %s" % s, truth and s in E, u"數實 %s・帳內 %s"
        % (u"合" if truth else u"不合", u"有" if s in E else u"無"))
for fn in (u"fix186a.py", u"fix186b.py", u"fix186c.py", u"fix186d.py", u"fix186e.py",
           u"probe186a.py", u"probe186b.py", u"verify186.py"):
    pth = os.path.join(_R, "_work", fn)
    good = os.path.exists(pth)
    if good:
        ast.parse(io.open(pth, encoding="utf-8", newline="").read())
    chk(u"器 %s" % fn, good, u"ast OK" if good else "缺")
hits = sorted({c for c in E if c in M})
chk(u"帳文簡形只引證", hits == [u"义", u"宁"], u"%s" % hits)

print(u"\n== 第 186 輪帳文覆核：%d 合・%d 不合 ==" % (len(OK), len(BAD)))
if BAD:
    print(u"不合者：%s" % BAD)
sys.exit(1 if BAD else 0)
