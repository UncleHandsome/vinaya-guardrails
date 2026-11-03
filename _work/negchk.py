# -*- coding: utf-8 -*-
"""第 25 尺：否定宣稱之核（negchk）——「本律無／不記」諸句，須入帳且經反查。

管轄：書中【化地部鏡像】塊內，凡以「本律」或「《四分律》」為主語而帶「無／不記／不給／不載」
      之句（一句為一宣稱）。塊外之散文不在此尺。
判：①覆蓋——每一否定宣稱須命中帳內一條；未入帳者紅（新宣稱須先取證、再入帳）。
    ②帳目——每一條之原句須仍在書中，否則紅（帳目陳陳，尺量不到今書）。
    ③反查——每一關鍵詞須①見於本書（即該【化地部鏡像】所引之五分律文，此為關鍵詞之自證：
      若鍵入之字有訛或歸簡，此處先紅）②在《四分律》語料（_tk.VINAYA）中 0 見；有見者紅並印上下文。
口徑：關鍵詞只取「此宣稱若假則必見」之形；0 見為必要之檢，非充分之證——異形之窮舉仍待目驗
      （大教：判「查無」須窮舉異形，本尺不代人作此判斷）。
乙（第 132 輪立）：多棱鏡面中以部名起而稱其「遍搜無得／未見／俱 0 見／俟考」之句，同須入帳；
    帳記其「已搜之形」，逐形反查於該部語料（須 0 見）。此目之管轄只認成套之語，
    不認句中孤立之「無」字（『無有第三人』之類戒文若入內，紅而無義）。
丙（第 153 輪立）：兩塊以外之**散文**缺文宣稱（律域詞×成套否定語同句共見），須入帳且經反查。
    触发前先剝引號內之文（款①・『』・「」）——戒文自帶之「不說」「無犯」不算宣稱；
    帳分三式：『0』形須 0 見、『有』形須≥1 見、「結」為結構式（以案段・界標・逐見目驗定讞，
    器不能自證）——三式之數一律自印，帳之強弱須可見（殭尺之誡）。
    敏感度（153 量・今管轄自印為準）：散文句 29（入帳 26・祖師之說與圖例豁免 3），
    其中真病一句（「不記其辭」——律實有其白其辭，已改），餘如實；
    另「象王」「白四羯磨」等形通部有見，只可作結構證，不可作 0 見證——此限已寫入各條量記。
丁（第 155 輪立）：以「六典」為主語之俱 0 見宣稱——形不另抄名單，自 trigger 前之『』取；
    逐形反查六部語料，任何一部有見即紅，印部名・見數・上下文。
    立此之由：丙之域詞表只收律域（本律・律文・尼端・本地…），「在本地六典語料俱 0 見」之句式
    其主語是他典集合，故丙不取——155 以寬表覆掃即由此縫漏出一句虛報（『邪定』根有實有一見，已改其句）。
    例外另立帳 LEDGER4（句片段・部名・見數之形・式・定位之形）：『獨見』須該部恰 1 見而餘五典 0 見；
    帳內句片段之「卷X有一見」以 canonvol 反查定位之形對帳——人記之卷不如器查之卷（155 自犯之卷次誤由此接住）。
用法：python -X utf8 _work/negchk.py [-v] [--negtest]
"""
import io
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, "_work"))
import hulan_path as HP
import _tk
import canonvol

ARGS = sys.argv[1:]
VERBOSE = u"-v" in ARGS
NEGTEST = u"--negtest" in ARGS
BOOK = HP.SRC
raw = io.open(BOOK, encoding="utf-8", newline=u"").read()
L = raw.split(u"\r\n")
V = _tk.VINAYA

# 帳：宣稱原句之一段（足以獨別）｜關鍵詞（須見於本書之五分律引文，且四分律 0 見）
LEDGER = [
    (u"不記其後", [u"氣絕", u"欲死"]),
    (u"不給日數", [u"四十九日", u"似人"]),
    (u"本律不記此本生", [u"反教"]),
    (u"本律不記此段", [u"澤枯", u"酥羹", u"油羹"]),
    (u"本律不記其人", [u"忽起", u"拜為大臣"]),
    (u"本律於此二者皆無明文", [u"去一卵", u"七日試看"]),
    (u"六十卷無此明文", [u"右肩擔父", u"盡心盡壽", u"供養父母"]),
    (u"而無燒毛之條", [u"燒隱處毛", u"隱處毛"]),
    (u"本律無此條", [u"畜弟子"]),
    (u"六十卷無其文", [u"隨方", u"不得不行"]),
]
if NEGTEST:
    LEDGER = LEDGER + [(u"不記其後", [u"波羅夷"])]   # 必紅：四分律有此形

