# -*- coding: utf-8 -*-
"""第 165 輪：①奉作者明令——自撰而掛引文式樣之「效古德語氣」五處，逕刪其引，不復以自註免責
②外路報告①：卷首《附記》之「抽哪幾線」整張停在舊號（十一線時代之表），今依 163 之改號歸位
③立尺：mapchk 附記軸由「覆蓋」升為「對合」——舊軸只判每線有所歸，故整張錯號仍綠。

用法：python -X utf8 _work/fix165.py [--go]
"""
import os as _hp_os, sys as _hp_sys; _hp_sys.path.insert(0, _hp_os.path.dirname(_hp_os.path.dirname(_hp_os.path.abspath(__file__)))); import hulan_path as HP  # hulan-path
import io
import os
import sys
import hashlib

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = _hp_os.path.dirname(_hp_os.path.dirname(_hp_os.path.abspath(__file__)))
GO = u"--go" in sys.argv
NL = u"\r\n"

raw = io.open(HP.SRC, "rb").read()
L = raw.decode("utf-8-sig").split(NL)
n0 = len(L)

# ── ① 偽引五處：刪引＋刪其自註（明令：與其宣說自撰，不如拿掉引用） ────────
DEL = [
    (u"甲一・第二章題詞之道宣偽引", u"> （本書效古德語氣自為之文，非道宣之句）性惡本重"),
    (u"甲二・第三章題詞之城喻經偽引", u"> （本書效《城喻經》語氣自為之文，非經之句）譬如國王邊城"),
    (u"甲三・第三章護城河段之偽引", u"斥末世輕忽微細之弊，律門同聲；此段乃本書效古德語氣自為之文"),
    (u"甲四・十九章行事鈔偽引之引", u"輕視小戒之弊，南山律門歷代同憂；以下一段乃本書效古德語氣自為之文"),
    (u"甲四・十九章行事鈔偽引之文", u"> **性罪如毒，遮罪如防；"),
    (u"甲五・十九章資持記偽引之引", u"律門呵斥撥無因果之弊，向作獅子吼觀（以下一段乃本書效古德語氣自為之文"),
    (u"甲五・十九章資持記偽引之文", u"> **今之狂簡，撥無因果，"),
    (u"甲六・二十章三學格言之偽引", u"> 無戒之定，是邪定、是魔定；"),
]
kill = set()
for tag, a in DEL:
    hit = [i for i, s in enumerate(L) if s.startswith(a)]
    assert len(hit) == 1, (tag, hit)
    kill.add(hit[0])
    print(u"【%s】刪 L%d：%s…" % (tag, hit[0] + 1, L[hit[0]][:46]))

# 題詞之空引言行（`>` 孤行）隨之刪：其二在 L823・L981
for i in sorted(kill):
    if L[i].startswith(u"> （本書效") and i >= 1 and L[i - 1].strip() == u">":
        kill.add(i - 1)
        print(u"    併刪其上之空引言 L%d" % i)

# ── 隨之須改之二句（失去所指／失去冒號之承接） ──────────────────────
REP = [
    (u"乙一・十九章城郭喻之歸屬（偽引既刪，不可復稱道宣用此喻）",
     u"道宣律師用這座氣勢磅礡的城郭之喻，將幾百條枯燥的法規，轉化為一幅充滿軍事張力與系統科學的心靈攻防圖，"
     u"讓歷代修道者第一次看懂了佛陀隱藏在條文背後的宏大慈悲。",
     u"道宣律師以性、遮二門判一切戒，把幾百條枯燥的法規收攝為一組可以執持的綱領，"
     u"讓歷代修道者看懂了佛陀隱藏在條文背後的宏大慈悲。"),
    (u"乙二・二十章三學之序改今語直陳（不掛引文式樣）",
     u"佛教三學——**「戒、定、慧」**，其順序是法爾如是的因果鐵則：",
     u"佛教三學——**「戒、定、慧」**，其順序是法爾如是的因果鐵則：戒為定之所依，定為慧之所依；"
     u"缺了前一環，後一環便無從生起。"),
]
for tag, a, b in REP:
    hit = [i for i, s in enumerate(L) if a in s]
    assert len(hit) == 1, (tag, hit)
    i = hit[0]
    assert i not in kill, (tag, u"靶在刪行內")
    L[i] = L[i].replace(a, b)
    print(u"【%s】L%d\n    今：%s" % (tag, i + 1, L[i][:130]))

