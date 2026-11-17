# -*- coding: utf-8 -*-
"""第 183 輪・落地覆核（唯讀）：以 182 輪之新戒（「查無」不等於「無」）反掃丙軸 0 式宣稱。

本輪非外路報告，乃自查：取 negchk 丙軸之缺文宣稱，逐條以「條界窗＋寬軸」重量，
判其宣稱之範圍與其實測之範圍是否同粒度。所得：一案真病（蒜之『全段』），餘如實。

用法：python -X utf8 _work/verify183.py
"""
import os as _hp_os
import sys as _hp_sys

_ROOT = _hp_os.path.dirname(_hp_os.path.dirname(_hp_os.path.abspath(__file__)))
_hp_sys.path.insert(0, _ROOT)
_hp_sys.path.insert(1, _hp_os.path.join(_ROOT, "_work"))
import hulan_path as HP
import io
import re
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
T = io.open(HP.SRC, encoding="utf-8-sig").read().replace(u"\r\n", u"\n")
L = T.split(u"\n")
ok = bad = 0


def chk(tag, gone=(), want=()):
    global ok, bad
    g = [x for x in gone if x in T]
    w = [x for x in want if x not in T]
    if g or w:
        bad += 1
        print(u"✗ %s｜舊形仍在 %s｜新形未見 %s" % (tag, g, w))
    else:
        ok += 1
        print(u"✓ %s" % tag)


def flat(name):
    import glob
    f = [x for x in glob.glob(_hp_os.path.join(_ROOT, u"原文", u"*.txt")) if name in x][0]
    return re.sub(u"\\s*", u"", io.open(f, encoding="utf-8-sig", errors="replace").read())


C22 = flat(u"22-30")
C38 = flat(u"38-49")
_CF = {n: flat(n) for n in (u"01-10", u"11-21", u"22-30", u"31-37", u"38-49", u"50-60")}
CALL = u"".join(_CF.values())


def seg(txt, left, right):
    """條界窗：以左右界標切出該條之全文（界標自身不入窗）。"""
    i = txt.find(left)
    j = txt.find(right, i + len(left))
    assert i >= 0 and j > i, u"界標不中：%s / %s" % (left, right)
    return txt[i + len(left):j]


MARK = re.compile(u"\\([〇零一二三四五六七八九十百]+竟?\\)")


def seg_at(txt, anchor):
    """以本案之文為錨，取其前後最近之條界標為窗——界標之號在全檔重出（尼端兩 series），
    故不可用 find('(七十四)') 之第一見當左界（183 自犯：第一見乃扇扇案，非百歲尼禮案）。"""
    i = txt.find(anchor)
    assert i >= 0, u"錨不中：%s" % anchor
    ms = list(MARK.finditer(txt))
    left = max([m.end() for m in ms if m.end() <= i], default=max(0, i - 800))
    right = min([m.start() for m in ms if m.start() > i], default=len(txt))
    w = txt[left:right]
    assert anchor in w and len(w) < 12000, u"窗不成：%d 字" % len(w)
    return w


# ══ 甲・蒜案（真病：宣稱之範圍『全段』大於實測之範圍『因緣與呵責』）══════
chk(u"183 ①・蒜案舊形俱除（標題・全段宣稱・斷供・全城・防口）",
    gone=[u"興欲之源", u"全段隻字未及蒜之藥性或情欲", u"園主因貪無厭而斷供",
          u"引來全城譏嫌", u"防口之義在此，不在藥性。", u"園主發心布施"],
    want=[u"無厭之源（第70條）", u"律於因緣與呵責隻字未及蒜之藥性或情欲",
          u"防無厭之義在此，不在藥性；藥性之開唯在病緣，律自許之。"])
chk(u"183 ②・因緣歸真（日給五枚・入城賣蒜・拔盡・三日派定・園主譏嫌・諸尼呵責）",
    want=[u"日給比丘尼人各五枚蒜", u"趁園主入城賣蒜", u"此今日食、此明日食、此後日食",
          u"此比丘尼無有慚愧、受無厭足", u"正使檀越施與，猶應知足，況不見主而取盡",
          u"汝等云何盡拔取他蒜并並噉持去不留遺餘", u"園主還見蒜盡"])
chk(u"183 ③・開緣三開與本生入冊（律自許蒜為藥・律自說金羽之雁）",
    want=[u"或有如是病，以餅裹蒜食；若餘藥所不治，唯須服蒜差聽服；若塗瘡，不犯",
          u"以本貪愛故令金羽盡，更生白羽。今復愛故令蒜盡，更得貧窮",
          u"園主昔為金羽之雁", u"是病者之開，非謂蒜能興欲"])