# ── 乙・他部缺文之帳（第 132 輪立）：多棱鏡面中「某部未見此目」之宣稱，須入帳且經反查 ──
# 帳：宣稱句中之穩固片段｜部名｜已搜之形（此帳只證「形形俱 0 見」，窮舉與否仍待目驗——同上之口徑）
CANON4 = None


def _corpus(canon):
    global CANON4
    if CANON4 is None:
        import wufen, shisong, sengqi, genyou, pali
        CANON4 = {u"五分": wufen.flat(), u"十誦": shisong.flat(), u"僧祇": sengqi.flat(),
                  u"根有": genyou.flat(), u"巴利": pali.flat()}
    return CANON4[canon]


LEDGER2 = [
    (u"遍搜無得", u"根有", [u"四種藥", u"時分藥", u"夜分藥", u"盡形壽藥", u"終身藥",
                             u"分藥", u"果藥", u"藥有四"]),
]
if NEGTEST:
    LEDGER2 = LEDGER2 + [(u"負測缺文帳", u"根有", [u"七日藥"])]   # 必紅：根有有此形
EXEMPT2 = []

# ── 丙・散文之缺文宣稱（第 153 輪立）──────────────────────────────
# 管轄：【化地部鏡像】【五部多棱鏡】兩塊以外之散文句，其『律域詞』與『成套否定語』同句共見。
#       判触发前先剝引號內之文（款①・『』・「」），免戒文自帶之「不說」誤入
#         （153 實測：不剝則多一句偽陽——「我先忍便不說」掛在引號內）。
# 帳：片段（以未剝之原句比對，須為其子串）｜證式｜形｜量記。
#   證式三式，如實分計（殭尺之誡：帳之強弱須可見）：
#     『0』其形於《四分律》語料須 0 見——此為必要之檢，非充分之證（異形窮舉仍待目驗）；
#     『有』須≥1 見（多為「律但云X」之式：X 在則其引不虛；連寫之核仍屬 sigchk，此不兩抄）；
#     『結』結構式宣稱（以案段・界標・逐見目驗定讞者）——器不能自證，只查帳目在書，
#          其量記須寫明量法與年份，日後改動即須重量。
DOM3 = (u"本律", u"律文", u"律中", u"律於", u"律但", u"律記", u"律不", u"律未", u"尼端",
        u"尼犍度", u"戒本", u"本地", u"全律")
NEG3 = (u"不記", u"未記", u"無明文", u"皆無", u"不云", u"不說", u"但記", u"但宣", u"但云",
        u"不逐條", u"無其文", u"查無", u"無別立", u"不別起", u"未及", u"不別宣")
