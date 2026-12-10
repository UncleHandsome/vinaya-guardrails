# -*- coding: utf-8 -*-
"""尺（scicbk）第 31 尺：以現代學科為律作證之句・無範圍之優先宣稱——須帶自限或限其範圍。

緣起：第 143 輪凡例立『科學之語』之約（此類語是本書之框架與類比，不是文獻之引證），
     約既成文，全書須有尺守之：舊例「立約而不清其反面，即成半實半虛之宣稱」（143 自犯而自查）。
     此類句向無一尺（simchk 只管喻，negchk 只管「本律無」，occchk 只管見數）。

管轄：正文區（《第一章》起至《# 附錄》止）內兩類——
     甲・**學科名**與**為證之動詞**同句共見者（一句為一宣稱）；
     丁・**無邊之優先宣稱**（人類／全人類／世界／史上 × 最早／第一次／首次／首創）——第 145 輪併入，
         其比對之業未作，故須限其範圍（文獻所見・律中・佛教・已知・古代・早期・罕其匹・之一）。
      戊・凡例自舉『全書 0 見』之形——第 155 輪併入：其句本身即含所舉之形，
          故計數須除陳稱之行；形自句中『』取（不另抄名單），本行外見數不為 0 者紅並點名。
判：甲每一命中須帶『自限之稱』（假說・類比・框架・參照・通說・同調・不必執實・迭經質疑・讀作・
    兩造的對照・本書所設・科學之語），或在 LEDGER 帳中逐條記由；未帶而未入帳者紅並點名。
    丁每一命中須含範圍之限，否則紅。帳另有二檢：①帳之原句須仍在書中（帳目陳陳，尺量不到今書）；
    ②關鍵之稱須真在該句。戊每一枚須本行外 0 見，否則紅並點名其形。
口徑：只判「同一句內」之共見，跨句不認（與 pentachk 之子目同心法——歸屬須貼身）；
     唯『自限之稱』判於**全行**（同行之「按：…」屬貼身），與命中口徑相反——兩口徑俱記於此，免後人疑其寬。
負測：植五樁——甲：無自限者須逮・帶自限者須放；丁：無邊優先與無邊最高級須逮・已限者須放；戊另植一行稱『研究顯示』全書 0 見（此形今實在凡例），須逮。
用法：python -X utf8 _work/scicbk.py [-v] [--book PATH]
"""
import io
import re
import sys

sys.path.insert(0, ".")
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
import hulan_path as HP

ARGS = sys.argv[1:]
VERBOSE = u"-v" in ARGS
BOOK = HP.SRC
if u"--book" in ARGS:
    BOOK = ARGS[ARGS.index(u"--book") + 1]

SUBJ = (u"社會學", u"心理學", u"行為科學", u"行為經濟學", u"神經科學", u"神經學", u"腦科學",
        u"認知科學", u"統計學", u"生物學", u"科學")
VERB = (u"證實", u"證明", u"驗證", u"印證", u"表明", u"註腳", u"鐵則",
        u"無可辯駁", u"不可辯駁", u"駁不倒", u"精準無比", u"銳不可當", u"研究成果")
HEDGE = (u"假說", u"類比", u"框架", u"參照", u"通說", u"同調", u"不必執實", u"迭經質疑",
         u"讀作", u"兩造的對照", u"本書所設", u"科學之語")
# 丁（第 145 輪併入）：無邊之優先宣稱（人類／全人類／世界／史上 × 最早／第一次／首次／首創）
#   須限其範圍（文獻所見・律中・佛教・已知・古代・早期・罕其匹・之一）——比較之業未作，即不可作全人稱。
PRIOR = re.compile(u"(人類|全人類|世界|史上).{0,14}(最早|第一次|首次|首創)")
#  丁之二（第 158 輪立）：無邊之最高級（人類／史上／全律藏／佛教 × 最＋形容詞）。
#  域不取「全書」：作者自排其例（全書最重・全書最沉重之類）屬書內自評，非對世界之宣稱，不閘。
PRIOR2 = re.compile(u"(人類|全人類|世界|史上|全律藏|佛教).{0,16}最[危險深沉隱蔽重要偉大完整精彩沉重深刻嚴頂]")
SCOPE = (u"文獻", u"律中", u"佛教", u"已知", u"書中", u"古代", u"早期", u"罕", u"所見", u"之一", u"稀見")

