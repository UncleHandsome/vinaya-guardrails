# -*- coding: utf-8 -*-
"""產尼差伴：由鏡像升為五層卡（作者准動結構）。"""
import io
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F2 = os.path.join(ROOT, u"如法推尋：僧伽憲政、法權審理與修復正義.txt")
BAK = os.path.join(ROOT, "_archive", u"備份", u"AI清理前")
WUF = os.path.join(ROOT, u"五分律")
NL = chr(13) + chr(10)
WRITE = "--write" in sys.argv

CARD = [
    u"#### 【部派之鏡・產尼差伴】產後之尼與初生兒：白二差伴、洗浴乳哺的制度照護",
    u"**〔心識透視｜病根：無（生理母性與育雛之難） ╳ 畫皮：—（人道照護）〕**",
    u"",
    u"> **「有比丘尼產一男兒，不知云何？以是白佛，佛言：『聽白二羯磨差一比丘尼伴之！』……二比丘尼捉兒生疑，佛言：『無犯！』二比丘尼共兒眠生疑，佛言：『亦無犯！』……聽洗浴，與乳哺。若離懷抱，應與比丘令出家；若不欲令出家，應與親，親養令長成。」**  ",
    u"> ——化地部《五分律》卷第二十九",
    u"",
    u"##### 一、【現象層：律文所載與情境之界】",
    u"",
    u"律文唯載：有比丘尼產一男兒，不知云何，以是白佛；佛令白二羯磨差一比丘尼伴之，並聽洗浴、乳哺，共兒眠亦無犯；兒離懷抱，則與僧出家或還親撫養。",
    u"",
    u"**其懷孕之因，律文未言**——或破戒、或受暴、或入道前已有身，皆不可臆斷。本卡不添「失守」「全僧震駭」「持律者欲逐」等律文所無之情節；以下解剖與照鏡，皆就此「律文所許之照護程序」而演繹，非謂律文曾作是說。",
    u"",
    u"##### 二、【解剖層：產後之苦受與僧團的判斷衝動】",
    u"",
    u"產後之尼，身苦受在前：產創、失血、疲極；心憂受在後：畏譏嫌、畏擯逐、畏兒無所歸。此時若先以「污梵行」定其罪，則母子俱陷絕境。律文所記，不是先問其懷孕之因，而是先記「不知云何」——**先解決「現在怎麼辦」，而後論其餘**。",
    u"",
    u"僧團初聞此事，最易起的衝動，是「逐之以為清淨」；然律文所示，是「差伴」而非「問罪」。此即正理三（生理慈悲）與正理二（世間信心）並行：不使母子陷於絕境，亦不使僧團失於濫縱。",
    u"",
    u"##### 三、【法相層：白二差伴、無犯之界與兒之去向】",
    u"",
    u"1. **白二羯磨差伴**：僧團以正式程序差一比丘尼為伴，非私相授受；伴者負照護之責，亦得僧團之授權。",
    u"2. **無犯之界**：二比丘尼捉兒、共兒眠，生疑，佛言「無犯」——照護之身體接觸，若無染心，不構成戒罪；與卷一「受暴非自願」「無心不罪」之正理四相通。",
    u"3. **洗浴乳哺**：聽洗浴、與乳哺，是對初生兒之基本生理照護，不因母為比丘尼而廢。",
    u"4. **兒之去向**：兒離懷抱，應與比丘令出家；若不欲令出家，應與親撫養。一入僧團，一還俗親，皆以兒之利益為先，不強奪其親。",
    u"5. **不入百零二案**：此為部派之鏡，不充本律逐字，亦不入百零二案之帳；若產尼本有犯戒之實，仍依本律別治。",
    u"",
    u"*（部派之鏡，不充本律逐字，不入百零二案之帳；引文已就本地語料覆核。）*",
    u"",
    u"##### 四、【修復層：以陪伴托住生命，以程序分流罪責】",
    u"",
    u"產尼得伴，母子得安；兒離懷抱，或出家或還親。僧團不以擯逐了事，而以白二羯磨托住生命。**治罪與照護並行**：有犯則依本律治，不以治罪廢照護；有苦則依此制護，不以照護掩治罪。",
    u"",
    u"##### 五、【照鏡層：現代生活中的動機自察】",
    u"",
    u"> **【夜半觀心自察題】**  ",
    u"> 當同修犯下不可挽回之過而身陷絕境時，我是急於劃清界限、落井下石以彰顯自身清淨，還是能在制度框架內為其尋求一線人道生機？  ",
    u"> 警報響起處，當頭棒喝：**先托住生命，再論戒相；制度若只剩判斷，便忘了它本是為人而設。**",
    u"",
]
QUOTES = [
    u"有比丘尼產一男兒，不知云何？以是白佛，佛言：「聽白二羯磨差一比丘尼伴之！」",
    u"二比丘尼捉兒生疑，佛言：「無犯！」二比丘尼共兒眠生疑，佛言：「亦無犯！」",
    u"聽洗浴，與乳哺。若離懷抱，應與比丘令出家；若不欲令出家，應與親，親養令長成。",
]

corpus = u""
for fn in sorted(os.listdir(WUF)):
    if fn.endswith(".txt"):
        t = io.open(os.path.join(WUF, fn), encoding="utf-8", errors="replace").read()
        corpus += t.replace(u"\r", u"").replace(u"\n", u"").replace(u"「", u"").replace(u"」", u"").replace(u"『", u"").replace(u"』", u"")
for q in QUOTES:
    qq = q.replace(u"「", u"").replace(u"」", u"").replace(u"『", u"").replace(u"』", u"")
    if qq not in corpus:
        raise SystemExit(u"✗ 語料未見：%s" % q[:40])

body = io.open(F2, encoding="utf-8", newline="").read().replace(NL, u"\n")
L = body.split(u"\n")
i = next(k for k, l in enumerate(L) if l.startswith(u"> **〔部派之鏡・產尼差伴〕**"))
assert L[i + 1] == u">" and L[i + 2].startswith(u"> 此為**照護制度"), (L[i + 1], L[i + 2][:20])
L[i:i + 3] = CARD
print(u"■ 產尼差伴：鏡像 3 行 ➔ 五層卡 %d 行（L%d）" % (len(CARD), i + 1))
if not WRITE:
    print(u"\n".join(CARD))
    print(u"\n（乾跑：未落盤）")
    raise SystemExit(0)
dst = os.path.join(BAK, os.path.basename(F2) + u".a53card")
if not os.path.exists(dst):
    io.open(dst, "wb").write(io.open(F2, "rb").read())
out = u"\n".join(L).replace(u"\n", NL).encode("utf-8")
assert out.count(b"\n") == out.count(b"\r\n")
io.open(F2, "wb").write(out)
print(u"已落盤：%s・%d 行（備份 %s）" % (os.path.basename(F2), len(L), os.path.basename(dst)))