LEDGER3 = [
    (u"本律無明文", u"結", [], u"即【身與人的兩道門檻】鏡像之地圖重述；其形證在甲帳（去一卵・七日試看）"),
    (u"從不說他們是試探者", u"0", [u"試探"], u"六群之定性唯呵責詞"),
    (u"律中不記換算", u"0", [u"換算"], u"五錢之值無換算之文"),
    (u"不記因緣之目", u"結", [], u"『因緣者』全書 3 見俱屬他篇（藥請・尼一切時遊行・羯磨二人三人）；"
                               u"軍中諸戒之開緣但列命難・梵行難等，不立『軍中因緣』之目（153 量）"),
    (u"不云是僧殘是波逸提", u"有", [u"我實犯如是如是罪"], u"覆藏他罪之因緣但云『如是如是罪』"),
    (u"律於此法記其白、記其辭", u"有", [u"云何草覆地", u"僧今此諍事作草覆地懺悔"],
     u"如草覆地有白有辭有定義（38-49 卷・153 量）"),
    (u"律未及糞穢之文", u"0", [u"糞上", u"覆糞"], u"律但云『應滅此諍猶如草覆』，糞上之像屬本書設喻"),
    (u"不記林園與象王之緣", u"0", [u"林園"], u"『林園』全書 0 見可用；『象王』通部 19 見（別為譬喻），"
                                        u"故本案之證在案段而不在『象王』之形（153 量）"),
    (u"本律衣犍度但記琉璃王", u"有", [u"為親里故不惜身命", u"借衣"], u"釋種之緣唯此數事"),
    (u"無別立之制戒因緣故事", u"結", [], u"152 量：『三十捨墮法』前段（一竟〜十八竟）18 枚界標俱裸宣戒相"
                                    u"（段長 23〜382 字），第 1 條前唯有一記結戒之式"),
    (u"但宣其文", u"結", [], u"152 量同上；第 2 條雖內容不共，律文亦在裸宣之段"),
    (u"不記已被劫奪之果", u"結", [], u"『為賊所劫』3 見俱在比丘端（期同道行・別眾食・單提34），"
                                 u"尼端疑恐怖處一條但記賊謀與居士譏嫌（153 量）"),
    (u"律不記官兵圍寺之事", u"0", [u"官兵", u"圍寺"], u"但記『父母夫主皆來將去』"),
    (u"律不記罵者的出身", u"結", [], u"『工師種』1 見即罵詞本身，罵者之出身無文（153 量）"),
    (u"未記誰是王妃", u"0", [u"王妃", u"公主"], u"律歷舉諸尼之名而不標其世俗位"),
    (u"未記白四羯磨之儀", u"有", [u"時即共立如此制限"], u"『白四羯磨』通部 126 見，故不作 0 見之證，"
                                                  u"只證其文但云『共立如此制限』（153 量）"),
    (u"未數其人", u"有", [u"足滿二十人出罪", u"二部僧"],
     u"147 刀：比端有文（足滿二十人出罪），尼端此文但作二部僧；四十人之數出《四分尼戒本》（未收），"
     u"存其數而識所出——此帳所證者為『本律此文』之形，非尼戒本"),
    (u"律文不別宣", u"結", [], u"附錄兩表之標題（共戒之號不別宣）；其『別宣 N 條』之見數宣稱屬 occchk 之職，此不兩抄"),
    (u"律不說心所", u"結", [], u"『心所』12 見：心所樂 2・心所念 3・歡喜心。所謂 7，無一為術語（153 逐見目驗）"),
    (u"律於尼端之文多但云如前", u"有", [u"如乞酥無異"], u"尼悔過法別宣者唯乞酥一類（22-30 檔）"),
    (u"律文但云「義如上」而不別宣", u"有", [u"義如上"], u"附錄之自限句"),
    (u"律文但云義如上", u"有", [u"義如上"], u"附錄兩表之自限句（無引號之形）"),
]
if NEGTEST:
    LEDGER3 = LEDGER3 + [(u"負測・散文缺文帳", u"0", [u"僧今此諍事作草覆地懺悔"],
                          u"必紅：律有此形（植一『0 見』之帳而形實有見）")]


def strip_q(s):
    s = re.sub(u"「[^」]*」", u"", s)
    s = re.sub(u"『[^』]*』", u"", s)
    return s


# 豁免：句式命中而實非「本律缺文」之宣稱；每一條俱記其由，並於管轄印出人數。
EXEMPT = [
    (u"其乞詞曰", u"《四分律》乞詞中『都無覆藏心』之『無』，形容詞，非否定宣稱"),
    (u"無生酥", u"『無生酥』乃言化地部之目少一味，非本律缺文（豁免鍵取此三字，不取隨文而變之句）"),
]

# ── 取塊內句 ────────────────────────────────────────────────
blocks, cur = [], None
for i, l in enumerate(L):
    if l.startswith(u"> **【化地部鏡像"):
        cur = [i + 1, []]
        blocks.append(cur)
    elif cur is not None and not l.startswith(u">"):
        cur = None
    if cur is not None and l.startswith(u">"):
        cur[1].append(l)

MARK = (u"無", u"不記", u"不給", u"不載", u"未載")
claims = []
for ln, lines in blocks:
    txt = u"".join(lines)
    for sent in re.split(u"[。；]", txt):
        if (u"本律" in sent or u"《四分律》" in sent) and any(m in sent for m in MARK):
            claims.append((ln, sent))

bad = []
n_hit = n_ex = 0
for ln, sent in claims:
    if any(x[0] in sent for x in LEDGER):
        n_hit += 1
    elif any(x[0] in sent for x in EXEMPT):
        n_ex += 1
    else:
        bad.append((ln, u"未入帳", sent.strip()[:52]))

n_kw = 0
for claim, kws in LEDGER:
    if claim not in raw:
        bad.append((0, u"帳目陳舊", claim))
        continue
    for kw in kws:
        n_kw += 1
        if kw not in raw:
            bad.append((0, u"關鍵詞不見於書", u"%s（鍵誤或歸簡）" % kw))
            continue
        c = V.count(kw)
        if c:
            i = V.find(kw)
            bad.append((0, u"四分律有見", u"%s｜%d 見｜…%s…" % (
                kw, c, V[max(0, i - 24):i + 24].replace(u"\n", u" "))))