# 帳：句首之穩固片段｜記由（此形不是以學科為律作證，或已帶自限而須留名）
LEDGER = []
if VERBOSE:
    pass

SENT = re.compile(u"[。\uFF1F\uFF01\uff1b;\n]")


def sentences(line):
    return [s for s in SENT.split(line) if s.strip()]


def hits(lines, upto):
    out = []
    for i, s in enumerate(lines[:upto]):
        for seg in sentences(s):
            if any(k in seg for k in SUBJ) and any(v in seg for v in VERB):
                out.append((i + 1, seg.strip(), any(h in s for h in HEDGE)))
    return out


def priors(lines, upto):
    out = []
    for i, s in enumerate(lines[:upto]):
        for seg in sentences(s):
            if PRIOR.search(seg) or PRIOR2.search(seg):
                out.append((i + 1, seg.strip(), any(v in seg for v in SCOPE)))
    return out


# 戊（第 155 輪立）：凡例自舉「全書 0 見」之形——此類宣稱最易自犯（其句本身即含該形），
#   故計數須除陳稱之行；形自句中『』取，不另抄名單。
#   立此之由：155 以寬表覆掃，逮凡例『科學之語』款作「諸形在本書凡 0 見」而三形即見於本款，
#   今其句已改作「除本款自舉之外全書 0 見」——改約之後，約須有守。
QF = re.compile(u"『([^』”]{2,14})』")


def selfzero(lines):
    """回 [(行, 形, 本行外之見數)]：以『X』自舉而稱「全書／本書 0 見」者。
       句為界（非行為界）：155 之實測——同一行別句之『護欄一塊磚都不能拆』曾被誤取，
       其句非 0 見之宣稱，行級萃取即開假紅之縫。"""
    out = []
    for i, s in enumerate(lines):
        for seg in sentences(s):
            if u"0 見" not in seg or not any(k in seg for k in (u"全書", u"本書")):
                continue
            for f in QF.findall(seg.split(u"0 見")[0]):
                out.append((i + 1, f, sum(x.count(f) for j, x in enumerate(lines) if j != i)))
    return out


def dual(lines):
    """己（第 158 輪立）：凡例『雙因之讀』之約的守者——款須在，且第二十章須自標專論內因。
       約之實質（每案兩因俱陳）不可機檢，所可機檢者唯此二載體；缺其一即紅，免其約無聲而廢。"""
    want = [(u"凡例『雙因之讀』款", u"「雙因之讀」分析原則"),
            # 第 222 輪：原「本章專論內因」之灰框依審查意見刪除，自限語融入第一節過渡句。
            (u"第二十章內因自限之按", u"心理與行為語彙於此較多，乃題材聚焦所致")]
    return [name for name, key in want if not any(key in l for l in lines)]