# ③b・回補之句須『在律中』且落在該條所在之檔（同 182⑥b 之式）
from corpslice import slice_raw
_BACK = [u"日給比丘尼人各五枚蒜", u"此今日食、此明日食、此後日食",
         u"此比丘尼無有慚愧、受無厭足", u"正使檀越施與，猶應知足，況不見主而取盡",
         u"汝等云何盡拔取他蒜并並噉持去不留遺餘",
         u"或有如是病，以餅裹蒜食；若餘藥所不治，唯須服蒜差聽服；若塗瘡，不犯",
         u"以本貪愛故令金羽盡，更生白羽。今復愛故令蒜盡，更得貧窮", u"我若得蒜便能食"]
_miss = [x for x in _BACK if (slice_raw(x)[0] or u"").find(u"22-30") < 0]
if _miss:
    bad += 1
    print(u"✗ 183 ③b・回補之句查無或非 22-30 檔：%s" % _miss)
else:
    ok += 1
    print(u"✓ 183 ③b・回補八句俱在 22-30 檔之第70條因緣（含開緣與本生）")

# ④・負測點名真答案：開緣之藥語在律中實有——此即舊『全段未及藥性』宣稱之所以為假
_GAR = seg_at(C22, u"若比丘尼噉蒜者")
assert u"蒜園" in _GAR and u"偷羅難陀" in _GAR
_yao = [m.start() for m in re.finditer(u"藥", _GAR)]
if u"全段隻字未及" in T or not _yao or u"若餘藥所不治" not in _GAR:
    bad += 1
    print(u"✗ 183 ④・條界窗內之藥語：%d 見（宜≥1，證舊宣稱之假）" % len(_yao))
else:
    ok += 1
    print(u"✓ 183 ④・第70條條界窗 %d 字內『藥』%d 見，即在開緣——舊『全段』宣稱之假由此點名"
          % (len(_GAR), len(_yao)))
# 情欲之缺如實：窗內欲/情之逐見須俱與蒜之興欲無涉
_want = [_GAR[max(0, m.start() - 10):m.start() + 10] for m in re.finditer(u"欲", _GAR)]
_want_ok = all(any(z in x for z in (u"欲須蒜", u"少欲知足", u"欲知", u"欲說戒")) for x in _want)
_qing = [_GAR[max(0, m.start() - 12):m.start() + 12] for m in re.finditer(u"情", _GAR)]
if not _want_ok or not _qing or any(u"愛著情篤" not in x for x in _qing):
    bad += 1
    print(u"✗ 183 ④b・情欲之軸不如實：欲 %s｜情 %s" % (_want, _qing))
else:
    ok += 1
    print(u"✓ 183 ④b・窗內『欲』%d 見俱經點名（欲須蒜／少欲知足／欲知爾時婆羅門／欲說戒），"
          u"『情』%d 見唯本生之愛著情篤（屬婆羅門，非蒜）；興・陽・辛・溫・氣俱 %d"
          % (len(_want), len(_qing), sum(_GAR.count(k) for k in (u"興", u"陽", u"辛", u"溫", u"氣"))))

# ══ 乙・餘案如實（逐條記其已搜之形與所讀之窗，免『查無即無』之覆轍）══════
chk(u"183 ⑤・草覆地：糞穢之喻查無，宣稱與其自限仍在",
    want=[u"未及糞穢；巴利律滅諍犍度亦無此喻", u"云何草覆地？不稱說罪名、罪種懺悔者是",
          u"應滅此諍猶如草覆"])
_ca = seg(C38, u"時舍衛諸比丘共諍", u"爾時世尊在拘睒彌")
assert u"應滅此諍猶如草覆" in _ca and u"結如草覆地滅諍法" in _ca
_kb = seg(C38, u"頗有犯諍以二滅滅，現前毘尼、草覆地，不用自言治耶",
          u"阿難又問：「事諍以幾滅滅？」")
assert u"云何草覆地" in _kb and u"作草覆地懺悔" in _kb
_ca2 = C38[C38.find(u"云何草覆地") - 2600:C38.find(u"云何草覆地") + 200]
_ncf = sum(len(re.findall(u"草覆", t)) for t in _CF.values())
_dirty = {}
for _t in _CF.values():
    for _m in re.finditer(u"草覆", _t):
        _w = _t[max(0, _m.start() - 1500):_m.start() + 1500]
        for _k in (u"糞", u"穢", u"臭"):
            for _mm in re.finditer(_k, _w):
                _dirty.setdefault(_k, set()).add(_w[max(0, _mm.start() - 14):_mm.start() + 14])
