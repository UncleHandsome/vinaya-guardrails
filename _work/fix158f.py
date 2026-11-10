# -*- coding: utf-8 -*-
"""第 158 輪・甲三：雙因通約＋無邊最高級收限（十二處）。

由：反駁⑦謂「理論頂峰偏神經還原」。量之：案例剖析窗社會語 139・神經語 59（0.42：1），
    其說於案例卡不成立；然第二十章 46：4（11.5：1）、第二十一章 16：6，於結語成立。
    治法依 149「以通約收，不以逐條收」：凡例立『雙因之讀』一款＋第二十章章首明標本章專論內因。
最高級：十五句候中，五句屬**書內自評**（全書最重／最沉重之類，作者自排其例，非對世界之宣稱）留；
    十句屬**無邊之稱**（人類／史上／全律藏／佛教 × 最X）今收限或削。
    「人類歷史上最危險的宗教精神病態」一句先削其無邊之稱，其案之全文歸真另批（難陀案）。
用法：python -X utf8 _work/fix158f.py [--go]
"""
import io
import os
import sys
import hashlib

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, u"_work"))
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
import hulan_path as HP  # noqa: E402
import _simpdict as SD  # noqa: E402
try:
    import _simpmap as SM
except Exception:
    SM = None
MAP = dict(SD.MAP)
if SM is not None:
    MAP.update(SM.MAP)
CR = chr(13) + chr(10)
GO = u"--go" in sys.argv[1:]

raw = io.open(HP.SRC, encoding="utf-8", newline=u"").read()
L = raw.split(CR)
N0 = len(L)
print(u"【起】%d 行・%d B・sha %s" % (N0, len(raw.encode("utf-8")),
                                    hashlib.sha256(raw.encode("utf-8")).hexdigest()[:12]))

CUTS = [
    (u"一・空間規避史", u"這是全律藏最精彩的一套「空間規避連續演進史」",
     u"這是律藏中難得一見的一套「空間規避連續演進史」"),
    (u"二・搔癢致死", u"搔癢致死案是全律藏最深刻的神經心理學警鐘",
     u"搔癢致死案是律中一個極深刻的神經心理學警鐘"),
    (u"三・既判力", u"人類法治史上最深刻的妥協，就是承認「審判必須有終點」",
     u"法治史上一個深刻的妥協，就是承認「審判必須有終點」"),
    (u"四・財產法", u"正式確立了佛教財產法最重要的承重牆",
     u"正式確立了佛教財產法的一個主要承重牆"),
    (u"五・情欲代償鏈", u"呈現出人類行為學上最完整的一條「封閉群體情欲代償演化鏈」",
     u"就本書所見，呈現出一條相當完整的「封閉群體情欲代償演化鏈」"),
    (u"六・生物學義務", u"懷孕與哺育是人類最沉重的生物學義務",
     u"懷孕與哺育是生物學上極為沉重的義務"),
    (u"七・兩院制", u"展示了佛教歷史上最偉大的「兩院制分立與外部獨立審計（Independent External Audit）」",
     u"展示了佛教法制史上難得一見的「兩院制分立與外部獨立審計（Independent External Audit）」"),
    (u"八・三師", u"漢傳佛教歷史上最偉大的三位律宗中流砥柱",
     u"漢傳佛教史上三位律宗的中流砥柱"),
    (u"九・治水工程師", u"**佛陀，就是人類心靈文明史上最偉大的治水工程師！**",
     u"**佛陀，堪稱心靈文明史上一位卓越的治水工程師！**"),
    (u"十・神格扮演", u"**這是人類歷史上最危險的宗教精神病態——「神格扮演（Playing God）」！**",
     u"**這是一種危險的宗教心理姿態——本書姑稱之為「神格扮演（Playing God）」！**"),
]
for tag, old, new in CUTS:
    idx = [k for k, l in enumerate(L) if old in l]
    assert len(idx) == 1, u"%s：錨見 %d" % (tag, len(idx))
    L[idx[0]] = L[idx[0]].replace(old, new)
    print(u"【%s】L%d" % (tag, idx[0] + 1))

