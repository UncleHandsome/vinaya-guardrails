# -*- coding: utf-8 -*-
"""第 187 輪・附錄歷條總表落地覆核（量產物，非量刀）。

管轄：L6234–6706 總表戒文 366 枚＋L6404–6407 四提舍尼初制收束。
全表尺：357 full＋9 glyph＋0 ellipsis＋0 miss；356 有號＋10 未繫號＝366。
負測：三植各一子進程，一點名零旁及；HULAN_SRC 指副本，HL187_NEG_CHILD 防遞歸。
用法：python -X utf8 _work/verify187.py
"""
import csv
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

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
NL = chr(13) + chr(10)
CHILD = bool(os.environ.get("HL187_NEG_CHILD"))
T = HP.text()
L = T.split(NL)
OK, BAD = [], []
ANCHORS = {
    6404: u"若比丘，入村中自受比丘尼食食者",
    6405: u"若比丘至白衣家內食",
    6406: u"若比丘知是學家",
    6407: u"若比丘在阿蘭若",
}
GLYPH_LINES = {u"6302", u"6513", u"6514", u"6527", u"6528", u"6546", u"6559", u"6590", u"6631"}


def chk(tag, cond, detail=u""):
    (OK if cond else BAD).append(tag)
    print(u"  %s %s｜%s" % (u"✓" if cond else u"✗", tag, detail))


def line(n):
    return L[n - 1]


def initial(anchor):
    nq = _tk.norm(anchor)
    for f, txt, nrm, mp in CS.FILES:
        i = nrm.find(nq)
        if i < 0:
            continue
        a = mp[i]
        lead = txt.rfind(u"欲說戒者當如是說", 0, a)
        op = txt.rfind(u"「", 0, lead)
        cl = txt.find(u"」", lead)
        colon = txt.find(u"：", lead, cl)
        assert op >= 0 and cl >= 0 and colon >= 0
        return f, txt[colon + 1:cl]
    raise AssertionError(u"anchor 查無：%s" % anchor)


def run_probe():
    td = tempfile.mkdtemp(prefix=u"hl187audit_")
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


print(u"== 甲・形制與全域不變量 ==")
chk(u"行數", len(L) == 6848, u"%d 行" % len(L))
chk(u"案例數", sum(1 for x in L if x.startswith(u"#### 案例")) == 129, u"129 案")
chk(u"章數", sum(1 for x in L if re.match(u"^# 第[一二三四五六七八九十]+章", x)) == 21, u"21 章")
apx = hlpara.apx_of(L)
chk(u"附錄起", apx + 1 == 6234, u"L%d" % (apx + 1))
cen = hlpara.census(L, apx)
ov = [(c, n) for c, n in cen if c > 320 and u"十一條如次" not in L[n - 1]]
chk(u"印面段落", len(cen) == 2644 and not ov, u"%d 段・逾320 %s" % (len(cen), ov))
chk(u"CRLF 自證", T.count(chr(13)) == T.count(chr(10)) == len(L) - 1,
    u"CR %d・LF %d" % (T.count(chr(13)), T.count(chr(10))))
raw = io.open(HP.SRC, "rb").read()
print(u"  今量指紋｜%d B・sha %s（只印不硬綁）" % (len(raw), hashlib.sha256(raw).hexdigest()[:12]))
if not CHILD:
    bak = HP.bakpath(u"r187a")
    braw = io.open(bak, "rb").read()
    B = braw.decode("utf-8").split(NL)
    diff = [i + 1 for i, (a, b) in enumerate(zip(B, L)) if a != b]
    chk(u"diff 恰四行", diff == [6404, 6405, 6406, 6407], u"%s" % diff)
    ptr_same = all(B[n - 1].split(u"｜書中：", 1)[1] == L[n - 1].split(u"｜書中：", 1)[1]
                   for n in diff)
    chk(u"書中指標不動", ptr_same, u"四行指標逐字相同")

print(u"\n== 乙・四提舍尼只留初制 ==")
for n, anchor in ANCHORS.items():
    f, q = initial(anchor)
    s = line(n)
    ok = q in s and all(x not in s for x in (u"如是世尊與", u"比丘義如上", u"咽咽波羅提提舍尼"))
    chk(u"L%d 初制" % n, ok, u"%s｜%d 字" % (f, len(q)))