# ── ② 附記表歸位（163 之改號：五→六・六→七・七→八・八→九・九→十・十→五・十一→附錄） ──
FU = [
    (u"個人修持與身心管理", u"二、三、六", u"二、三、七"),
    (u"環境、器具與微觀慈悲", u"十", u"五"),
    (u"部派對照與異文比較", u"十一", u"附錄·部派律典對勘專題"),
    (u"組織治理與人才制度", u"五、八、九", u"六、九、十"),
    (u"公共形象與信任資產", u"七", u"八"),
]
for a, old, new in FU:
    row = u"| %s | %s |" % (a, old)
    hit = [i for i, s in enumerate(L) if s.strip() == row]
    assert len(hit) == 1, (a, hit)
    i = hit[0]
    assert i not in kill
    L[i] = u"| %s | %s |" % (a, new)
    print(u"【丙・附記】L%d %s：%s → %s" % (i + 1, a, old, new))

L2, bounds = [], set()
for i, s in enumerate(L):
    if i in kill:
        bounds.add(len(L2))
        continue
    L2.append(s)
# 刪行所生之併空行，就地收為一（只動刪點鄰接者，不掃全書）
drop = {j + 1 for j in range(len(L2) - 1)
        if L2[j] == u"" and L2[j + 1] == u"" and (j in bounds or j + 1 in bounds)}
if drop:
    print(u"【空行】刪點鄰接之併空行收 %d 處" % len(drop))
    L2 = [s for j, s in enumerate(L2) if j not in drop]
print(u"【行數】%d → %d（刪 %d 行）" % (n0, len(L2), n0 - len(L2)))
assert u"效古德語氣自為之文" not in NL.join(L2)
assert u"效《城喻經》語氣自為之文" not in NL.join(L2)
assert u"無戒之定，是邪定" not in NL.join(L2)

out = NL.join(L2)
assert out.count(u"\r") == len(L2) - 1 == out.count(u"\n"), u"CRLF 自證失敗"
body = out.encode("utf-8")
if raw.startswith(b"\xef\xbb\xbf"):
    body = b"\xef\xbb\xbf" + body
print(u"【書】%d 行｜%d B｜sha %s" % (len(L2), len(body), hashlib.sha256(body).hexdigest()[:12]))