# ── 乙・多棱鏡面中他部之缺文宣稱 ────────────────────────────
NAME5 = (u"四分", u"五分", u"十誦", u"僧祇", u"根有", u"巴利")
# 口徑・只認「缺文」之成套語，不認句中孤立之「無」字（否則『無有第三人』之類戒文亦入管轄，紅而無義）
MARK2 = (u"遍搜無得", u"未見", u"無文", u"無其文", u"無此目", u"無明文", u"未入冊", u"俱 0 見",
         u"此題仍俟考", u"此題俟考")
faces, cur = [], None
for i, l in enumerate(L):
    if l.startswith(u"> **【五部多棱鏡"):
        cur = [i + 1, []]
        faces.append(cur)
    elif cur is not None and not l.startswith(u">"):
        cur = None
    if cur is not None and l.startswith(u">"):
        cur[1].append(l)

claims2 = []
for ln, lines in faces:
    txt = u"".join(lines)
    for sent in re.split(u"。", txt):
        s = sent.lstrip(u"> *")
        head = [c for c in NAME5 if s.startswith(c)]
        if head and any(m in s for m in MARK2):
            claims2.append((ln, head[0], s.strip()))
n_hit2 = n_ex2 = 0
for ln, canon, s in claims2:
    got = [x for x in LEDGER2 if x[0] in s and (x[1] is None or x[1] == canon)]
    if got:
        n_hit2 += 1
    elif any(x[0] in s for x in EXEMPT2):
        n_ex2 += 1
    else:
        bad.append((ln, u"他部缺文未入帳", u"%s｜%s" % (canon, s[:50])))
n_kw2 = 0
for frag, canon, forms in LEDGER2:
    planted = NEGTEST and frag == u"負測缺文帳"          # 負測之條免「帳目須在書中」，不免「形須 0 見」
    if not planted and frag not in raw:
        bad.append((0, u"乙・帳目陳舊", frag))
        continue
    flat = _corpus(canon)
    for kw in forms:
        n_kw2 += 1
        c = flat.count(kw)
        if c:
            i = flat.find(kw)
            bad.append((0, u"乙・%s 有見" % canon, u"%s｜%d 見｜…%s…" % (
                kw, c, flat[max(0, i - 22):i + 22])))

print(u"乙｜他部缺文宣稱 %d 句（入帳 %d・豁免 %d）・帳 %d 條・已搜之形 %d 枚" % (
    len(claims2), n_hit2, n_ex2, len(LEDGER2), n_kw2))

# ── 丙・散文之缺文宣稱 ──────────────────────────────────────
inb, cur = [], False
for _l in L:
    if _l.startswith(u"> **【化地部鏡像") or _l.startswith(u"> **【五部多棱鏡"):
        cur = True
    elif cur and not _l.startswith(u">"):
        cur = False
    inb.append(cur)

claims3 = []
for i, l in enumerate(L, 1):
    if inb[i - 1] or l.startswith(u">"):
        continue
    # 先剝引號（整行），後斷句：句讀若切在引號之內（「**…不說…。**」之類），
    # 逐句剝之則括弧已破、剝無效——153 之實測（不剝先斷，即多一句偽陽）。
    for sent in re.split(u"[。；！？]", strip_q(l)):
        bare = _tk.norm(sent)
        if len(bare) < 12 or u"若比丘" in bare:
            continue
        if any(d in bare for d in DOM3) and any(n in bare for n in NEG3):
            claims3.append((i, sent.strip(), l))
KEYS3 = [x[0] for x in LEDGER3] + [x[0] for x in LEDGER]      # 甲之帳亦可覆地圖之重述
# 祖師之說之自限（149 輪凡例款）：帶三師・疏家之名而云『未及覆核／未校／未收』者，
# 其所缺在『他典不在校核之底』，非『本律無文』——不入此帳，如實計其數。
ZUSHI = (u"南山", u"道宣", u"元照", u"弘一", u"疏家", u"羯磨疏", u"資持記", u"灵芝")
BUKE = (u"未及", u"未校", u"未收", u"不在本地", u"未覆核")
EXEMPT3_RULE = u"祖師之說・他典自限（凡例款）"
EXEMPT3 = [(u"未及逐覆·原本不在本地語料", u"附錄出處表之圖例，非一樁缺文宣稱")]
n_hit3 = n_ex3 = 0
for ln, s, orig in claims3:
    if any(k in orig for k in KEYS3):
        n_hit3 += 1
    elif any(z in orig for z in ZUSHI) and any(k in orig for k in BUKE):
        n_ex3 += 1
    elif any(x[0] in orig for x in EXEMPT3):
        n_ex3 += 1
    else:
        bad.append((ln, u"丙・散文缺文未入帳", s[:52]))