def main():
    L = io.open(BOOK, encoding="utf-8-sig", newline=u"").read().split(u"\r\n")
    cut = next((i for i, s in enumerate(L) if s.startswith(u"# 附錄")), len(L))
    h = hits(L, cut)
    bad, reg = [], 0
    for ln, seg, hedged in h:
        key = next((k for k, _y in LEDGER if k in seg), None)
        if hedged:
            continue
        if key:
            reg += 1
            continue
        bad.append((ln, seg[:120]))
    # 帳目之檢：帳中之句須仍在書中（防帳腐）
    stale = [k for k, _y in LEDGER if not any(k in s for _l, s, _x in h)]
    print(u"管轄｜正文區 %d 行・學科×為證 句式 %d 句（帶自限 %d・入帳 %d・無據 %d）" % (
        cut, len(h), sum(1 for _l, _s, x in h if x), reg, len(bad)))
    if VERBOSE:
        for ln, seg, x in h:
            print(u"   L%-5d [%s] %s" % (ln, u"自限" if x else u"待判", seg[:110]))
    for k in stale:
        print(u"   ⚠ 帳目陳腐：『%s』今不在命中之內（帳須清）" % k)
    for ln, seg in bad:
        print(u"   ✗ L%-5d 無自限之稱：%s" % (ln, seg))
    pr = priors(L, cut)
    pbad = [(ln, seg) for ln, seg, scoped in pr if not scoped]
    print(u"丁｜無邊優先宣稱 %d 句（已限範圍 %d・未限 %d）" % (
        len(pr), sum(1 for _l, _s, x in pr if x), len(pbad)))
    if VERBOSE:
        for ln, seg, x in pr:
            print(u"   L%-5d [%s] %s" % (ln, u"已限" if x else u"待判", seg[:110]))
    for ln, seg in pbad:
        print(u"   ✗ L%-5d 優先而無範圍：須作『文獻所見／律中／佛教』之限：%s" % (ln, seg[:110]))
    sz = selfzero(L)
    sbad = [x for x in sz if x[2]]
    print(u"戊｜自舉『全書 0 見』之形 %d 枚（本行之外俱 0 見 %d・有見 %d）" % (
        len(sz), len(sz) - len(sbad), len(sbad)))
    if VERBOSE:
        for ln, f, n in sz:
            print(u"   L%-5d [%s] 『%s』 本行外 %d 見" % (ln, u"合" if not n else u"病", f, n))
    for ln, f, n in sbad:
        print(u"   ✗ L%-5d 自舉之形『%s』本行外尚有 %d 見：宣稱須除自舉・或改其所舉之形" % (ln, f, n))
    psz = selfzero(L + [u"（『雙因之讀』諸形，除本款自舉之外全書 0 見）"])
    caught5 = any(x[0] == len(L) + 1 and x[2] for x in psz)
    print(u"負測・戊｜植一行稱『雙因之讀』全書 0 見（此形今在凡例），逮 %s（宜逮）" % (
        u"有" if caught5 else u"未逮"))
    jbad = dual(L)
    jneg = dual([l for l in L if u"雙因之讀" not in l])
    print(u"己｜雙因之約：%s｜負測（削其款）：%s" % (
        u"款與按俱在" if not jbad else u"缺 " + u"・".join(jbad),
        u"逮" if jneg else u"未逮（尺盲）"))
    # 負測：一植必紅・一放須綠（管「判得準」，不只「報錯」）
    neg_src = (u"   社會學早已證實佛陀的戒律設計完全正確。\n"
               u"   社會學對此早有印證之說，本書讀作參照。\n"
               u"   佛陀創設了人類歷史上最早的准入審查。\n"
               u"   此為人類歷史上最早的僧團帳目之一，律文可據。\n"
               u"   此是人類歷史上最危險的制度設計。\n").split(u"\n")
    nh = hits(neg_src, 5)
    caught = sum(1 for _l, s, x in nh if not x)
    passed = sum(1 for _l, s, x in nh if x)
    npz = priors(neg_src, 5)
    ncaught = sum(1 for _l, s, x in npz if not x)
    npassed = sum(1 for _l, s, x in npz if x)
    print(u"負測｜植 5 句（甲：無據 1・自限 1｜丁：無邊優先 1・無邊最高級 1・已限 1）："
          u"逮 %d・放 %d｜逮 %d・放 %d｜%s" % (
              caught, passed, ncaught, npassed,
              u"俱合" if (caught == 1 and passed == 1 and ncaught == 2 and npassed == 1) else u"尺盲"))
    if bad or stale or pbad or sbad or jbad or not jneg or not (caught == 1 and passed == 1 and ncaught == 2 and npassed == 1 and caught5):
        print(u"判：甲待判 %d 句・丁待判 %d 句・戊病 %d 枚・己缺 %d（須自限／須限範圍／須入帳／須除自舉／須存雙因之約）" % (
            len(bad), len(pbad), len(sbad), len(jbad)))
        return 1
    print(u"判：以現代學科為律作證之句俱帶自限，優先之稱俱有範圍，自舉之形俱除本行而計（凡例『科學之語』之約有守）")
    return 0


if __name__ == u"__main__":
    sys.exit(main())
