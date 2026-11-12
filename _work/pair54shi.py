# -*- coding: utf-8 -*-
"""四鏡首鏡：說一切有部《十誦律》下意三向（卷五十一）。"""
import io
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F1 = os.path.join(ROOT, u"起心動念：四分律的心智顯微鏡與唯識解剖.txt")
F2 = os.path.join(ROOT, u"如法推尋：僧伽憲政、法權審理與修復正義.txt")
BAK = os.path.join(ROOT, "_archive", u"備份", u"AI清理前")
SHI = os.path.join(ROOT, u"十誦律", u"51-61原文.txt")
WRITE = "--write" in sys.argv
NL = chr(13) + chr(10)
DISC = u"*（部派之鏡，不充本律逐字，不入百零二案之帳；引文已就本地語料覆核。）*"

MIRROR = [
    u"> **〔部派之鏡・說一切有部〕** 說一切有部《十誦律》卷第五十一云：「**有五事故僧與下意：說佛過、法過、僧過、戒過、作非威儀。復有五事僧與作下意：罵比丘、道說比丘、出比丘過、處處說他過、使他不得施不得住處。復有五事僧與下意：罵白衣、道說白衣、出白衣過、處處說他過、使白衣不得利失住處。**」",
    u">",
    u"> 本節所據《四分律》之「十法過失」，以白衣為對象；此部更列三組五事：一者向佛法僧戒之謗與非威儀，二者向比丘之罵、道說、出過、處處說他過、使他不得施不得住處，三者向白衣之同一組。**下意羯磨之對象，遂不限於白衣**——凡以言語、名譽、利養、住處惱害他人者，皆入其目。本冊據此立「**下意三向**」：向三寶、向僧、向白衣；三向俱以「令他失利、失住、失名」為實質損害，不以對方身分為限。" + DISC,
    u"",
]
QUOTES = [
    u"有五事故僧與下意：說佛過、法過、僧過、戒過、作非威儀。",
    u"復有五事僧與作下意：罵比丘、道說比丘、出比丘過、處處說他過、使他不得施不得住處。",
    u"復有五事僧與下意：罵白衣、道說白衣、出白衣過、處處說他過、使白衣不得利失住處。",
]
OLD1 = u"9. **化地部《五分律》之鏡像定位**：本冊主幹專宗大正藏 **No. 1428《四分律》**；凡引 **No. 1421《五分律》**之處，皆標化地部《五分律》卷第N，定位為「**部派之鏡**」，用以互證法意、擴充本懷；其引文經本地新語料（根目錄 `五分律/`）覆核者，依逐字之例作「……」並標其卷。**不充本律逐字，不入百零二案之帳。**"
NEW1 = u"9. **部派之鏡之鏡像定位**：本冊主幹專宗大正藏 **No. 1428《四分律》**；凡引他部律者，皆標其宗與律名、卷次——化地部《五分律》（No. 1421）標「化地部《五分律》卷第N」；說一切有部《十誦律》（No. 1435）標「說一切有部《十誦律》卷第N」；其餘部派俟引隨標。定位為「**部派之鏡**」，用以互證法意、擴充本懷；其引文經本地語料覆核者，依逐字之例作「……」並標其卷。**不充本律逐字，不入百零二案之帳。**"
OLD2 = u"9. **化地部《五分律》之參照定位**：全書主幹與百零二案之底冊，專宗大正藏 **No. 1428《四分律》**；凡引 **No. 1421《五分律》**之處，皆標化地部《五分律》卷第N，定位為「**部派之鏡**」——部派對照之法理與比較判例之鏡像，用以擴充法意、證成本懷；**不入本冊百零二案之主帳，不破四分律逐字之承諾**。其引文經本地新語料（根目錄 `五分律/`）覆核者，仍依逐字之例作「……」並標其卷；未及覆核者，一律作『』撮述，不自稱逐字。"
NEW2 = u"9. **部派之鏡之參照定位**：全書主幹與百零二案之底冊，專宗大正藏 **No. 1428《四分律》**；凡引他部律者，皆標其宗與律名、卷次——化地部《五分律》（No. 1421）標「化地部《五分律》卷第N」；說一切有部《十誦律》（No. 1435）標「說一切有部《十誦律》卷第N」；其餘部派俟引隨標。定位為「**部派之鏡**」——部派對照之法理與比較判例之鏡像，用以擴充法意、證成本懷；**不入本冊百零二案之主帳，不破四分律逐字之承諾**。其引文經本地語料覆核者，仍依逐字之例作「……」並標其卷；未及覆核者，一律作『』撮述，不自稱逐字。"
ANCHOR2 = u"### 第二節　物權返還先於受懺（帶贓不許懺鐵律）"

corpus = io.open(SHI, encoding="utf-8", errors="replace").read().replace(u"\r", u"").replace(u"\n", u"").replace(u"「", u"").replace(u"」", u"").replace(u"『", u"").replace(u"』", u"")
for q in QUOTES:
    if q not in corpus:
        raise SystemExit(u"✗ 十誦語料未見：%s" % q[:40])

b1 = io.open(F1, encoding="utf-8", newline="").read().replace(NL, u"\n")
b2 = io.open(F2, encoding="utf-8", newline="").read().replace(NL, u"\n")
if b1.count(OLD1) != 1 or b2.count(OLD2) != 1 or b2.count(ANCHOR2) != 1:
    raise SystemExit(u"✗ 錨不唯一：%d/%d/%d" % (b1.count(OLD1), b2.count(OLD2), b2.count(ANCHOR2)))
b1 = b1.replace(OLD1, NEW1, 1)
L2 = b2.replace(OLD2, NEW2, 1).split(u"\n")
i = L2.index(ANCHOR2)
L2[i:i] = MIRROR
b2 = u"\n".join(L2)
print(u"■ 卷二十誦鏡插於 L%d 前・兩冊凡例通則化" % (i + 1))
if not WRITE:
    print(u"\n".join(MIRROR))
    print(u"\n（乾跑：未落盤）")
    raise SystemExit(0)
for path, text, tag in ((F1, b1, u".a54f1"), (F2, b2, u".a54f2")):
    dst = os.path.join(BAK, os.path.basename(path) + tag)
    if not os.path.exists(dst):
        io.open(dst, "wb").write(io.open(path, "rb").read())
    out = text.replace(u"\n", NL).encode("utf-8")
    assert out.count(b"\n") == out.count(b"\r\n")
    io.open(path, "wb").write(out)
    print(u"已落盤：%s・%d 行" % (os.path.basename(path), len(text.split(u"\n"))))
