# -*- coding: utf-8 -*-
"""第 176 輪：百眾學法號次之歸正（外路報告指為最重之硬傷，屬實）。

根因（二病）：
①本地檔此篇之題實作「式叉迦羅尼法」，「百眾學法之一」五字只在校勘括注內（丹本即云…），
  非行首，故篇題正規式不中→段界從「之二」起，遺前八條；
②塔事子段之尾標**重起於「二竟」**（非一），而偏移邏輯只認重起於一→2〜9 與前撞號被 dedup 棄去，
  塔事七條遂回填 2〜8 號，真 1〜8 號反成「與前部共戒」與塔事。
今①已修（篇題增別名），②不強修——其後之標序實為 2,7,8,3,3,4,5,6,3,4,5,6，
紊亂重複，本地無從推定 62〜100 之真號，依「數不可自證即不報」，不造號。

本輪收攏下游：案例一範圍・第十章大綱（170 輪依錯表所改，今正）・附錄導言之不實宣稱・
並存回被棄之塔事諸戒文（列其文而不繫其號）。
用法：python -X utf8 _work/fix176.py [--go]
"""
import os as _hp_os, sys as _hp_sys; _hp_sys.path.insert(0, _hp_os.path.dirname(_hp_os.path.dirname(_hp_os.path.abspath(__file__)))); import hulan_path as HP  # hulan-path
import io
import os
import re
import sys
import hashlib

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = _hp_os.path.dirname(_hp_os.path.dirname(_hp_os.path.abspath(__file__)))
GO = u"--go" in sys.argv
NL = u"\r\n"
raw = io.open(HP.SRC, "rb").read()
L = raw.decode("utf-8-sig").split(NL)

REP = [
    (u"甲・案例一範圍補第1條（涅槃僧今歸正為首條）",
     u"（眾學法第2～25條、第52～100條之威儀與開緣）",
     u"（眾學法第1～25條、第52～100條之威儀與開緣）", 2),
    (u"乙一・大綱復其行止之名（塔事不在 2～8）",
     u"├─ 塔事與行止穿衣（第1～25條）",
     u"├─ 著衣與行止（第1～25條）", 1),
    (u"乙二・大綱刪誤植之塔事行",
     u"│    塔事：不著革屣入塔、不塔下舒腳、不擔死屍過塔（第2～8條）\n"
     u"│    行止：齊整著衣、不跳行、不搖身晃肩、不左右顧視",
     u"│    齊整著涅槃僧、齊整著三衣（第1、2條）\n"
     u"│    反抄衣、衣纏頸、覆頭、跳行、蹲坐、叉腰、搖身、掉臂、左右顧視（行坐各別立號）", 1),
    (u"乙三・大綱末組正名",
     u"└─ 說法與塔事餘制（第52～100條；第60、61條為塔中止宿、塔中藏物）",
     u"└─ 說法與塔事（第52～100條；第60、61條為塔中止宿、塔中藏物，餘號見附錄之按）", 1),
]
txt = NL.join(L)
for tag, a, b, want in REP:
    a2 = a.replace(u"\n", NL)
    b2 = b.replace(u"\n", NL)
    assert txt.count(a2) == want, (tag, txt.count(a2), want)
    txt = txt.replace(a2, b2)
    print(u"【%s】%d 處" % (tag, want))
L = txt.split(NL)

out = NL.join(L)
assert out.count(u"\r") == len(L) - 1 == out.count(u"\n")
body = out.encode("utf-8")
if raw.startswith(b"\xef\xbb\xbf"):
    body = b"\xef\xbb\xbf" + body
print(u"【書】%d 行｜%d B｜sha %s" % (len(L), len(body), hashlib.sha256(body).hexdigest()[:12]))

# ── 產生器：導言去不實宣稱＋增尾標紊亂之按＋存回未繫號之戒文 ──────────
GA = os.path.join(ROOT, u"_work", u"gen_appendix.py")
g = io.open(GA, encoding="utf-8").read()
A = (u'u"百眾學法一篇之號次依律文匯宣之先後，不依後人科判所編百法之次（彼以『當齊整著涅槃僧』等五威儀為首），"\n'
     u'      u"兩者不必盡合——此亦『不從後人科判轉抄』一句之落處，讀者按號求文，請即本表之次為準。"')
assert g.count(A) == 1, g.count(A)
B = (u'u"百眾學法一篇之號次一依本地律文尾標之先後（其首條即「當齊整著涅槃僧」，與律文合）；"\n'
     u'      u"**惟第62號以下，本地檔之尾標重起且重複（作二、七、八、三、三、四、五、六…），'
     u'無從推定其真號**，故本表於該段但標未別宣，不強為繫號；其有文可抄者另列於本篇之末，'
     u'存其文而不繫其號。讀者按號求文，第1～61號可據，其後請以戒名為索。"')
g2 = g.replace(A, B)

# 於眾學篇之末補「未繫號之戒文」清單（自語料實算）
ANCH = u'    if bu.startswith(u"甲") and u"百眾學法" in title:'
assert g2.count(ANCH) == 1
FN = u'''def unnumbered_xue():
    """眾學篇中實有戒文而本地尾標無從定號者（第 176 輪）：
       取篇內「若比丘…犯應懺突吉羅」之犯相句，扣去已繫號者，餘者列其文而不繫其號。
       此非補號，乃存文——本地檔 62 號以下之尾標重起且重複，號不可自證即不報。"""
    s = corpus(u"11-21")
    a = s.find(u"式叉迦羅尼法")
    b = s.find(u"七滅諍法", a)
    seg = s[a:b] if a >= 0 and b > a else u""
    have = {t for _n, t in dict(rules_of(s, u"百眾學法", u"學法", 100)).items()}
    seen, out = set(), []
    for m in re.finditer(u"若比丘[^。\\n]{4,80}?犯應懺突吉羅。", seg):
        t = m.group(0)
        if any(t in h or h in t for h in have):
            continue
        if t in seen:
            continue
        seen.add(t)
        out.append(t)
    return out


'''
g2 = g2.replace(ANCH, FN + ANCH)
A2 = u'''        md += [u"%d. %s　｜書中：%s" % (mi, x, mie_ptr(x) or u"－") for mi, x in enumerate(滅諍, 1)]
        md.append(u"")'''
assert g2.count(A2) == 1
# 於眾學篇表後（七滅諍之前）插入未繫號之文
A3 = u'''    if bu.startswith(u"甲") and u"百眾學法" in title:'''
B3 = u'''    if bu.startswith(u"甲") and u"百眾學法" in title:
        _un = unnumbered_xue()
        if _un:
            md += [u"**附・有文而未可繫號者（凡%d條）**：本地檔此篇第62號以下之尾標重起且重複，"
                   u"號無從定，故但存其文如次，讀者以戒名為索，勿以次序當號。" % len(_un), u""]
            md += [u"- 「%s」" % inner_q(disp(t)) for t in _un]
            md.append(u"")
        print(u"眾學未可繫號之文：%d 條" % len(_un))'''
g2 = g2.replace(A3, B3)
print(u"【產生器】導言去「後人科判」之不實宣稱＋增尾標紊亂之按＋附列未可繫號之戒文")

if GO:
    bk = HP.bakpath(u"r176")
    io.open(bk, "wb").write(raw)
    io.open(HP.SRC, "wb").write(body)
    assert io.open(HP.SRC, "rb").read() == body
    io.open(GA, "w", encoding="utf-8", newline=u"").write(g2)
    print(u"已寫入；備檔 %s" % os.path.basename(bk))