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
print(u"管轄｜否定宣稱 %d 句（入帳 %d・豁免 %d）・帳 %d 條・關鍵詞 %d 枚" % (
    len(claims), n_hit, n_ex, len(LEDGER), n_kw))
if VERBOSE:
    for _k, _w in EXEMPT:
        print(u"  豁免｜%s｜%s" % (_k, _w))
if NEGTEST:
    caught = any(b[1] == u"四分律有見" for b in bad)
    caught2 = any(b[1].startswith(u"乙・") and u"有見" in b[1] for b in bad)
    print(u"負測｜植『波羅夷』於四分帳，逮 %s（宜逮）" % (u"有" if caught else u"未逮"))
    print(u"負測・乙｜植『七日藥』於根有帳（此形本典 7 見），逮 %s（宜逮）" % (
        u"有" if caught2 else u"未逮"))
    sys.exit(0 if (caught and caught2) else 1)
print(u"判：否定宣稱俱入帳、俱經反查（四分・他部兩帳）" if not bad else u"判：%d 事病" % len(bad))
for x in bad:
    print(u"  %s｜%s" % (x[1], x[2]))
if VERBOSE:
    for ln, sent in claims:
        print(u"  L%-5d %s" % (ln, sent.strip()[:64]))
    for ln, canon, s in claims2:
        print(u"  L%-5d 乙・%s｜%s" % (ln, canon, s[:58]))
sys.exit(1 if bad else 0)
