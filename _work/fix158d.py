# -*- coding: utf-8 -*-
"""第 158 輪・甲二：八敬法之主調轉向（報告⑧）＋答其單向性之詰。

裁：以「制度之生存避險」為第一因，「破除資歷慢」降為附帶效益；刪 Ego-Crushing Therapy 之
    治療術語包裝、「這不是男權對女權的壓迫」之斷語、「當眾狠狠砸碎」之渲染，
    並削「深感屈辱」之虛構心理（律但記「諸比丘尼不起迎逆」，嫌責者乃少欲知足之比丘尼）。
    單向性之答須有據：先向語料自證「百歲比丘見新受戒比丘尼當起迎逆禮拜」之形 0 見，乃敢入文。
連帶：案題・目錄兩處・防禦靶點・節題・第三部總結之一句。
用法：python -X utf8 _work/fix158d.py [--go]
"""
import io
import os
import re
import sys
import hashlib

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, u"_work"))
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
import hulan_path as HP  # noqa: E402
import _tk  # noqa: E402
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

#  新宣稱之自證：對稱之制於本律查無（不憑記憶）
PROBE = u"百歲比丘見新受戒比丘尼當起迎逆禮拜"
c = _tk.VINAYA.count(_tk.norm(PROBE))
c2 = _tk.VINAYA.count(_tk.norm(u"百歲比丘"))
c3 = _tk.VINAYA.count(_tk.norm(u"百歲比丘尼"))
print(u"【證】對稱之形 %d 見｜『百歲比丘』%d 見・其中『百歲比丘尼』%d 見（差宜 0）" % (c, c2, c3))
assert c == 0 and c2 == c3, u"對稱之制未必無，須先逐見目驗"

raw = io.open(HP.SRC, encoding="utf-8", newline=u"").read()
L = raw.split(CR)
N0 = len(L)
print(u"【起】%d 行・%d B・sha %s" % (N0, len(raw.encode("utf-8")),
                                    hashlib.sha256(raw.encode("utf-8")).hexdigest()[:12]))

CUTS = [
    (u"一案題",
     u"#### 案例八：挫折慢心療法：八敬法與位階攻防（第145、172、175條）——全律藏最深沉的心理降伏手術",
     u"#### 案例八：八敬法與位階攻防（第145、172、175條）——生存避險為第一因，破慢為附帶效益", 1),
    (u"二目錄案題",
     u"    * 案例八：挫折慢心療法：八敬法與位階攻防（第145、172、175條）——全律藏最深沉的心理降伏手術",
     u"    * 案例八：八敬法與位階攻防（第145、172、175條）——生存避險為第一因，破慢為附帶效益", 1),
    (u"三因緣之心理削",
     u"長老尼們起初深感屈辱、拒不起身，佛陀隨即結成波逸提罪，正式將這道看似最不平等的命令，鑄造成了比丘尼戒本中不可動搖的法治鐵條！",
     u"諸比丘尼起初不起迎逆（律但記其事，不記其心）；少欲知足的比丘尼嫌責其事而白佛，佛陀因而結成波逸提罪。", 1),
    (u"四震撼歷史之稱",
     u"**震撼歷史的頂禮命令（第175條）：**",
     u"**頂禮命令（第175條）：**", 1),
    (u"五防禦靶點",
     u"* **【防禦靶點】：**【斷除一切階級我慢與智識優越感】、【八敬法之心理深層機制】、【大乘無我法門之行為極致落地】。",
     u"* **【防禦靶點】：**【女僧團合法存在之政治避險】、【階級我慢與智識優越感之對治】、【形式順從與實質自治之交換】。", 1),
    (u"六風暴核心之誇",
     u"  **這三條戒律合併在一起，直擊兩千五百年來所有現代世俗學者對佛教產生最大誤解的風暴核心！**",
     u"  **這三條戒律合併在一起，是理解比丘尼僧團如何在古代社會中立足的一把鑰匙。**", 1),
    (u"七節題",
     u"### 四、 現代組織學視角：二部僧治理與「挫折慢心療法」",
     u"### 四、 現代組織學視角：二部僧治理與形式順從下的實質自治", 1),
    (u"八目錄節題",
     u"  * 四、 現代組織學視角：二部僧治理與「挫折慢心療法」",
     u"  * 四、 現代組織學視角：二部僧治理與形式順從下的實質自治", 1),
    (u"九總結之一句",
     u"八敬法與挫折慢心療法，將大乘佛法最深奧的「無我（Anattā）」智慧，轉化為了日常生活中每一次清晰可見的俯首與頂禮。",
     u"八敬法以形式上的順從換得女僧團實質的自治空間，而兩院制與准入考核又把「我執」的對治落在日常可見的俯首與頂禮上——制度與心性，於此是兩層而不是一層。", 1),
]
for tag, old, new, want in CUTS:
    n = sum(l.count(old) for l in L)
    assert n == want, u"%s：錨見 %d（應 %d）" % (tag, n, want)
    for j, l in enumerate(L):
        if old in l:
            L[j] = l.replace(old, new)
    print(u"【%s】%d 處" % (tag, n))

