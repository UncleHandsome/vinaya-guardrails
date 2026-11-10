# -*- coding: utf-8 -*-
"""第 159 輪・難陀做衣案歸真（報告⑨，且病重於報告所指）。

律實（11-21 檔・九十單提之末）：
  其一・難陀短佛四指，諸比丘遙見誤謂是佛而起奉迎，至乃知是難陀，彼此皆懷慚愧；
        佛但「自今已去制難陀比丘著黑衣」——以衣色別身分，非截其衣、非責其野心。
  其二・「時六群比丘，與如來等量作衣或過量作」，少欲知足者嫌責「汝等云何與如來等量作衣或過量作」，
        佛集僧呵責「云何六群比丘！與如來等量作衣或過量作」而結此戒。
今稿之病：以②歸難陀、以「汝等云何」為佛呵難陀之辭、謂佛強制截短其衣，
          並虛構其內心（王族傲慢・自戀癲狂・神格克隆・Playing God・竊奪聖位）。
治：二事分主・引文以 corpslice 回切（不重打）・心理定罪降為制度分析・首尾閉環降為本書之詮釋。
連帶：目錄案題・第八章末之過渡問・第九章章首・第九章結語。
用法：python -X utf8 _work/fix159.py [--go]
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
from corpslice import Q  # noqa: E402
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


def V(n):
    return u"「**" + Q(n) + u"**」"


TITLE = u"#### 案例十三：與如來等量作衣戒（第90條）——神聖符號的公器專用與視覺防偽"
BLOCK = u"""{title}
> **【第90條 條文】：** 若比丘，與如來等量作衣、或過量作者，波逸提。  
> （是中如來衣量者：長佛十搩手、廣六搩手。若作此量、若過此量，波逸提。）

* **【案發現場（制戒因緣）】：**  
  律於此戒之前先記一樁**視覺誤認**，再記一樁**規格僭越**——二者主角不同，舊稿混為一案，今據律分之。
  * **其一：難陀之誤認（佛但制著黑衣）。** {q0}：{q1}。{q2}；{q3}。諸比丘以此因緣具白世尊，佛乃制：{q4}——以衣色別其身分，**不是截其衣，也不是責其野心**。
  * **其二：六群之等量作衣（此戒之正主）。** {q5}。諸比丘中少欲知足、行頭陀、樂學戒、知慚愧者嫌責：{q6}，往白世尊。佛集僧呵責六群比丘：{q7}，而結此戒：{q8}。
  * **辨：** 律之呵責對象是**六群比丘**，非難陀；難陀一案，佛但制其著黑衣。舊稿以等量作衣歸難陀、謂佛「強制截短其袈裟」，並推演其「王族傲慢、自戀癲狂、竊奪聖位」之內心，皆律所無，今削去。律於難陀但記「慚愧」，於六群但記嫌責與呵責之辭。

* **【防禦靶點】：**【神聖符號之公器專用】、【視覺誤認與身分識別之邊界】、【第四重戒：大妄語之防範（不言而使人誤認，亦失真實）】。

* **【行為心理剖析】：**  
  1. **從「口之真實」到「形之真實」。** 九十單提以第1條故妄語起，以第90條衣量之制終。舊稿把這首尾讀成「從一句小謊推演到神格化野心」的文學閉環，並說是佛陀的結構性設計——**律無此文，今降為本書之詮釋**：言語之欺與視覺之欺同屬「不欺世」之一義，故一前一後，義得相貫；至於是否佛有意為之，律既不言，本書亦不斷言。
  2. **服飾是識別的符號。** 難陀之案，佛以「著黑衣」消除視覺混淆——這是**識別邊界**的技術處置，不是對人格的審判；六群之案，佛以「不得等量」立其規格——神聖符號自有等差，如徽記之不可僭用。兩案合觀，其制度目的是**杜絕因視覺神似而引發的大眾誤認與不當頂禮**，使法統的符號保持清晰。
  3. **律不記其內心，本書亦不當以心理定罪。** 律但記「諸比丘皆懷慚愧，時難陀亦懷慚愧」與六群之被嫌責，未記難陀有「自戀癲狂」或「扮演神明」之野心。以一件視覺混淆案推斷其人「竊取聖位」，是**以心理定罪代制度分析**。今但取其制度之義：弟子於符號上不可與導師無別——此是識別之序，不是人格之貶。
