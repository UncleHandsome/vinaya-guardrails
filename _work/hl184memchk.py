# -*- coding: utf-8 -*-
"""第 184 輪·帳文之事實覆核（唯讀）：mem184 所引之行號與計數，逐條向今產物・備份・語料取證。

立此器之由：帳文初稿多處行號與計數乃憑記憶而書，依「數不可自證即不報」之戒，入帳前須逐條量過。
不合者印其今形，由我改帳，不改書。
判式須與原器同：靶點欄用 probe184f 之 HEAD（行首 `**【防禦靶點】`），
不可以「全行含此字串」為判——L1070 乃編號語義之宣告文，非靶點欄，含之即多一欄而諸數俱漂移。
用法：python -X utf8 _work/hl184memchk.py
"""
import io
import os
import re
import sys

_R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, _R)
sys.path.insert(1, os.path.join(_R, "_work"))
import hulan_path as HP
import hlpara
from corpslice import FILES

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
NL = u"\r\n"
t = HP.text()
L = t.split(NL)
print(u"正本 %d 行・%d B" % (len(L), len(t.encode("utf-8"))))

HEAD = re.compile(u"^\\s*(?:\\*\\s*)?\\*\\*【防禦靶點】")
tgt = [i for i, l in enumerate(L, 1) if HEAD.match(l)]
naive = [i for i, l in enumerate(L, 1) if u"【防禦靶點】" in l]
print(u"靶點欄（HEAD 判）%d｜全行含字串者 %d｜其差 %s" % (
    len(tgt), len(naive), [n for n in naive if n not in tgt]))

print(u"\n== 甲・L1070 編號語義宣告之全文 ==")
print(L[1069])
print(u"  其中第N重之提及：%s" % re.findall(u"第[一二三四五]重", L[1069]))

print(u"\n== 乙・帳文所引之行號（印其今形首 88 字）==")
for n in (918, 1106, 1158, 1184, 1207, 1209, 1213, 1241, 1258, 1259, 1261,
          1794, 2032, 2829, 2831, 2994, 4815, 5950):
    print(u"  L%-5d｜%s" % (n, L[n - 1][:88]))

print(u"\n== 丙・第四章五維之實題 ==")
for i in range(1184, 1246):
    if L[i - 1].startswith(u"#### 維度"):
        print(u"  L%-5d｜%s" % (i, L[i - 1]))

print(u"\n== 丁・十句義之原文詞於靶點語之次數 ==")
m = re.search(u"集十句義：(.+?)』", L[1157])
print(u"  L1158 之十句：%s" % (m.group(1)[:200] if m else u"（未取）"))
words = []
for n in tgt:
    words += [s for s in re.findall(u"【([^【】]+)】", L[n - 1]) if s != u"防禦靶點"]
print(u"  靶點語 %d｜去重 %d" % (len(words), len(set(words))))
for w in (u"攝取於僧", u"令僧歡喜", u"令僧安樂", u"未信者信", u"已信者", u"難調者",
          u"慚愧者", u"有漏", u"正法久住", u"梵行", u"息世譏嫌", u"少欲知足", u"和合"):
    hit = [x for x in words if w in x]
    print(u"  %-6s %d 語%s" % (w, len(hit), (u"｜" + u"／".join(hit[:2])[:70]) if hit else u""))

print(u"\n== 戊・全書計數：刀前（備份）vs 刀後（今）==")
bk = HP.bakpath(u"r184a")
old = io.open(bk, encoding="utf-8").read() if os.path.exists(bk) else u""
print(u"  備份 %s（%d B）" % (os.path.basename(bk), len(old.encode("utf-8"))))
for w in (u"支陀國", u"編髮梵志", u"菴婆羅村", u"洴沙王", u"瓶沙王", u"低前額葉",
          u"百萬分之一秒", u"唯一使命", u"直接下線", u"本書之推", u"盜戒之延伸", u"居士生慢",
          u"客房里", u"起殺心斷其命", u"我今天要吃雜味美食", u"流血流汗", u"七日藥與烏鳥鳴喚"):
    print(u"  %-12s 刀前 %d → 刀後 %d" % (w, old.count(w), t.count(w)))

print(u"\n== 己・語料計數 ==")
for w in (u"菴婆羅果", u"菴婆羅", u"菴婆羅村", u"庵婆羅", u"無病自為", u"洴沙王", u"瓶沙王"):
    per = {}
    for f, raw, nrm, mp in FILES:
        c = nrm.count(w)
        if c:
            per[f] = c
    print(u"  %-8s 全語料 %d｜%s" % (w, sum(per.values()), per))

print(u"\n== 庚・受改八行之段長（hlpara.census・含連綴豁免）==")
apx = hlpara.apx_of(L)
cen = hlpara.census(L, apx)
d = dict((n, c) for c, n in cen)
for n in (903, 2202, 2208, 2530, 2784, 2786, 3922, 4916):
    if n in d:
        print(u"  L%-5d｜%d 字（段首）" % (n, d[n]))
    else:
        owner = [ln for c, ln in cen if ln <= n]
        print(u"  L%-5d｜非段首，屬 L%d 之段（%d 字）" % (
            n, owner[-1] if owner else 0, d.get(owner[-1], 0) if owner else 0))
ov = [(c, n) for c, n in cen if c > 320]
print(u"  印面段落 %d｜逾 320 者 %d %s" % (len(cen), len(ov), ov))
for c, n in ov:
    print(u"    豁免之判：L%d 含『十一條如次』＝%s" % (n, u"十一條如次" in L[n - 1]))