# ── 核心段之全改（第175條之剖析） ────────────────────────────
OLD_BLOCK_START = u"  3. **解碼「百歲尼禮新受戒比丘」的至高密碼（第175條）：**"
i = [k for k, l in enumerate(L) if l.startswith(OLD_BLOCK_START)]
assert len(i) == 1, i
a = i[0]
b = next(k for k in range(a + 1, len(L)) if L[k].startswith(u"  4. "))
NEW_BLOCK = u"""  3. **「百歲尼禮新受戒比丘」的兩個層次（第175條）：**  
     **第一因是制度的生存避險，不是心理療程。** 律文記此事的因緣極簡：世尊制戒，聽百歲比丘尼見新受戒比丘當起迎逆禮拜恭敬問訊與敷坐具；而諸比丘尼不起迎逆，少欲知足者嫌責而白佛，佛因而結罪。律中既未說這是一道「粉碎自尊」的療程，也未記長老尼的心理——舊稿那些推演，今削去。
     * 置於西元前五世紀的印度社會來看：一個獨立於夫權、父權之外的女性自治團體，在當時世俗眼中是顛覆倫理的異類。八敬法在禮制上維持了對主流秩序的**形式順從**，換取的是女僧團**合法存在的實質空間**。這是政治避險，不是性別平等的宣言；本書不為之諱，也不以此抹殺其在當時的護佑之功。
     * **或問：若純為破除慢心，何以不制「百臘比丘亦禮新戒比丘尼」，以對治男僧之慢？** 律於比丘端無此對稱之制——「百歲比丘見新受戒比丘尼當起迎逆禮拜」之形，六十卷中查無。此**單向性本身即是證據**：其第一因是當時社會秩序下的生存妥協，而不是一套普適於兩眾的心理療程。若把它讀成專為女性設計的「終極挫折療法」，便無法回答這一問。
     * **附帶的效益才是破慢。** 承認第一因之後，此制在修行面上仍有一個真實的作用：它把「資歷慢、年齡慢、修行慢」繫於一個無可迴避的動作——向新戒者起迎問訊。資歷越深，越須低頭，這在客觀上構成對治我慢的增上緣。但這是**附帶效益**，不是立法的第一因；把附帶效益抬成唯一的崇高目的，便是先射箭再畫靶。
"""
L[a:b] = NEW_BLOCK.split(u"\n")[:-1]
print(u"【十・核心段】L%d〜L%d（%d 行→%d 行）" % (a + 1, b, b - a, len(NEW_BLOCK.split(u"\n")) - 1))

#  除因緣段之結語降溫
OLD_T = u"**佛陀要的是粉碎你的傲慢，佛陀絕不是要摧殘你的肉體。**"
NEW_T = u"**此制所要者是慢心之調伏，不是身體之摧殘**；「除因緣」三字也說明：其執行以可行為度，不以羞辱為度。"
i = [k for k, l in enumerate(L) if OLD_T in l]
assert len(i) == 1
L[i[0]] = L[i[0]].replace(OLD_T, NEW_T)
print(u"【十一・除因緣結語】L%d" % (i[0] + 1))

out = CR.join(L)
assert out.count(chr(13)) == len(L) - 1 == out.count(chr(10)), u"CRLF 形制不合"
import difflib
bad, hunks = [], 0
MARK = [u"生存避險", u"形式順從", u"單向性", u"附帶效益", u"不起迎逆", u"一把鑰匙", u"調伏", u"兩層"]
for tag, x1, x2, y1, y2 in difflib.SequenceMatcher(None, raw.split(CR), L, autojunk=False).get_opcodes():
    if tag == u"equal":
        continue
    hunks += 1
    seg = u"\n".join(L[y1:y2])
    if not any(m in seg for m in MARK):
        bad.append(u"意外之改 %s L%d：%s" % (tag, y1 + 1, seg[:36]))
    for ch in sorted({x for x in seg if x in MAP}):
        bad.append(u"簡形 U+%04X %s" % (ord(ch), ch))
    if chr(0x30FB) in seg:
        bad.append(u"U+30FB L%d" % (y1 + 1))
    for l in L[y1:y2]:
        if l.count(u"**") % 2:
            bad.append(u"粗體奇數 L%d" % (y1 + 1))
print(u"【檢】%d hunks・病 %d｜%s" % (hunks, len(bad), u"・".join(bad[:10]) if bad else u"無"))
assert not bad, bad
if not GO:
    print(u"（乾跑・未寫檔）%d 行→%d 行" % (N0, len(L)))
    sys.exit(0)
BK = HP.bakpath(u"r158d")
io.open(BK, "wb").write(raw.encode("utf-8"))
io.open(HP.SRC, "wb").write(out.encode("utf-8"))
assert io.open(HP.SRC, encoding="utf-8", newline=u"").read() == out
print(u"【入冊】備份 %s・%d 行・%d B・sha %s" % (
    os.path.basename(BK), len(L), len(out.encode("utf-8")),
    hashlib.sha256(out.encode("utf-8")).hexdigest()[:12]))
