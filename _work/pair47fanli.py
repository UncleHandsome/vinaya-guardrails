# -*- coding: utf-8 -*-
"""凡例歸正：卷二『九律』之數與位序、卷一同立五分律之律。"""
import io
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F1 = os.path.join(ROOT, u"起心動念：四分律的心智顯微鏡與唯識解剖.txt")
F2 = os.path.join(ROOT, u"如法推尋：僧伽憲政、法權審理與修復正義.txt")
BAK = os.path.join(ROOT, "_archive", u"備份", u"AI清理前")
NL = chr(13) + chr(10)

NEW1 = (u"9. **化地部《五分律》之鏡像定位**：本冊主幹專宗大正藏 **No. 1428《四分律》**；"
        u"凡引 **No. 1421《五分律》**之處，皆標《五分律》卷第N，定位為「**部派之鏡**」，"
        u"用以互證法意、擴充本懷；其引文經本地新語料（根目錄 `五分律/`）覆核者，"
        u"依逐字之例作「……」並標其卷。**不充本律逐字，不入百零二案之帳。**")


def load(p):
    return io.open(p, encoding="utf-8", newline="").read().replace(NL, u"\n").split(u"\n")


def save(p, L, tag):
    dst = os.path.join(BAK, os.path.basename(p) + tag)
    if not os.path.exists(dst):
        io.open(dst, "wb").write(io.open(p, "rb").read())
    out = u"\n".join(L).replace(u"\n", NL).encode("utf-8")
    assert out.count(b"\n") == out.count(b"\r\n"), u"裸 LF"
    io.open(p, "wb").write(out)
    print(u"已落盤：%s・%d 行（備份 %s）" % (os.path.basename(p), len(L), os.path.basename(dst)))


# 卷二：移第九條至（三）之後・標題歸九律・標記口徑歸實
L2 = load(F2)
i9 = next(i for i, l in enumerate(L2) if l.startswith(u"9. **化地部《五分律》之參照定位**"))
item9 = L2[i9]
i3 = next(i for i, l in enumerate(L2) if l.startswith(u"**（三）檢索與號次之約：**"))
assert i9 < i3
del L2[i9]
i3 = next(i for i, l in enumerate(L2) if l.startswith(u"**（三）檢索與號次之約：**"))
L2[i3 + 1:i3 + 1] = [u"", item9]
item9 = item9.replace(
    u"皆冠〔五分律卷N〕，定位為「**部派對照法理**」或「**比較判例鏡像**」",
    u"皆標《五分律》卷第N，定位為「**部派之鏡**」——部派對照之法理與比較判例之鏡像")
assert u"皆標《五分律》卷第N" in item9
L2 = [l.replace(u"文獻底冊與引文承諾八律", u"文獻底冊與引文承諾九律") for l in L2]
# 用改後之 item9 替回原位
j = next(i for i, l in enumerate(L2) if l.startswith(u"9. **化地部《五分律》之參照定位**"))
L2[j] = item9
print(u"卷二：第九條移至（三）後・凡例改九律・標記口徑歸實")

# 卷一：於第八條子款（三）之後立第九條
L1 = load(F1)
i3 = next(i for i, l in enumerate(L1) if l.startswith(u"**（三）文獻之界與他冊之新增案：**"))
L1[i3 + 1:i3 + 1] = [u"", NEW1]
L1 = [l.replace(u"文獻底冊與引文承諾八律", u"文獻底冊與引文承諾九律") for l in L1]
print(u"卷一：立第九條（五分律鏡像定位）・凡例改九律")

if "--write" in sys.argv:
    save(F1, L1, u".a47n1")
    save(F2, L2, u".a47n2")
else:
    print(u"（乾跑：未落盤）")
    print(NEW1)
    print(item9)