n_kw3 = n_zero = n_have = n_struct = 0
for frag, kind, forms, note in LEDGER3:
    planted = NEGTEST and frag.startswith(u"負測")
    if not planted and frag not in raw:
        bad.append((0, u"丙・帳目陳舊", frag))
        continue
    if kind == u"結":
        n_struct += 1
        if not forms:
            continue
    for kw in forms:
        n_kw3 += 1
        c = V.count(_tk.norm(kw))
        if kind == u"0" and c:
            i = V.find(_tk.norm(kw))
            bad.append((0, u"丙・宣稱 0 見而語料有見", u"%s｜%d 見｜…%s…" % (
                kw, c, V[max(0, i - 22):i + 22])))
        elif kind == u"有" and not c:
            bad.append((0, u"丙・所引之形今不存", kw))
        elif kind == u"0":
            n_zero += 1
        elif kind == u"有":
            n_have += 1
print(u"丙｜散文缺文宣稱 %d 句（入帳 %d・豁免 %d）・帳 %d 條・形 %d 枚"
      u"（0 見證 %d・有見證 %d）・結構式 %d 條（器不自證，只查帳目在書）" % (
          len(claims3), n_hit3, n_ex3, len(LEDGER3), n_kw3,
          sum(1 for f, k, fm, nn in LEDGER3 if k == u"0" for x in fm),
          sum(1 for f, k, fm, nn in LEDGER3 if k == u"有" for x in fm),
          sum(1 for f, k, fm, nn in LEDGER3 if k == u"結")))

# ── 丁・六典見數宣稱（第 155 輪立）───────────────────────────
# 凡句稱某形「在本地六典語料俱 0 見」，其前點名之『形』須六典俱 0——形自句取，不另抄名單（名單必腐）。
# 例外另立一帳：（句片段・部名・見數之形・式・定位之形）。『獨見』須該部恰 1 見而餘五典 0 見；
#   句片段內之「卷X有一見」不憑人記，由 canonvol 以定位之形反查對帳——
#   155 之自犯（『遠離邪定』誤記為卷三十二，實在卷三十一：根有之卷題在正文之前，此語在卷三十二之題前）
#   即由此對帳接住。人記之卷不如器查之卷。
# 立此之由：丙之管轄不取以「六典」為主語者（其域詞表只收律域之形），而 155 之寬掃即由此漏出一句虛報
#         （『邪定』於根有實有一見），已改其句並植此句為負測之盆。
TRIG4 = u"六典"
QFORM = re.compile(u"『([^』“”]{2,12})』")
VOLIN = re.compile(u"卷([〇零一二三四五六七八九十百]+)有一見")
LEDGER4 = [(u"唯根有卷三十一有一見", u"根有", u"邪定", u"獨見", u"遠離邪定")]
if NEGTEST:
    LEDGER4 = LEDGER4 + [(u"負測・植錯卷之帳｜唯根有卷三十二有一見", u"根有", u"邪定", u"結", u"遠離邪定")]


def six():
    import wufen, shisong, sengqi, genyou, pali
    return [(u"四分", V), (u"五分", wufen.flat()), (u"十誦", shisong.flat()),
            (u"僧祇", sengqi.flat()), (u"根有", genyou.flat()), (u"巴利", pali.flat())]


CORP6 = six()
claims4, n_form4, n_ok4 = [], 0, 0
EXTRA4 = [u"『邪定』『狂慧』『乾慧』三形在本地六典語料俱 0 見"] if NEGTEST else []
for i, l in enumerate(L + EXTRA4, 1):
    for sent in re.split(u"[。；！？]", l):
        if TRIG4 not in sent or u"0 見" not in sent:
            continue
        head = sent.split(TRIG4)[0]
        forms = QFORM.findall(head) or QFORM.findall(sent)
        if not forms:
            continue
        claims4.append((i, sent.strip()[:56], forms))
        for f in forms:
            n_form4 += 1
            nf = _tk.norm(f)
            hits = [(k, c.count(nf)) for k, c in CORP6 if nf]
            z = [k for k, n in hits if n]
            if z:
                k0 = z[0]
                pos = dict(CORP6)[k0].find(nf)
                bad.append((i, u"丁・宣稱六典俱 0 見而%s有見" % k0, u"%s｜%s %d 見｜…%s…" % (
                    f, k0, dict(hits)[k0], re.sub(u"\\s*", u"", dict(CORP6)[k0][max(0, pos - 20):pos + 22]))))
            else:
                n_ok4 += 1