# ── ③ mapchk 附記軸升級 ───────────────────────────────────────────
MC = os.path.join(ROOT, u"_work", u"mapchk.py")
m = io.open(MC, encoding="utf-8").read()
OLD = u'''    fu = [x for x in lines if x["title"].startswith(u"附記")]
    if not fu:
        bad.append((mhi, u"附記查無", u"末段《附記》不在"))
    else:
        cov = set()
        for _l, a, b, _c in fu[0]["rows"]:
            for t in re.findall(u"[一二三四五六七八九十]+", b):
                v = cn2int(t)
                if 1 <= v <= len(xian):
                    cov.add(v)
        missx = [i for i in range(1, len(xian) + 1) if i not in cov]
        if missx:
            bad.append((fu[0]["ln"], u"附記未覆蓋", u"第 %s 線無所歸" % u"、".join(_cn(i) for i in missx)))
'''
assert m.count(OLD) == 1, m.count(OLD)
NEW = u'''    fu = [x for x in lines if x["title"].startswith(u"附記")]
    if not fu:
        bad.append((mhi, u"附記查無", u"末段《附記》不在"))
    else:
        # 第 165 輪升級：舊軸只判「覆蓋」，故 163 改號後整張表停在舊號而仍綠——
        # 越界之號（十一）被 `if 1<=v<=len(xian)` 靜默丟棄，號與題之錯配亦不判。
        # 今判「對合」：主題須在錨表、號須實存、該線之題須含其錨詞；越界與缺行俱點名。
        byk = {x["k"]: x for x in xian}
        cov, seen = set(), set()
        for _l, a, b, _c in fu[0]["rows"]:
            seen.add(a)
            if a == APXROW:
                if re.search(u"[一二三四五六七八九十]+", b):
                    bad.append((_l, u"附記・部派行仍指線號", b[:40]))
                if APXKEY not in u"".join(L[apx:]):
                    bad.append((_l, u"附記・部派行落點查無", APXKEY))
                continue
            if a not in FU_ANCHOR:
                bad.append((_l, u"附記・主題不在錨表", a[:40]))
                continue
            want = FU_ANCHOR[a]
            got = [cn2int(t) for t in re.findall(u"[一二三四五六七八九十]+", b)]
            if sorted(got) != sorted(want):
                bad.append((_l, u"附記・號與錨表不合",
                            u"%s｜表列 %s｜應 %s" % (a[:20], got, sorted(want))))
            for v in got:
                if v not in byk:
                    bad.append((_l, u"附記・線號越界", u"第%s線｜實有 %d 線" % (_cn(v), len(xian))))
                    continue
                cov.add(v)
                ttl = byk[v]["title"]
                if v in want and want[v] not in ttl:
                    bad.append((_l, u"附記・號題錯配",
                                u"第%s線題「%s」無錨詞『%s』" % (_cn(v), ttl[:24], want[v])))
        missrow = [k for k in FU_ANCHOR if k not in seen]
        if missrow:
            bad.append((fu[0]["ln"], u"附記・主題缺行", u"、".join(missrow)))
        missx = [i for i in range(1, len(xian) + 1) if i not in cov]
        if missx:
            bad.append((fu[0]["ln"], u"附記未覆蓋", u"第 %s 線無所歸" % u"、".join(_cn(i) for i in missx)))
        print(u"附記｜表列 %d 行（錨表 %d 主題＋部派 1）・實有線 %d・覆蓋 %d"
              % (len(fu[0]["rows"]), len(FU_ANCHOR), len(xian), len(cov)))
'''
m2 = m.replace(OLD, NEW)

CONST = u'''# 附記表之「主題→線號→該線題之錨詞」（第 165 輪立）：號與題須同時對合，
# 徒有覆蓋不足以證其不誤（163 改號後整張表錯號而覆蓋仍全，即其例）。
FU_ANCHOR = {
    u"個人修持與身心管理": {2: u"迦留陀夷", 3: u"空間", 7: u"語言"},
    u"財務、消費與投機心態": {1: u"資本"},
    u"身體、照護與制度之溫厚": {4: u"醫療"},
    u"環境、器具與微觀慈悲": {5: u"微觀慈悲"},
    u"組織治理與人才制度": {6: u"議事", 9: u"人資", 10: u"降級"},
    u"公共形象與信任資產": {8: u"公信力"},
}
APXROW = u"部派對照與異文比較"
APXKEY = u"部派律典對勘專題"
'''
ANCH2 = u"BOOK = HP.SRC\n"
assert m2.count(ANCH2) == 1
m2 = m2.replace(ANCH2, ANCH2 + CONST)

DOC_OLD = u"四、《附記》之『抽哪幾線』須覆蓋一〜十一，不得有線無所歸（語義之當否非尺所能判，只判有無所歸）。"
DOC_NEW = (u"四、《附記》之『抽哪幾線』須與 FU_ANCHOR 對合（第 165 輪升）：主題在錨表・號實存・"
           u"該線之題含其錨詞・覆蓋無缺；部派一行須指附錄專題而非線號。舊軸只判覆蓋，故整張錯號仍綠。")
assert m2.count(DOC_OLD) == 1
m2 = m2.replace(DOC_OLD, DOC_NEW)
print(u"【尺】mapchk 附記軸：覆蓋 → 對合（錨表 6 主題＋部派 1・越界點名・缺行點名）")

if GO:
    bk = HP.bakpath(u"r165")
    io.open(bk, "wb").write(raw)
    io.open(HP.SRC, "wb").write(body)
    assert io.open(HP.SRC, "rb").read() == body, u"回讀不合"
    io.open(MC, "w", encoding="utf-8", newline=u"").write(m2)
    print(u"已寫入；備檔 %s" % os.path.basename(bk))