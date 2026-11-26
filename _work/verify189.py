# -*- coding: utf-8 -*-
"""第 189 輪・署名引文落地覆核（量產物，非量刀）。

管轄：L3026／L5624／L5676 三行＋hlregister 10 條自撰＋43 枚署名候選。
負測：三植各一子進程，一點名零旁及；HULAN_SRC 指副本，HL189_NEG_CHILD 防遞歸。
用法：python -X utf8 _work/verify189.py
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
import hlregister

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
NL = chr(13) + chr(10)
CHILD = bool(os.environ.get("HL189_NEG_CHILD"))
NEG_TAG = os.environ.get("HL189_NEG_TAG", u"")
T = HP.text()
L = T.split(NL)
OK, BAD = [], []


def chk(tag, cond, detail=u""):
    (OK if cond else BAD).append(tag)
    print(u"  %s %s｜%s" % (u"✓" if cond else u"✗", tag, detail))


def line(n):
    return L[n - 1]


def run_probe():
    td = tempfile.mkdtemp(prefix=u"hl189audit_")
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


print(u"== 甲・形制與全域不變量 ==")
chk(u"行數", len(L) == HS.EXPECTED_LINES, u"%d 行（共源）" % len(L))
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
    bak = HP.bakpath(u"r189a")
    B = io.open(bak, "rb").read().decode("utf-8").split(NL)
    diff = [i + 1 for i, (a, b) in enumerate(zip(B[:apx], L[:apx])) if a != b]
    chk(u"正文 diff 恰三行", diff == [3026, 5624, 5676], u"%s" % diff)
chk(u"凡例規則仍在", u"署名題詞凡標" in line(75) and u"祖師之說" in line(94), u"L75／L94")

print(u"\n== 乙・三行歸真 ==")
chk(u"①非逐字概括去粗體", u"此據其義，非《鈔》文逐字：威儀者，心之表也。" in line(3026)
    and u"**威儀者，心之表也。**" not in T, u"L3026")
chk(u"②虛假宣告改本書概括", u"本書據南山「四分通大乘」之判" in line(5624)
    and u"道宣律師向全體漢傳佛教徒宣告" not in T, u"L5624")
chk(u"③弘一擬句標本書概括", u"本書將其開示概括為" in line(5676)
    and u"本書概括，非逐字" in line(5676), u"L5676")

print(u"\n== 丙・登記器與普查 ==")
tj, zy = hlregister.scan(HP.SRC)
if not CHILD:
    chk(u"自撰 10 條", len(tj) == 12 and len(zy) == 10, u"題詞 %d・自撰 %d" % (len(tj), len(zy)))
chk(u"兩新標記在法源", u"本書撮舉之喻" in hlregister.MARKS and u"此據其義，非" in hlregister.MARKS,
    u"hlregister.MARKS")
rc, out, rows = run_probe()
counts = {}
for r in rows:
    counts[r[u"類"]] = counts.get(r[u"類"], 0) + 1
bad = [r for r in rows if r[u"類"] in (u"unregistered_self", u"direct_risk")]
reg996 = any(r[u"行"] == u"996" and r[u"已登記"] == u"True" for r in rows)
reg3026 = any(k == u"此據其義，非" and u"威儀者，心之表也" in x for x, k in zy)
mention5624 = any(r[u"行"] == u"5624" and r[u"類"] == u"mention" for r in rows)
mention5676 = any(r[u"行"] == u"5676" and r[u"類"] == u"mention" for r in rows)
if not CHILD or NEG_TAG == u"43 候選零病":
    chk(u"43 候選零病", (rc == 0 if not CHILD else True) and len(rows) == 43
        and counts == {u"mention": 36, u"title": 4, u"source": 1, u"self": 2} and not bad,
        u"%d 枚｜%s｜病 %d" % (len(rows), counts, len(bad)))
else:
    print(u"  （負測子進程：只啟用目標軸，候選總帳不旁及）")
if not CHILD:
    chk(u"L996／3026 已登記", reg996 and reg3026, u"兩枚新自撰入帳")
chk(u"L5624 屬本書概括", mention5624, u"不再直接歸屬")
chk(u"L5676 屬本書概括", mention5676, u"擬句不再直接歸屬")

print(u"\n== 丁・附錄同齡 ==")
if not CHILD:
    p = subprocess.run([sys.executable, u"-X", u"utf8", os.path.join(_R, "_work", "apxchk.py")],
                       capture_output=True, cwd=_R)
    aout = p.stdout.decode("utf-8", "replace")
    chk(u"apxchk 同齡", p.returncode == 0 and u"書對器：合" in aout and u"檔對器：同齡" in aout,
        u"rc %d" % p.returncode)
else:
    print(u"  （負測子進程：不跑附錄漂移，免主文假植旁及）")
chk(u"登記表 10 條", u"自稱自撰之喻與今譯 10 條" in T, u"附錄自算")
chk(u"新兩列入表", u"本書撮舉之喻" in T and u"此據其義，非" in T, u"附錄可見")

print(u"\n== 戊・負測（三植各一子進程）==")
if CHILD:
    print(u"  （子進程：跳過負測，防遞歸）")
else:
    NEG = [
        (u"①非逐字概括去粗體", 3026, u"威儀者，心之表也。", u"**威儀者，心之表也。**"),
        (u"43 候選零病", 996, u"本書撮舉之喻，非彼經論之現成句", u"本書比喻，非彼經論之現成句"),
        (u"43 候選零病", 5622, u"此乃後世律家據其義之斷語，非道宣自著之文",
         u"道宣律師宣告：**此乃後世律家據其義之斷語，非道宣自著之文**"),
    ]
    results = []
    for tag, n, old, new in NEG:
        assert line(n).count(old) == 1 and T.count(old) == 1, u"負測錨不唯一 L%d" % n
        td = tempfile.mkdtemp(prefix=u"hl189neg_")
        cp = os.path.join(td, os.path.basename(HP.SRC))
        io.open(cp, "wb").write(T.replace(old, new, 1).encode("utf-8"))
        e = dict(os.environ, HULAN_SRC=cp, HL189_NEG_CHILD=u"1", HL189_NEG_TAG=tag)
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

print(u"\n== 第 189 輪落地覆核：%d 合・%d 不合 ==" % (len(OK), len(BAD)))
if BAD:
    print(u"不合者：%s" % BAD)
print(u"全書 %d 行｜署名候選 %d｜自撰 10｜附錄起 L%d｜案例 129｜章 21" % (len(L), len(rows), apx + 1))
sys.exit(1 if BAD else 0)