""".format(title=TITLE,
           q0=V(u"爾時佛在釋翅搜尼拘類園中"), q1=V(u"爾時尊者難陀短佛四指"),
           q2=V(u"諸比丘遙見難陀來皆謂是佛來即起奉迎"),
           q3=V(u"至乃知是難陀諸比丘皆懷慚愧時難陀亦懷慚愧"),
           q4=V(u"自今已去制難陀比丘著黑衣"),
           q5=V(u"時六群比丘與如來等量作衣或過量作"),
           q6=V(u"汝等云何與如來等量作衣或過量作"),
           q7=V(u"云何六群比丘與如來等量作衣或過量作"),
           q8=V(u"若比丘與如來等量作衣或過量作者波逸提"))

raw = io.open(HP.SRC, encoding="utf-8", newline=u"").read()
L = raw.split(CR)
N0 = len(L)
print(u"【起】%d 行・%d B・sha %s" % (N0, len(raw.encode("utf-8")),
                                    hashlib.sha256(raw.encode("utf-8")).hexdigest()[:12]))

a = [k for k, l in enumerate(L) if l.startswith(u"#### 案例十三：與如來等量作衣")]
assert len(a) == 1, a
a = a[0]
b = next(j for j in range(a + 1, len(L)) if L[j].strip() == u"---")
new = BLOCK.split(u"\n")
while new and not new[-1].strip():
    new.pop()
new.append(u"")
L[a:b] = new
print(u"【一・全案】L%d〜L%d（%d 行→%d 行）" % (a + 1, b, b - a, len(new)))

CUTS = [
    (u"二・目錄案題",
     u"      * 案例十三：與如來等量作衣戒（第90條）——全篇終極壓軸大案，神格僭奪與扮演上帝的終結",
     u"      * 案例十三：與如來等量作衣戒（第90條）——神聖符號的公器專用與視覺防偽"),
    (u"三・第八章末之問",
     u"* 而當全篇九十條單提即將落下大幕時，佛陀又為何要將那一條震撼千古的「與如來等量作衣戒」，高高懸掛在要塞的最頂端？",
     u"* 而當全篇九十條單提即將落下大幕時，佛陀又為何要為「與如來等量作衣」立下一條規格之戒，並先以難陀的視覺誤認一案為之前導？"),
    (u"四・第九章章首",
     u"* 而在全篇九十單提的最後一刻，我們更將迎來那一座由佛陀親手立下、徹底粉碎「扮演神明與神格化野心」的神聖界碑——**第90條：與如來等量作衣戒**！",
     u"* 而在全篇九十單提的最後一刻，我們將看見佛陀如何為神聖符號立下專用之界——**第90條：與如來等量作衣戒**（並辨難陀誤認一案：佛但制其著黑衣，等量作衣者乃六群比丘）。"),
    (u"五・第九章結語",
     u"直至最後一條徹底粉碎神格野心**",
     u"直至最後一條為神聖符號立其專用之界**"),
]
for tag, old, new_s in CUTS:
    idx = [k for k, l in enumerate(L) if old in l]
    assert len(idx) == 1, u"%s：錨見 %d" % (tag, len(idx))
    L[idx[0]] = L[idx[0]].replace(old, new_s)
    print(u"【%s】L%d" % (tag, idx[0] + 1))

out = CR.join(L)
assert out.count(chr(13)) == len(L) - 1 == out.count(chr(10)), u"CRLF 形制不合"
import difflib
bad, hunks = [], 0
MARK = [u"視覺防偽", u"六群", u"著黑衣", u"識別邊界", u"心理定罪", u"規格之戒", u"專用之界", u"神聖符號", u"不欺世"]
for tag, x1, x2, y1, y2 in difflib.SequenceMatcher(None, raw.split(CR), L, autojunk=False).get_opcodes():
    if tag == u"equal":
        continue
    hunks += 1
    seg = u"\n".join(L[y1:y2])
    if not any(m in seg for m in MARK):
        bad.append(u"意外之改 %s L%d：%s" % (tag, y1 + 1, seg[:36]))
    for c in sorted({x for x in seg if x in MAP}):
        bad.append(u"簡形 U+%04X %s" % (ord(c), c))
    if chr(0x30FB) in seg:
        bad.append(u"U+30FB L%d" % (y1 + 1))
    for l in L[y1:y2]:
        if l.count(u"**") % 2:
            bad.append(u"粗體奇數：%s" % l[:40])
print(u"【檢】%d hunks・病 %d｜%s" % (hunks, len(bad), u"・".join(bad[:10]) if bad else u"無"))
assert not bad, bad
if not GO:
    print(u"（乾跑・未寫檔）%d 行→%d 行" % (N0, len(L)))
    sys.exit(0)
BK = HP.bakpath(u"r159")
io.open(BK, "wb").write(raw.encode("utf-8"))
io.open(HP.SRC, "wb").write(out.encode("utf-8"))
assert io.open(HP.SRC, encoding="utf-8", newline=u"").read() == out
print(u"【入冊】備份 %s・%d 行・%d B・sha %s" % (
    os.path.basename(BK), len(L), len(out.encode("utf-8")),
    hashlib.sha256(out.encode("utf-8")).hexdigest()[:12]))