print(u"  附錄起 L%d" % (apx + 1))

print(u"\n== 辛・受改三行之所屬印面段（以 hlpara.blocks 取區間）==")
for a, b in hlpara.blocks(L, apx):
    for n in (903, 2784, 3922):
        if a + 1 <= n <= b:
            print(u"  L%d 屬段 L%d〜L%d（%d 字）｜段首：%s" % (
                n, a + 1, b, hlpara.cn(u"".join(x.strip() for x in L[a:b])), L[a][:52]))
for n in (903, 2784, 3922):
    if not any(a + 1 <= n <= b for a, b in hlpara.blocks(L, apx)):
        print(u"  L%d 不在任何散文段（行首：%s）" % (n, L[n - 1][:24]))

print(u"\n== 壬・掛『第N重』之 80 欄：其掛名有無點名根本戒 ==")
JIE = (u"婬", u"淫", u"盜", u"殺", u"妄語")
hang = [n for n in tgt if re.search(u"第[一二三四]重", L[n - 1])]
named, unnamed = [], []
for n in hang:
    spans = [s for s in re.findall(u"【([^【】]+)】", L[n - 1]) if re.search(u"第[一二三四]重", s)]
    ok = [s for s in spans if any(k in s for k in JIE)]
    (named if ok and len(ok) == len(spans) else unnamed).append((n, spans))
print(u"  掛重戒之欄 %d｜每掛名俱點名根本戒者 %d｜有未點名者 %d" % (
    len(hang), len(named), len(unnamed)))
print(u"  未點名者逐欄（此即 L1070 所謂『各就地立名』之候選）：")
for n, spans in unnamed:
    ch = max([i for i in range(1, n) if L[i - 1].startswith(u"# 第")], default=0)
    print(u"    L%-5d｜%s｜%s" % (n, L[ch - 1][2:14] if ch else u"（無章）",
                                 u"／".join(spans)[:96]))
print(u"  按章之分布（掛重戒之 80 欄）：")
byc = {}
for n in hang:
    ch = max([i for i in range(1, n) if L[i - 1].startswith(u"# 第")], default=0)
    k = L[ch - 1][2:16] if ch else u"（無章）"
    byc[k] = byc.get(k, 0) + 1
for k, v in sorted(byc.items(), key=lambda x: -x[1]):
    print(u"    %-22s %d" % (k, v))

print(u"\n== 癸・二器之縫：probe184b 法源判 44 無法源 vs probe184f 戒文行數判 45 ==")
# 取 probe184b 之 ROWS 為法源（抑其 stdout），不另抄其判式——抄本即債。
import contextlib
import runpy


class _Quiet(io.StringIO):
    # probe184b 自行 reconfigure stdout；StringIO 無此法，故補一 noop。
    def reconfigure(self, **kw):
        pass


_buf = _Quiet()
with contextlib.redirect_stdout(_buf):
    _G = runpy.run_path(os.path.join(_R, "_work", "probe184b.py"))
ROWS = _G["ROWS"]
noW = [r for r in ROWS if r["nwen"] == 0]
hasW = [r for r in ROWS if r["nwen"] > 0]
a = sum(1 for r in noW if r["src"] == u"（無法源）")
b = sum(1 for r in noW if r["src"] == u"律制")
c = sum(1 for r in hasW if r["src"] == u"律制")
d = sum(1 for r in hasW if r["src"] == u"戒文")
e = sum(1 for r in hasW if r["src"] == u"（無法源）")
print(u"  無戒文行之欄 %d＝無法源 %d＋律制 %d" % (len(noW), a, b))
print(u"  有戒文行之欄 %d＝戒文得罪級 %d＋改取律制 %d＋戒文無罪級詞 %d" % (len(hasW), d, c, e))
print(u"  故法源之總帳：戒文 %d・律制 %d・無法源 %d（%d＋%d）＝%d" % (
    d, b + c, a + e, a, e, d + b + c + a + e))
assert len(noW) == a + b and len(hasW) == d + c + e
assert d + b + c + a + e == len(ROWS) == 134
assert (d, b + c, a + e) == (87, 3, 44), u"與 probe184b 之宣稱不合"
print(u"  ✓ 二器之數異而實同：45＝『無戒文行』之欄，44＝『無罪級法源』之欄；")
print(u"    其差 1＝%d（無戒文行而【律制】自帶罪級）−%d（有戒文行而其文無罪級詞）" % (b, e))
assert len(noW) - (a + e) == b - e
print(u"  又：有戒文行而其文無罪級詞者 %d 欄（此二欄亦入無法源）：" % e)
for r in hasW:
    if r["src"] == u"（無法源）":
        print(u"    L%-5d｜%s｜戒文 %d 行｜%s" % (r["line"], r["chap"], r["nwen"], r["case"][:44]))
lz = [r["line"] for r in ROWS if r["src"] == u"律制"]
print(u"  律制為法源者 %d 欄 %s（帳稱 3）" % (len(lz), lz))
withLU = []
for r in ROWS:
    n = r["line"]
    ci = max([i for i in range(1, n) if L[i - 1].startswith(u"#### ")], default=0)
    if any(u"【律制】" in x for x in L[ci:n - 1]):
        withLU.append(r)
print(u"  案內含【律制】之欄 %d｜其中已由戒文得罪級而不取律制者 %d" % (
    len(withLU), sum(1 for r in withLU if r["src"] == u"戒文")))