if any(k in _ca + _kb + _ca2 for k in (u"糞", u"穢", u"臭")) \
        or _dirty.get(u"糞") or _dirty.get(u"臭") \
        or any(u"垢穢" not in x for x in _dirty.get(u"穢", ())):
    bad += 1
    print(u"✗ 183 ⑤b・草覆地窗內竟有糞／穢／臭：%s" % _dirty)
else:
    ok += 1
    print(u"✓ 183 ⑤b・草覆地之制戒因緣窗（%d 字）・白二羯磨與定義窗（%d 字）・定義前後寬窗（%d 字）"
          u"三軸俱 0；全庫『草覆』%d 見各取±1500 窗逐軸掃：糞 %d・臭 %d・穢 %d，"
          u"其穢唯『欲令此人有犯垢穢不清淨』（覓諍事之不善），與此喻無涉"
          % (len(_ca), len(_kb), len(_ca2), _ncf,
             len(_dirty.get(u"糞", ())), len(_dirty.get(u"臭", ())), len(_dirty.get(u"穢", ()))))
chk(u"183 ⑥・林園與象王：拘睒彌段無其緣，宣稱仍在",
    want=[u"不記林園與象王之緣"])
_KD = [m.start() for m in re.finditer(u"[一-龥]{1,6}揵度第[一二三四五六七八九十]+", C38)]
_ki = C38.find(u"拘睒彌揵度第九")
_kos = C38[_ki:[x for x in _KD if x > _ki][0]]
_pi = C38.find(u"破僧揵度第十五")
_pj = [x for x in _KD if x > _pi][0]
_el = C38.find(u"雪山王右面有大池水")
_xiang = [_kos[max(0, m.start() - 20):m.start() + 20] for m in re.finditer(u"象", _kos)]
if (any(k in _kos for k in (u"林", u"園", u"樹"))
        or not (_pi < _el < _pj)
        or not all((u"調象" in x) or (u"象師" in x) or (u"野象" in x) for x in _xiang)):
    bad += 1
    print(u"✗ 183 ⑥b・拘睒彌揵度有林園，或象王本生不在破僧揵度，或象之命中有未判者：%s" % _xiang)
else:
    ok += 1
    print(u"✓ 183 ⑥b・拘睒彌揵度第九全犍度 %d 字（本地篇題作『揵度』）：林／園／樹俱 0；"
          u"『象』%d 見俱經點名——四見乃長摩納從調象師學調象（長壽王因緣），二見乃偈中之喻"
          u"（『如山頂野象』『無事如野象』）；雪山王池水之大象本生別在破僧揵度第十五（提婆達多段），"
          u"非拘睒彌之緣" % (len(_kos), len(_xiang)))
chk(u"183 ⑦・五百尼名單：歷舉其名而不標世俗位",
    want=[u"未記誰是王妃、誰是公主", u"五百比丘尼，大愛道為首"])
_names = u"大愛道比丘尼" + seg(flat(u"11-21"), u"爾時大愛道比丘尼",
                             u"，如是等五百比丘尼，大愛道為首")
_nn = _names.count(u"比丘尼")
_wq = {k: CALL.count(k) for k in (u"王妃", u"公主", u"王女", u"夫人", u"剎利")}
_wnv = {n: len(re.findall(u"王女", t)) for n, t in _CF.items() if u"王女" in t}
if any(k in _names for k in (u"妃", u"公主", u"王女", u"夫人", u"剎利", u"賤")) or _nn != 15 \
        or _wnv.get(u"11-21") or sum(_wnv.values()) != _wq[u"王女"]:
    bad += 1
    print(u"✗ 183 ⑦b・名單窗內有世俗位之標，或名數非十五：%d｜王女之分佈：%s" % (_nn, _wnv))
else:
    ok += 1
    print(u"✓ 183 ⑦b・五百尼名單窗 %d 字・實數 %d 名（大愛道・差摩・蓮華色…朱泥・婆泥），"
          u"妃／公主／王女／夫人／剎利／賤於窗內俱 0；全庫之計：王妃 %d・公主 %d・王女 %d・夫人 %d・剎利 %d"
          u"（王女之分佈 %s，俱在善行王子・月王本生與拘波羅王子段，名單所在之 11-21 檔 0 見）"
          % (len(_names), _nn, _wq[u"王妃"], _wq[u"公主"], _wq[u"王女"], _wq[u"夫人"], _wq[u"剎利"],
             u"・".join(u"%s:%d" % (k, v) for k, v in sorted(_wnv.items()))))
