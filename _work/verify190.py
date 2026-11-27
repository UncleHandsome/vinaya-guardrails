# -*- coding: utf-8 -*-
"""第 190 輪・現代學術著作登記落地覆核（量產物，非量刀）。

管轄：六作品・八作者・首見章次・附錄六行；產生器 AUTHOR_ANCHORS 實跑。
負測：三植各一子進程——合著者錨改字、Nudge 錯章、Atomic Habits 換幽靈鍵。
用法：python -X utf8 _work/verify190.py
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
import hulan_shape as HS
import hlpara

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
NL = chr(13) + chr(10)
CASE = os.environ.get("HL190_NEG_CASE", u"")
T = HP.text()
L = T.split(NL)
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


def run_probe():
    td = tempfile.mkdtemp(prefix=u"hl190audit_")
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


if not CASE:
    print(u"== 甲・形制與全域不變量 ==")
    chk(u"行數", len(L) == HS.EXPECTED_LINES, u"%d 行（共源）" % len(L))
    chk(u"案例數", sum(1 for x in L if x.startswith(u"#### 案例")) == 129, u"129 案")
    chk(u"章數", sum(1 for x in L if re.match(u"^# 第[一二三四五六七八九十]+章", x)) == 21, u"21 章")
    apx = hlpara.apx_of(L)
    chk(u"附錄起", apx + 1 == HS.EXPECTED_APX, u"L%d" % (apx + 1))
    cen = hlpara.census(L, apx)
    ov = [(c, n) for c, n in cen if c > 320 and u"十一條如次" not in L[n - 1]]
    chk(u"印面段落", len(cen) == HS.EXPECTED_PARAS and not ov, u"%d 段・逾320 %s" % (len(cen), ov))
    chk(u"CRLF 自證", T.count(chr(13)) == T.count(chr(10)) == len(L) - 1,
        u"CR %d・LF %d" % (T.count(chr(13)), T.count(chr(10))))
    raw = io.open(HP.SRC, "rb").read()
    print(u"  今量指紋｜%d B・sha %s（只印不硬綁）" % (len(raw), hashlib.sha256(raw).hexdigest()[:12]))

if CASE in (u"", u"author"):
    print(u"\n== 乙・產生器八作者斷言 ==")
    gsrc = io.open(os.path.join(_R, "_work", "gen_appendix.py"), encoding="utf-8", newline="").read()
    chk(u"AUTHOR_ANCHORS 在法源", u"AUTHOR_ANCHORS" in gsrc
        and all(a in gsrc for aa in AUTHORS.values() for a in aa), u"八枚作者錨俱在產生器")
    p = subprocess.run([sys.executable, u"-X", u"utf8", os.path.join(_R, "_work", "gen_appendix.py")],
                       capture_output=True, cwd=_R)
    err = p.stderr.decode("utf-8", "replace")
    chk(u"產生器實跑", p.returncode == 0, u"rc %d｜%s" % (p.returncode, err[-160:]))

if CASE in (u"", u"chapter", u"row"):
    print(u"\n== 丙・六作登記普查 ==")
    rc, out, rows = run_probe()
    bad = [r for r in rows if r[u"狀態"] != u"ok"]
    chk(u"六作登記普查", (rc == 0 if not CASE else True) and len(rows) == 6 and not bad,
        u"%d 作｜病 %s" % (len(rows), [(r[u"作品"], r[u"狀態"]) for r in bad]))
    if not CASE:
        nudge = next(r for r in rows if r[u"作品"] == u"Nudge")
        broken = next(r for r in rows if r[u"作品"] == u"Broken Windows Theory")
        chk(u"Nudge 合著者", u"理查·塞勒" in nudge[u"作者錨"] and u"卡斯·桑斯坦" in nudge[u"作者錨"]
            and not nudge[u"缺作者"], u"兩作者俱有")
        chk(u"破窗合著者", u"喬治·凱林" in broken[u"作者錨"] and u"詹姆斯·威爾遜" in broken[u"作者錨"]
            and not broken[u"缺作者"], u"兩作者俱有")
        p = subprocess.run([sys.executable, u"-X", u"utf8", os.path.join(_R, "_work", "apxchk.py")],
                           capture_output=True, cwd=_R)
        aout = p.stdout.decode("utf-8", "replace")
        chk(u"apxchk 同齡", p.returncode == 0 and u"書對器：合" in aout, u"rc %d" % p.returncode)

if not CASE:
    print(u"\n== 丁・負測（三植各一子進程）==")
    NEG = [
        (u"author", u"產生器實跑", u"卡斯·桑斯坦（Cass Sunstein", u"卡斯·桑斯坦（Cass Sunstnn"),
        (u"chapter", u"六作登記普查", u"| 理查·塞勒、卡斯·桑斯坦 | 助推 | Nudge | 第十九章 |",
         u"| 理查·塞勒、卡斯·桑斯坦 | 助推 | Nudge | 第二十章 |"),
        (u"row", u"六作登記普查", u"| 詹姆斯·克利爾 | 原子習慣 | Atomic Habits | 第十九章 |",
         u"| 詹姆斯·克利爾 | 原子習慣 | Ghost Work | 第十九章 |"),
    ]
    results = []
    for case, tag, old, new in NEG:
        assert T.count(old) == 1, u"負測錨不唯一：%s" % old
        td = tempfile.mkdtemp(prefix=u"hl190neg_")
        cp = os.path.join(td, os.path.basename(HP.SRC))
        io.open(cp, "wb").write(T.replace(old, new, 1).encode("utf-8"))
        e = dict(os.environ, HULAN_SRC=cp, HL190_NEG_CASE=case)
        p = subprocess.run([sys.executable, u"-X", u"utf8", os.path.abspath(__file__)],
                           env=e, capture_output=True, cwd=_R)
        o = p.stdout.decode("utf-8", "replace")
        reds = set(re.findall(u"✗ ([^｜]+)｜", o))
        good = p.returncode == 1 and reds == {tag}
        results.append(good)
        print(u"  %s %s｜預期 %s｜實報 %s｜rc %d" % (
            u"逮" if good else u"失守", case, tag, sorted(reds), p.returncode))
        os.remove(cp)
        os.rmdir(td)
    chk(u"負測三植俱逮", all(results), u"%d/3" % sum(results))
    chk(u"負測不誤傷", all(results), u"每植紅名單恰一點名")

print(u"\n== 第 190 輪落地覆核：%d 合・%d 不合 ==" % (len(OK), len(BAD)))
if BAD:
    print(u"不合者：%s" % BAD)
sys.exit(1 if BAD else 0)