for frag, canon, form, kind, anchor in LEDGER4:
    if not (NEGTEST and frag.startswith(u"負測")) and frag not in raw:
        bad.append((0, u"丁・帳目陳舊", frag))
        continue
    nf = _tk.norm(form)
    cnts = {k: c.count(nf) for k, c in CORP6}
    if kind == u"獨見":
        if cnts[canon] != 1 or sum(cnts.values()) != 1:
            bad.append((0, u"丁・獨見之宣稱不合", u"%s｜%s 見數 %s" % (form, canon, cnts)))
    mv = VOLIN.search(frag)
    if mv:
        want = mv.group(1)
        got = canonvol.vols(canon, anchor)
        wantn = canonvol.cn2int(want)
        if got != [wantn]:
            bad.append((0, u"丁・帳內之卷次不合器查", u"%s｜句作卷%s(%d)・%s 實在 %s" % (
                anchor, want, wantn, canon, u"・".join(canonvol.label(canon, v) for v in got) or u"查無")))

print(u"丁｜六典俱 0 見之宣稱 %d 句・形 %d 枚（俱 0 見 %d）・例外之帳 %d 條" % (
    len(claims4), n_form4, n_ok4, len(LEDGER4)))

print(u"管轄｜否定宣稱 %d 句（入帳 %d・豁免 %d）・帳 %d 條・關鍵詞 %d 枚" % (
    len(claims), n_hit, n_ex, len(LEDGER), n_kw))
if VERBOSE:
    for _k, _w in EXEMPT:
        print(u"  豁免｜%s｜%s" % (_k, _w))
if NEGTEST:
    caught = any(b[1] == u"四分律有見" for b in bad)
    caught2 = any(b[1].startswith(u"乙・") and u"有見" in b[1] for b in bad)
    caught3 = any(b[1].startswith(u"丙・") and u"有見" in b[1] for b in bad)
    caught4 = any(b[1].startswith(u"丁・宣稱六典") for b in bad)
    caught6 = any(b[1].startswith(u"丁・帳內之卷次不合器查") for b in bad)
    print(u"負測｜植『波羅夷』於四分帳，逮 %s（宜逮）" % (u"有" if caught else u"未逮"))
    print(u"負測・乙｜植『七日藥』於根有帳（此形本典 7 見），逮 %s（宜逮）" % (
        u"有" if caught2 else u"未逮"))
    print(u"負測・丙｜植『草覆地之白』為『0 見』之帳（律實有此形），逮 %s（宜逮）" % (
        u"有" if caught3 else u"未逮"))
    print(u"負測・丁｜植改版前之句『邪定・狂慧・乾慧三形六典俱 0 見』（邪定根有有見），逮 %s（宜逮）" % (
        u"有" if caught4 else u"未逮"))
    print(u"負測・丁卷｜帳植『卷三十二』（器查實在三十一），逮 %s（宜逮）" % (
        u"有" if caught6 else u"未逮"))
    sys.exit(0 if (caught and caught2 and caught3 and caught4 and caught6) else 1)
print(u"判：否定宣稱俱入帳、俱經反查（四分・他部・散文・六典四帳）" if not bad else u"判：%d 事病" % len(bad))
for x in bad:
    print(u"  %s｜%s" % (x[1], x[2]))
if VERBOSE:
    for ln, sent in claims:
        print(u"  L%-5d %s" % (ln, sent.strip()[:64]))
    for ln, canon, s in claims2:
        print(u"  L%-5d 乙・%s｜%s" % (ln, canon, s[:58]))
    for ln, s, _o in claims3:
        got = [k for k in KEYS3 if k in s]
        print(u"  L%-5d 丙・%-6s｜%s" % (ln, (got[0] if got else u"未入帳"), s[:56]))
    for ln, s, fs in claims4:
        print(u"  L%-5d 丁・形 %s｜%s" % (ln, u"、".join(fs), s[:48]))
sys.exit(1 if bad else 0)