chk(u"183 ⑧・長老尼之心理：條界窗內無其文",
    want=[u"也未記長老尼的心理", u"律但記其事，不記其心"])
_n175 = seg_at(C22, u"聽百歲比丘尼見新受戒比丘")
assert u"起迎逆" in _n175 and u"知慚愧" in _n175
if any(k in _n175 for k in (u"辱", u"苦", u"自尊", u"療程")) or _n175.count(u"心") != 1 \
        or u"癡狂、心亂、痛惱所纏" not in _n175:
    bad += 1
    print(u"✗ 183 ⑧b・第175條窗內有心理之文（心 %d 見）｜窗首：%s"
          % (_n175.count(u"心"), _n175[:40]))
else:
    ok += 1
    print(u"✓ 183 ⑧b・第175條條界窗 %d 字（錨『聽百歲比丘尼見新受戒比丘』）：『心』%d 見即開緣成句"
          u"『癡狂、心亂、痛惱所纏』，慚 %d・愧 %d 俱在『少欲知足…知慚愧者』之成句，辱／苦／自尊／療程俱 0"
          % (len(_n175), _n175.count(u"心"), _n175.count(u"慚"), _n175.count(u"愧")))
chk(u"183 ⑨・難陀：條界窗內無王族傲慢之文",
    want=[u"律於難陀但記", u"時難陀亦懷慚愧"])
_nd = seg_at(flat(u"11-21"), u"時難陀亦懷慚愧")
assert u"短佛四指" in _nd and u"釋翅搜" in _nd
if any(k in _nd for k in (u"王族", u"戀", u"竊", u"奪", u"慢", u"傲")):
    bad += 1
    print(u"✗ 183 ⑨b・難陀窗內有心理定罪之文｜窗首：%s" % _nd[:40])
else:
    ok += 1
    print(u"✓ 183 ⑨b・難陀案條界窗 %d 字：王族／戀／竊／奪／慢／傲俱 0，"
          u"『釋』%d 見即地名釋翅搜，律但記誤認與慚愧" % (len(_nd), _nd.count(u"釋")))
chk(u"183 ⑩・音近・幕後造謠・官兵圍寺・換算四案之已搜之形俱 0",
    want=[u"不言二字音近", u"非幕後造謠", u"律不記官兵圍寺之事", u"律中不記換算"])
_z = {u"音近": CALL.count(u"音近"), u"幕後造謠": CALL.count(u"幕後造謠"),
      u"官兵": CALL.count(u"官兵"), u"圍寺": CALL.count(u"圍寺"), u"換算": CALL.count(u"換算")}
_dao = seg_at(flat(u"01-10"), u"若取五錢、若直五錢物應死")
_zhi = [_dao[max(0, m.start() - 6):m.start() + 6] for m in re.finditer(u"直", _dao)]
if any(_z.values()) or any(k in _dao for k in (u"換", u"算", u"價", u"估")) \
        or not all(u"直五錢" in x for x in _zhi):
    bad += 1
    print(u"✗ 183 ⑩b・%s｜盜戒窗內有換算之文，或『直』有未判者：%s" % (_z, _zhi[:6]))
else:
    ok += 1
    print(u"✓ 183 ⑩b・五形全庫俱 0（音近・幕後造謠・官兵・圍寺・換算）；"
          u"盜戒條界窗 %d 字內換／算／價／估俱 0，『直』%d 見俱是律自語『若直五錢』，"
          u"『錢』%d 見俱是五錢之數，非換算之文"
          % (len(_dao), len(_zhi), _dao.count(u"錢")))

# ⑪・丙軸句網之管轄須自印，且句網冊之登數與「不在句網」之數對合（183 新立之閘）
import subprocess
_env = dict(_hp_os.environ)
_env[u"PYTHONIOENCODING"] = u"utf-8"
_p = subprocess.run([sys.executable, u"-X", u"utf8", _hp_os.path.join(_ROOT, u"_work", u"negchk.py")],
                    capture_output=True, text=True, encoding=u"utf-8", env=_env, cwd=_ROOT)