chk(u"表約仍在", u"欲說戒者當如是說" in line(6242) and u"初制原句" in line(6242),
    u"L6242")

print(u"\n== 丙・全表戒文普查 ==")
rc, out, rows = run_probe()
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
global_ok = (rc == 0 and summary == (366, 357, 0, 9, 0)
             and counts == {u"full": 357, u"ellipsis": 0, u"glyph": 9, u"miss": 0}
             and numbered == 356 and unnumbered == 10 and unq == (37, 5)
             and glyph_lines == GLYPH_LINES)
chk(u"全表戒文普查", global_ok,
    u"%d 枚＝%d＋%d＋%d＋%d｜有號 %d・未繫號 %d｜名稱 %d・說明 %d｜敘事混入 %s"
    % (len(rows), counts[u"full"], counts[u"ellipsis"], counts[u"glyph"], counts[u"miss"],
       numbered, unnumbered, unq[0], unq[1], narrative))
print(u"  九格組字點名｜%s" % sorted(glyph_lines))
chk(u"356＋10 分解", numbered == 356 and unnumbered == 10,
    u"各節別宣 356＋甲百眾學未繫號 10")

print(u"\n== 丁・負測（三植各一子進程）==")
if CHILD:
    print(u"  （子進程：跳過負測，防遞歸）")
else:
    # ① 假引文；② 把故事接回初制（仍為真連續段，故只咬初制尺）；③ 組字改字。
    l6250 = line(6250)
    op = l6250.find(u"「")
    cl = l6250.rfind(u"」", op, l6250.find(u"｜書中："))
    fake6250 = l6250[:op + 1] + u"必不是一句真話之詞" + l6250[cl:]
    q6404 = initial(ANCHORS[6404])[1]
    op4 = line(6404).find(u"「")
    cl4 = line(6404).rfind(u"」", op4, line(6404).find(u"｜書中："))
    story6404 = line(6404)[:cl4] + u"如是世尊與比丘結戒。" + line(6404)[cl4:]
    NEG = [
        (u"全表戒文普查", 6250, l6250, fake6250),
        (u"L6404 初制", 6404, line(6404), story6404),
        (u"全表戒文普查", 6302, u"25. 「若比丘先與比丘衣，後瞋恚", u"25. 「若比丘先與比丘衣，後嗔恚"),
    ]
    results = []
    for tag, n, old, new in NEG:
        assert line(n).count(old) == 1, u"負測錨不在 L%d" % n
        td = tempfile.mkdtemp(prefix=u"hl187neg_")
        cp = os.path.join(td, os.path.basename(HP.SRC))
        io.open(cp, "wb").write(T.replace(old, new, 1).encode("utf-8"))
        e = dict(os.environ, HULAN_SRC=cp, HL187_NEG_CHILD=u"1")
        p = subprocess.run([sys.executable, u"-X", u"utf8", os.path.abspath(__file__)],
                           env=e, capture_output=True, cwd=_R)
        o = p.stdout.decode("utf-8", "replace")
        reds = set(re.findall(u"✗ ([^｜]+)｜", o))
        good = p.returncode == 1 and reds == {tag}
        results.append(good)
        print(u"  %s L%d｜預期 %s｜實報 %s｜rc %d" % (
            u"逮" if good else u"失守", n, tag, sorted(reds), p.returncode))
        os.remove(cp)
        os.rmdir(td)
    chk(u"負測三植俱逮", all(results), u"%d/3" % sum(results))
    chk(u"負測不誤傷", all(results), u"每植紅名單恰一點名")

print(u"\n== 第 187 輪落地覆核：%d 合・%d 不合 ==" % (len(OK), len(BAD)))
if BAD:
    print(u"不合者：%s" % BAD)
print(u"全書 %d 行｜總表戒文 %d｜附錄起 L%d｜案例 129｜章 21" % (len(L), len(rows), apx + 1))
sys.exit(1 if BAD else 0)
