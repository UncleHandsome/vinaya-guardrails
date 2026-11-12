# -*- coding: utf-8 -*-
"""第六十六波：附錄三第三節之表補齊八座（卷一六鏡＋卷二置罪羯磨・四方覆藏之界）。

   引文不重打——每列之摘句須同時通過兩道自證：① 為鏡身原行之連續子串；
   ② 命中本地《五分律》語料，且卷次與鏡身所標之卷題位移相合。一有不合即擲出不落刀。
   用法：python -X utf8 _work/pair66apx.py [--write]
"""
import io
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F1 = os.path.join(ROOT, u"起心動念：四分律的心智顯微鏡與唯識解剖.txt")
F2 = os.path.join(ROOT, u"如法推尋：僧伽憲政、法權審理與修復正義.txt")
WUF = os.path.join(ROOT, u"五分律")
CN = {u"一": 1, u"二": 2, u"三": 3, u"四": 4, u"五": 5, u"六": 6,
      u"七": 7, u"八": 8, u"九": 9, u"十": 10}
RX_HEAD = re.compile(u"^[^，。、：；！？\\s]{0,16}卷(第?[一二三四五六七八九十]+)")
RX_JUAN = re.compile(u"卷(第?[一二三四五六七八九十]+)")


def cn2int(s):
    s = s.lstrip(u"第")
    if s == u"十":
        return 10
    if u"十" in s:
        a, b = s.split(u"十")
        return (CN.get(a, 1) if a else 1) * 10 + (CN.get(b, 0) if b else 0)
    return CN[s]


parts, marks, n = [], [], 0
for fn in sorted(os.listdir(WUF)):
    if not fn.endswith(u".txt"):
        continue
    txt = io.open(os.path.join(WUF, fn), encoding="utf-8",
                  errors="replace").read().replace(u"\r", u"")
    for line in txt.split(u"\n"):
        m = RX_HEAD.match(line)
        if m:
            marks.append((n, cn2int(m.group(1))))
        s = re.sub(u"[「」『』]", u"", line)
        n += len(s)
        parts.append(s)
RAW = u"".join(parts)


def juan_at(pos):
    cur = None
    for off, v in marks:
        if off <= pos:
            cur = v
        else:
            break
    return cur


def mirror_line(name):
    for fp in (F1, F2):
        for l in io.open(fp, encoding="utf-8").read().replace(u"\r", u"").split(u"\n"):
            if l.startswith(u"> **〔部派之鏡・" + name + u"〕**"):
                return l
    raise SystemExit(u"鏡身未見：" + name)


# (鏡名, 摘句, 出處欄, 釋義欄)
JOBS = [
    (u"孝親重罪", u"從今聽諸比丘盡心、盡壽供養父母。若不供養得重罪！",
     u"卷第二十（第三分之五・衣法上）",
     u"百年擔親猶不報須臾之恩，佛聽盡心盡壽供養父母——化地部即以不供養入重罪。"),
    (u"世間五大賊", u"諸比丘！世間有五大賊",
     u"卷第二（第四波羅夷・大妄語）",
     u"五賊之末，謂未得謂得過人法，乃一切世間天・人・魔・梵中之最大賊——大妄語之判與譏嫌之重。"),
    (u"顧影自憐", u"爾時諸比丘尼自作己像，亦使人作。",
     u"卷第十四（比丘尼單提）",
     u"自作己像・纏腰細身，見像生染著心而制波逸提——愛身之念即道心之賊，於微處立防。"),
    (u"野狐驅逐師子", u"汝愚癡人！云何野狐驅逐師子？",
     u"卷第六",
     u"上座恃次奪羅睺羅之住處，驅令至廁幾遭黑蛇；佛呵野狐驅逐師子——強凌弱者不以上座為護符。"),
    (u"手不觸寶", u"若比丘，若捉寶、若寶等物，波逸提。",
     u"卷第九",
     u"捉寶與寶等物同制；外道遺金、王驗囊不受，客觀邊界與白衣譏嫌俱在制中。"),
    (u"舉時重不取", u"若舉時重，不應取。",
     u"卷第二十一",
     u"見衣角出便取，實賊所藏，縛送官中遂被殺；佛制舉時重不應取——取物前之檢點即活命之防。"),
    (u"置罪羯磨", u"僧今皆有此罪，不能得悔過；今共置之，後當悔過。",
     u"卷第十八",
     u"全僧同犯一罪而無清淨者可對首，白二共置、後當悔過，然後布薩——程序死鎖之救濟，不令說戒永廢。"),
    (u"四方覆藏之界", u"若於和尚、阿闍梨、所敬畏人間覆藏，不名覆藏；於餘人間覆藏，名為覆藏。",
     u"卷第二十三（僧殘覆藏法）",
     u"於所敬畏人前羞恥未啟、於故土愛名未宣，皆不名覆藏——覆藏之心理與地域邊界，補本律之闕。"),
]

rows = []
for name, q, vol, gloss in JOBS:
    line = mirror_line(name)
    if q not in line:
        raise SystemExit(u"非鏡身連續子串：" + name + u"｜" + q[:16])
    j = RAW.find(q)
    if j < 0:
        raise SystemExit(u"語料未中：" + name + u"｜" + q[:16])
    vols = {juan_at(j)}
    lbl = {cn2int(m.group(1)) for m in RX_JUAN.finditer(line)}
    if lbl and not (vols & lbl):
        raise SystemExit(u"卷次不合：%s 標%s 實%s" % (name, sorted(lbl), sorted(v for v in vols if v)))
    rows.append(u"| **%s** | %s | 「**%s**」——%s |" % (name, vol, q, gloss))

ANCHOR = u"| **受戒諸型** | 卷一・卷十六・卷十七 |"
LS = io.open(F2, encoding="utf-8").read().replace(u"\r", u"").split(u"\n")
k = next((i for i, l in enumerate(LS) if l.startswith(ANCHOR)), None)
if k is None:
    raise SystemExit(u"錨點未中（受戒諸型列）")
for r in rows:
    print(r)
print(u"\n插入點：L%d 之後；補 %d 列" % (k + 1, len(rows)))
if u"--write" not in sys.argv:
    print(u"（乾跑，未落刀）")
    raise SystemExit(0)

bak = os.path.join(ROOT, u"_archive", u"備份", u"AI清理前",
                   u"w66_如法推尋：僧伽憲政、法權審理與修復正義.txt")
io.open(bak, "w", encoding="utf-8", newline="").write(u"\r\n".join(LS))
new = LS[:k + 1] + rows + LS[k + 1:]
txt = u"\r\n".join(new)
assert txt.count(u"\n") == txt.count(u"\r\n"), u"CRLF 之防破"
open(F2, "wb").write(txt.encode("utf-8"))
print(u"落刀：%d 行 → %d 行；備份 w66_" % (len(LS), len(new)))