_o = _p.stdout + _p.stderr
_m1 = re.search(u"丙・管轄｜0/有式帳 (\\d+) 條：其鍵在受檢『句』內者 (\\d+)・不在者 (\\d+)", _o)
_m2 = re.search(u"丙・句網冊｜登 (\\d+) 條・冊鍵俱在帳：(是|否)", _o)
if (_p.returncode != 0 or not _m1 or not _m2 or _m2.group(2) != u"是"
        or int(_m1.group(1)) != int(_m1.group(2)) + int(_m1.group(3))
        or int(_m2.group(1)) != int(_m1.group(3))):
    bad += 1
    print(u"✗ 183 ⑪・negchk rc=%d｜管轄印：%s｜句網冊印：%s"
          % (_p.returncode, _m1.group(0) if _m1 else u"（無）", _m2.group(0) if _m2 else u"（無）"))
else:
    ok += 1
    print(u"✓ 183 ⑪・negchk 綠｜0/有式帳 %s 條＝句內 %s＋句外 %s，句網冊登 %s 條與句外之數對合・冊鍵俱在帳"
          % (_m1.group(1), _m1.group(2), _m1.group(3), _m2.group(1)))

# ══ 丙・形制（產物之自證）══════════════════════════════════
_n_odd = [i + 1 for i, s in enumerate(L) if s.count(u"**") % 2]
_q = chr(0x300C) + u"**"
_nest = [i + 1 for i, s in enumerate(L)
         if any(s[:p].count(u"**") % 2 for p in [j for j in range(len(s)) if s.startswith(_q, j)])]
for tag, lst in ((u"粗體未闔", _n_odd), (u"粗體相疊", _nest)):
    if lst:
        bad += 1
        print(u"✗ 183 形制・%s 之行 %d：%s" % (tag, len(lst), lst[:6]))
    else:
        ok += 1
        print(u"✓ 183 形制・%s 之行 0" % tag)
if u"「「" in T or u"」」" in T:
    bad += 1
    print(u"✗ 183 形制・重引號見")
else:
    ok += 1
    print(u"✓ 183 形制・重引號 0")
import hlpara
cen = hlpara.census(L, hlpara.apx_of(L))
ov = [(c, n) for c, n in cen if c > 320 and u"十一條如次" not in L[n - 1]]
if ov:
    bad += 1
    print(u"✗ 183 形制・印面段落逾 320 字 %d 段 %s" % (len(ov), ov[:4]))
else:
    ok += 1
    print(u"✓ 183 形制・印面段落俱≤320 字（%d 段）" % len(cen))

# ══ 負測（覆核器自身須能紅・點名真答案）════════════════════
_fake = {u"舊標題": u"興欲之源", u"舊全段宣稱": u"全段隻字未及",
         u"舊斷供": u"園主因貪無厭而斷供", u"舊全城": u"引來全城譏嫌",
         u"舊防口": u"防口之義在此"}
hitf = [k for k, v in _fake.items() if v in T]
print(u"  負測｜五式舊形之搜：命中 %d（宜 0）%s" % (len(hitf), u"／".join(hitf) if hitf else u"俱除"))
assert len(hitf) == 0
_must = [x for x in [u"無厭之源", u"律於因緣與呵責隻字未及", u"藥性之開唯在病緣",
                     u"若餘藥所不治，唯須服蒜差聽服", u"以本貪愛故令金羽盡",
                     u"此比丘尼無有慚愧、受無厭足", u"日給比丘尼人各五枚蒜"]
         if x not in T]
assert not _must, u"負測不逮：新立之據有缺 %s" % _must
print(u"  負測｜七式新據之搜：俱見（宜俱見）")
# 真答案之負測：若開緣之藥語竟查無，則本輪之收窄無據——故以「查得」為斷，非以「報錯」為斷
assert slice_raw(u"若餘藥所不治，唯須服蒜差聽服")[0], u"負測不逮：開緣之藥語竟查無"
print(u"  負測④｜開緣藥語回切律藏：查得（宜查得——此即舊宣稱之假之真答案）")

print(u"\n== 第 183 輪落地覆核：%d 合・%d 不合" % (ok, bad))
print(u"全書 %d 行｜印面段落 %d・逾 320（除連綴豁免）%d｜附錄起 L%d｜案例 %d｜章 %d" % (
    len(L), len(cen), len(ov), hlpara.apx_of(L) + 1,
    sum(1 for s in L if s.startswith(u"#### 案例")),
    sum(1 for s in L if re.match(u"^# 第[一二三四五六七八九十]+章", s))))
sys.exit(1 if bad else 0)