# ── 凡例：雙因之讀（插於『科學之語』款之後） ──────────────────
i = [k for k, l in enumerate(L) if l.startswith(u"**（科學之語）")]
assert len(i) == 1, i
FANLI = (u"* **（雙因之讀）** 凡本書剖析一案，俱有兩因：**外因**者，息世譏嫌、社會合法性與僧團存續之條件"
         u"（十句義所謂「令未信者信、已信者令增長」）；**內因**者，行為工程與心理機制之分析。"
         u"二者不可互相化約：神經之語止於假說（承上『科學之語』款），社會之因亦不因其在外而減其為立法之第一因。"
         u"凡一案之第一因為制度生存者，本書明言之——第十六章案例八（八敬法）以政治避險為第一因、"
         u"破慢為附帶效益，即其顯例。")
L[i[0] + 1:i[0] + 1] = [FANLI]
print(u"【十一・凡例雙因款】插於 L%d 之後（%d 字）" % (i[0] + 1, len(FANLI)))

# ── 第二十章章首按語 ────────────────────────────────────────
k = [j for j, l in enumerate(L) if l.startswith(u"# 第二十章")]
assert len(k) == 1
z = next(j for j in range(k[0] + 1, len(L)) if L[j].startswith(u"### "))
AN = (u"**按：本章專論內因，須與外因並觀。** 本章與第二十一章集中於意志力與環境工程之心理機制"
      u"（二章之神經語多於社會語，是題材使然，非謂制戒只有此一因）。律中制戒之外因——息世譏嫌、"
      u"令未信者信、僧團存續——已見第四章十句義與各案之【案發現場】；八敬法之以政治避險為第一因，"
      u"見第十六章案例八。兩因不可互相化約，凡例『雙因之讀』已約。")
L[z:z] = [AN, u""]
print(u"【十二・第二十章按語】插於 L%d（%d 字）" % (z + 1, len(AN)))

out = CR.join(L)
assert out.count(chr(13)) == len(L) - 1 == out.count(chr(10)), u"CRLF 形制不合"
import difflib
bad, hunks = [], 0
MARK = [u"難得一見", u"極深刻", u"一個深刻", u"一個主要", u"相當完整", u"極為沉重", u"中流砥柱",
        u"堪稱", u"姑稱", u"雙因之讀", u"本章專論內因"]
for tag, a1, a2, b1, b2 in difflib.SequenceMatcher(None, raw.split(CR), L, autojunk=False).get_opcodes():
    if tag == u"equal":
        continue
    hunks += 1
    seg = u"\n".join(L[b1:b2])
    if not any(m in seg for m in MARK):
        bad.append(u"意外之改 %s L%d：%s" % (tag, b1 + 1, seg[:36]))
    for c in sorted({x for x in seg if x in MAP}):
        bad.append(u"簡形 U+%04X %s" % (ord(c), c))
    if chr(0x30FB) in seg:
        bad.append(u"U+30FB L%d" % (b1 + 1))
    for l in L[b1:b2]:
        if l.count(u"**") % 2:
            bad.append(u"粗體奇數 L%d" % (b1 + 1))
print(u"【檢】%d hunks・病 %d｜%s" % (hunks, len(bad), u"・".join(bad[:10]) if bad else u"無"))
assert not bad, bad
if not GO:
    print(u"（乾跑・未寫檔）%d 行→%d 行" % (N0, len(L)))
    sys.exit(0)
BK = HP.bakpath(u"r158f")
io.open(BK, "wb").write(raw.encode("utf-8"))
io.open(HP.SRC, "wb").write(out.encode("utf-8"))
assert io.open(HP.SRC, encoding="utf-8", newline=u"").read() == out
print(u"【入冊】備份 %s・%d 行・%d B・sha %s" % (
    os.path.basename(BK), len(L), len(out.encode("utf-8")),
    hashlib.sha256(out.encode("utf-8")).hexdigest()[:12]))
