# -*- coding: utf-8 -*-
"""第 186 輪・全書逐字引文落地覆核（量產物，非量刀）。

管轄：正本全檔；八受改行 L1158／1463／2239／3827／3919／3922／4042／3140。
全書尺：依 probe186a 之同一解析器（子進程＋暫存 TSV）自印 724 枚逐字宣稱；
    691 full＋18 ellipsis＋15 豁免 miss（13 術語＋2 組字），部分重疊 5、外層強調 399、凡例非例 7。
負測：三植各跑一次子進程，須恰報一點名、零旁及；HULAN_SRC 指副本，HL186_NEG_CHILD 防遞歸。
用法：python -X utf8 _work/verify186.py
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
import corpslice as CS
import _tk

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
NL = chr(13) + chr(10)
CHILD = bool(os.environ.get("HL186_NEG_CHILD"))
T = HP.text()
L = T.split(NL)
OK, BAD = [], []


def chk(tag, cond, detail=u""):
    (OK if cond else BAD).append(tag)
    print(u"  %s %s｜%s" % (u"✓" if cond else u"✗", tag, detail))


def line(n):
    return L[n - 1]


def row(sub):
    return next(i + 1 for i, x in enumerate(L) if sub in x)


POS = {
    u"須": row(u"須提那癡人"), u"斷": row(u"若比丘斷僧物而自入己者"),
    u"屣": row(u"聽為護身、護衣、護臥具故"), u"瞻": row(u"若有欲供養我者"),
    u"敘": row(u"暗中即與非藥令命過"), u"廁": row(u"客僧／舊比丘法"),
    u"聽": row(u"彼疑，不敢為病人說法"), u"外": row(u"瞻病者厭患，即與非藥令命過"),
}
CHG = list(POS.values())


def span_between(start, end, near=None):
    aq, bq = _tk.norm(start), _tk.norm(end)
    nq = _tk.norm(near) if near else None
    for f, txt, nrm, mp in CS.FILES:
        ni = nrm.find(nq) if nq else 0
        if ni < 0:
            continue
        i = nrm.rfind(aq, 0, ni + len(nq)) if nq else nrm.find(aq)
        if i < 0:
            continue
        j = nrm.find(bq, ni + len(nq) if nq else i + len(aq))
        if j < 0:
            continue
        a, b = mp[i], mp[j + len(bq) - 1] + 1
        if b < len(txt) and txt[b] in (u"：", u":"):
            b += 1
        return f, txt[a:b]
    raise AssertionError(u"跨度查無：%s…%s" % (start, end))


def closed_q(needle):
    """Q(tail=True) 後若原檔緊接閉引號，將其一併回切。"""
    f, seg = CS.slice_raw(needle, True)
    txt = next(t for ff, t, _n, _m in CS.FILES if ff == f)
    i = txt.find(seg)
    assert i >= 0 and txt[i + len(seg)] == u"」", u"原檔下一字非閉引號"
    return seg + u"」"


q1158 = span_between(u"爾時世尊無數方便呵責已", u"欲說戒者當如是說", u"須提那癡人")[1]
q1158 = q1158.replace(u"「", u"『", 1) + u"』"
q2239 = CS.Q(u"若比丘斷僧物而自入己者，尼薩耆波逸提", True)
q3827 = CS.Q(u"聽為護身、護衣、護臥具故，僧伽藍內聽著一重革屣", True)
q3919a = CS.Q(u"若有欲供養我者，當供養病人", True)
q3919b = closed_q(u"瞻病者厭患，即與非藥令命過。疑，佛問言：汝以何心？答言：殺心。佛言：波羅夷")
q3919b = q3919b.replace(u"「", u"『").replace(u"」", u"』")
q4042a = CS.Q(u"不應久忍大小便")
q4042b = CS.Q(u"彼至廁外應彈指若謦咳，若有人非人令知", True)
q4042c = CS.Q(u"自今已去，為舊比丘制法，舊比丘應隨順，應作如是隨順", True)

print(u"== 甲・形制與全域不變量 ==")
chk(u"行數", len(L) == HS.EXPECTED_LINES, u"%d 行" % len(L))
chk(u"案例數", sum(1 for x in L if x.startswith(u"#### 案例")) == 129, u"129 案")
chk(u"章數", sum(1 for x in L if re.match(u"^# 第[一二三四五六七八九十]+章", x)) == 21, u"21 章")
apx = hlpara.apx_of(L)
chk(u"附錄起", apx + 1 == HS.EXPECTED_APX, u"L%d" % (apx + 1))
cen = hlpara.census(L, apx)
ov = [(c, n) for c, n in cen if c > 320 and u"十一條如次" not in L[n - 1]]
chk(u"印面段落", len(cen) == HS.EXPECTED_PARAS, u"%d 段" % len(cen))
chk(u"逾320者0", not ov, u"%s" % ov[:3])
chk(u"CRLF 自證", T.count(chr(13)) == T.count(chr(10)) == len(L) - 1,
    u"CR %d・LF %d" % (T.count(chr(13)), T.count(chr(10))))
chk(u"粗體俱偶", all(x.count(u"**") % 2 == 0 for x in L), u"全檔")
raw = io.open(HP.SRC, "rb").read()
sha = hashlib.sha256(raw).hexdigest()[:12]
print(u"  今量指紋｜%d B・sha %s（只印不硬綁，避免下輪書身後假紅）" % (len(raw), sha))

print(u"\n== 乙・八事落地 ==")
chk(u"①須提那本樁歸真", q1158 in line(POS[u"須"])
    and u"世尊爾時以此因緣集比丘僧" not in line(POS[u"須"])
    and u"爾時世尊無數方便呵責已，告諸比丘：『須提那癡人" in line(POS[u"須"]),
    u"假通式開頭除・本樁前句回切")
chk(u"②斷僧物巨缺口除", q2239 in line(POS[u"斷"])
    and u"此癡人多種有漏處" not in line(POS[u"斷"]),
    u"87771 字假相連除・只留本條戒文")
chk(u"③革屣漏聽與跨樁除", q3827 in line(POS[u"屣"])
    and u"是我所遮" not in line(POS[u"屣"])
    and u"僧伽藍內，著一重革屣" not in T,
    u"『聽著』回切・另一樁禁革屣語除")
chk(u"④瞻病兩引拆冠", q3919a in line(POS[u"瞻"]) and q3919b in line(POS[u"瞻"])
    and u"（雜犍度）" in line(POS[u"瞻"]) and u"（受戒犍度）" in line(POS[u"瞻"])
    and u"瞻病者厭患，與非所應食令斷命" not in T,
    u"跨卷兩引各冠其題・厭患樁回真")
chk(u"④b 厭患敘事歸真", u"暗中即與非藥令命過" in line(POS[u"敘"])
    and u"暗中給予病僧不宜食用的有害飲食" not in T,
    u"敘事不再混入貪利樁之非所應食")
chk(u"⑤便廁兩引拆冠", q4042a in line(POS[u"廁"]) and q4042b in line(POS[u"廁"])
    and q4042c in line(POS[u"廁"]) and u"（便廁法）" in line(POS[u"廁"])
    and u"（客僧／舊比丘法）" in line(POS[u"廁"]),
    u"原檔倒序拆開・末句補足")
chk(u"⑦瞻病混拼全檔除", CS.Q(u"瞻病者厭患，即與非藥令命過") in line(POS[u"外"])
    and u"瞻病者厭患，與非所應食令斷命" not in T,
    u"L1463 外層評語同型混拼歸真・舊形全檔 0")

print(u"\n== 丙・全書逐字普查（子進程＋暫存 TSV）==")
tmp = tempfile.mkdtemp(prefix=u"hl186audit_")
tsv = os.path.join(tmp, u"audit.tsv")
env = dict(os.environ, QUOTE_AUDIT_TSV=tsv)
p = subprocess.run([sys.executable, u"-X", u"utf8", os.path.join(_R, "_work", "probe186a.py")],
                   capture_output=True, cwd=_R, env=env)
out = p.stdout.decode("utf-8", "replace")
rows = []
if os.path.exists(tsv):
    with io.open(tsv, encoding="utf-8", newline="") as fh:
        rows = list(csv.DictReader(fh, delimiter=chr(9)))
counts = {k: sum(1 for r in rows if r[u"狀態"] == k)
          for k in (u"full", u"ellipsis", u"miss", u"partial", u"outer")}
m = re.search(u"逐字宣稱 (\\d+) 枚＝full (\\d+)＋ellipsis (\\d+)＋miss (\\d+)", out)
meta = re.search(u"凡例非例豁免 (\\d+)", out)
summary = tuple(int(x) for x in m.groups()) if m else (-1, -1, -1, -1)
meta_n = int(meta.group(1)) if meta else -1
claimed = counts[u"full"] + counts[u"ellipsis"] + counts[u"miss"]

TERMS = {
    u"開、遮、持、犯", u"制戒因緣（Nidāna）", u"遮止、阻攔、預防", u"飲酒戒",
    u"極惡、斷頭、不可悔", u"動態雷達", u"結戒十句義", u"終極無崩潰系統",
    u"成癮性演算法", u"自我耗損理論（Ego Depletion）", u"靈性逃避（Spiritual Bypassing）",
    u"系統工程問題", u"透明度原則（Transparency）",
}
GLYPH = {
    u"若比丘尼，度他與童男男子相敬愛、愁憂瞋恚女人受具足戒，波逸提。",
    u"若比丘尼，知女人與童男男子相敬愛、愁憂瞋恚女人，度令出家受具足戒者，波逸提。",
}
misses = {r[u"淨文"] for r in rows if r[u"狀態"] == u"miss"}
unexpected = {q for q in misses if q not in TERMS and q not in GLYPH}
glyph_seen = {q for q in misses if q in GLYPH}
partial_rows = [r for r in rows if r[u"狀態"] == u"partial"]
PARTIAL_KEYS = [u"那隻公羊就是沓婆摩羅子", u"闡陀為僧所舉", u"我等在宮中不得男子時",
                u"若用**毳**", u"汝**取**衣鉢"]
partial_ok = all(any(k in r[u"淨文"] for r in partial_rows) for k in PARTIAL_KEYS)
maxgap = max([len(r[u"缺口"]) for r in rows if r[u"狀態"] == u"ellipsis"] or [0])
sentence_gap = []
sentence_texts = []
glyph_false = []
for r in rows:
    if r[u"狀態"] == u"full":
        rq = sum(r[u"淨文"].count(c) for c in u"。！？")
        rr = sum(r[u"原檔跨度"].count(c) for c in u"。！？")
        if rr > rq:
            sentence_gap.append(r[u"行"])
            sentence_texts.append(r[u"淨文"])
        if u"[" in r[u"原檔跨度"] and u"[" not in r[u"淨文"]:
            glyph_false.append(r[u"行"])

SENT_KEYS = [u"有四種淨地", u"教授者八不可違法", u"若佛先所不制"]
sentence_ok = len(sentence_texts) == 3 and all(any(k in x for x in sentence_texts) for k in SENT_KEYS)
global_ok = (p.returncode == 0 and summary == (724, 691, 18, 15)
             and counts == {u"full": 691, u"ellipsis": 18, u"miss": 15,
                            u"partial": 5, u"outer": 399}
             and meta_n == 7 and not unexpected and glyph_seen == GLYPH
             and len(misses) == len(TERMS) + len(GLYPH)
             and partial_ok and maxgap <= 1000 and sentence_ok
             and not glyph_false and u"佛答：**「聽。」**" in line(POS[u"聽"]))
chk(u"全書逐字普查", global_ok,
    u"%d 枚＝%d＋%d＋%d｜部分 %d・外層 %d・非例 %d｜意外 miss %s｜巨缺口 %d"
    % (claimed, counts[u"full"], counts[u"ellipsis"], counts[u"miss"],
       counts[u"partial"], counts[u"outer"], meta_n, sorted(unexpected), maxgap))
print(u"  豁免點名｜術語 %d・組字 %d｜組字依 L6242 與 _tk 全句同口徑"
      % (len(TERMS), len(GLYPH)))
chk(u"跨句疑點僅三且已目驗", sentence_ok,
    u"%s（純標點之異）" % sentence_gap)
for f in (tsv,):
    if os.path.exists(f):
        os.remove(f)
os.rmdir(tmp)

print(u"\n== 丁・負測（三植各一子進程，須一點名零旁及）==")
if CHILD:
    print(u"  （子進程：跳過負測，防遞歸）")
else:
    NEG = [
        (u"全書逐字普查", row(u"皆以同一句開場"), u"**「多種有漏處，最初犯戒。」**", u"**「必不是一句真話之詞」**"),
        (u"④瞻病兩引拆冠", POS[u"瞻"], u"**（雜犍度）……**", u"**（受戒犍度）……**"),
        (u"全書逐字普查", POS[u"聽"], u"佛答：**「聽。」**", u"佛答：**「聽。**」"),
    ]
    results = []
    for tag, n, old, new in NEG:
        assert line(n).count(old) == 1, u"負測錨不在 L%d：%s" % (n, old[:40])
        td = tempfile.mkdtemp(prefix=u"hl186neg_")
        cp = os.path.join(td, os.path.basename(HP.SRC))
        t2 = T.replace(old, new, 1)
        io.open(cp, "wb").write(t2.encode("utf-8"))
        e = dict(os.environ, HULAN_SRC=cp, HL186_NEG_CHILD=u"1")
        q = subprocess.run([sys.executable, u"-X", u"utf8", os.path.abspath(__file__)],
                           env=e, capture_output=True, cwd=_R)
        o = q.stdout.decode("utf-8", "replace")
        reds = set(re.findall(u"✗ ([^｜]+)｜", o))
        good = q.returncode == 1 and reds == {tag}
        results.append(good)
        print(u"  %s L%d｜預期 %s｜實報 %s｜rc %d" % (
            u"逮" if good else u"失守", n, tag, sorted(reds), q.returncode))
        os.remove(cp)
        os.rmdir(td)
    chk(u"負測三植俱逮", all(results), u"%d/3" % sum(results))
    chk(u"負測不誤傷", all(results), u"每植紅名單恰一點名")

print(u"\n== 第 186 輪落地覆核：%d 合・%d 不合 ==" % (len(OK), len(BAD)))
if BAD:
    print(u"不合者：%s" % BAD)
print(u"全書 %d 行｜逐字宣稱 %d｜附錄起 L%d｜案例 129｜章 21" % (
    len(L), claimed, apx + 1))
sys.exit(1 if BAD else 0)
