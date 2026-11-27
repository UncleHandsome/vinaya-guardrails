# -*- coding: utf-8 -*-
"""第 188 輪・鏡像／多棱鏡盲側落地覆核（量產物，非量刀）。

管轄：23 鏡＋4 面之 106 枚引文；三枚錯部引號 L2963／L4222。
全鏡像：mirror 48 full＋22 exempt＝70；prism 36 full；miss／unrouted／empty 俱 0。
負測：三植各一子進程，一點名零旁及；HULAN_SRC 指副本，HL188_NEG_CHILD 防遞歸。
用法：python -X utf8 _work/verify188.py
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
CHILD = bool(os.environ.get("HL188_NEG_CHILD"))
T = HP.text()
L = T.split(NL)
OK, BAD = [], []
EXEMPT = {
    (u"波羅夷羯磨", u"波羅夷羯磨"), (u"波羅夷羯磨", u"波羅夷戒"),
    (u"波羅夷羯磨", u"不復成比丘"), (u"似人與人", u"人"), (u"似人與人", u"似人"),
    (u"五賊之最", u"最上大賊"), (u"五賊之最", u"最大賊"), (u"反教調象", u"調達"),
    (u"忽起長者", u"數數食"), (u"單提補遺二條", u"迴與餘人"),
    (u"九種得施", u"得施"), (u"孝養父母", u"重罪"),
    (u"廁坑一肘", u"生草"), (u"廁坑一肘", u"看牆外"),
    (u"七百集法", u"跋闍子"), (u"七百集法", u"跋耆"),
    (u"七百集法", u"行十事"), (u"七百集法", u"十非法"),
    (u"隨方毘尼", u"此形在此律 0 見"),
}


def chk(tag, cond, detail=u""):
    (OK if cond else BAD).append(tag)
    print(u"  %s %s｜%s" % (u"✓" if cond else u"✗", tag, detail))


def line(n):
    return L[n - 1]


def row(sub):
    return next(i + 1 for i, x in enumerate(L) if sub in x)


def run_probe():
    td = tempfile.mkdtemp(prefix=u"hl188audit_")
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


print(u"== 甲・形制與全域不變量 ==")
chk(u"行數", len(L) == HS.EXPECTED_LINES, u"%d 行" % len(L))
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
chk(u"鏡像形制仍在", u"引號與粗體相合" in line(73) and u"化地部鏡像" in line(82),
    u"L73／L82")

print(u"\n== 乙・三引號歸位 ==")
chk(u"①斷僧物改四分引號", u"《四分律》以捨墮第三十『斷僧物而自入己』" in line(row(u"《四分律》以捨墮第三十『斷僧物而自入己』"))
    and u"《四分律》以捨墮第三十「斷僧物而自入己」" not in T,
    u"斷僧物鏡")
chk(u"②摩觸界改四分引號", u"本律作『腋已下、膝已上』" in line(row(u"【化地部鏡像·摩觸之界與滿八】"))
    and u"本律作「腋已下、膝已上」" not in T,
    u"摩觸界鏡")
chk(u"③八事改四分引號", u"本律云『犯此八事故』" in line(row(u"本律云『犯此八事故』"))
    and u"本律云「犯此八事故」" not in T,
    u"八事鏡")

print(u"\n== 丙・嚴格普查 ==")
rc, out, rows = run_probe()
kind_counts = {}
canon_counts = {}
for r in rows:
    kind_counts.setdefault(r[u"類"], {}).setdefault(r[u"狀態"], 0)
    kind_counts[r[u"類"]][r[u"狀態"]] += 1
    canon_counts.setdefault(r[u"部"], {}).setdefault(r[u"狀態"], 0)
    canon_counts[r[u"部"]][r[u"狀態"]] += 1
exempt_rows = {(r[u"題"], r[u"引文"]) for r in rows if r[u"狀態"] == u"exempt"}
bad = [r for r in rows if r[u"狀態"] in (u"miss", u"unrouted", u"empty")]
global_ok = (rc == 0 and len(rows) == 106
             and kind_counts == {u"mirror": {u"full": 48, u"exempt": 22},
                                 u"prism": {u"full": 36}}
             and canon_counts == {u"四分": {u"full": 16, u"exempt": 5},
                                  u"五分": {u"full": 44, u"exempt": 17},
                                  u"十誦": {u"full": 8}, u"僧祇": {u"full": 7},
                                  u"根有": {u"full": 4}, u"巴利": {u"full": 5}}
             and exempt_rows == EXEMPT and not bad)
chk(u"全鏡像普查", global_ok,
    u"%d 枚｜mirror %s｜prism %s｜miss／未路由／空 %d"
    % (len(rows), kind_counts.get(u"mirror"), kind_counts.get(u"prism"), len(bad)))
print(u"  22 豁免點名｜鍵 %d・記錄 %d" % (
    len(EXEMPT), sum(1 for r in rows if r[u"狀態"] == u"exempt")))

print(u"\n== 丁・既有兩尺 ==")
if not CHILD:
    for name in (u"wufenchk", u"pentachk"):
        p = subprocess.run([sys.executable, u"-X", u"utf8", os.path.join(_R, "_work", name + u".py")],
                           capture_output=True, cwd=_R)
        chk(name, p.returncode == 0, u"rc %d" % p.returncode)
else:
    print(u"  （負測子進程：既有兩尺不重跑，免旁及）")

print(u"\n== 戊・負測（三植各一子進程）==")
if CHILD:
    print(u"  （子進程：跳過負測，防遞歸）")
else:
    NEG = [
        (u"全鏡像普查", row(u"【化地部鏡像·舉重不取】"), u"若舉時重，不應取", u"必不是一句真話之詞"),
        (u"②摩觸界改四分引號", row(u"【化地部鏡像·摩觸之界與滿八】"), u"本律作『腋已下、膝已上』", u"作『腋已下、膝已上』"),
        (u"全鏡像普查", row(u"【化地部鏡像·波羅夷羯磨】"), u"「不復成比丘」", u"『不復成比丘也』"),
    ]
    results = []
    for tag, n, old, new in NEG:
        assert line(n).count(old) == 1 and T.count(old) == 1, u"負測錨不唯一 L%d" % n
        td = tempfile.mkdtemp(prefix=u"hl188neg_")
        cp = os.path.join(td, os.path.basename(HP.SRC))
        io.open(cp, "wb").write(T.replace(old, new, 1).encode("utf-8"))
        e = dict(os.environ, HULAN_SRC=cp, HL188_NEG_CHILD=u"1")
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

print(u"\n== 第 188 輪落地覆核：%d 合・%d 不合 ==" % (len(OK), len(BAD)))
if BAD:
    print(u"不合者：%s" % BAD)
print(u"全書 %d 行｜鏡像／稜鏡引文 %d｜附錄起 L%d｜案例 129｜章 21" % (len(L), len(rows), apx + 1))
sys.exit(1 if BAD else 0)
