# -*- coding: utf-8 -*-
"""第六十七波：附錄三新增第六節「他部之鏡名相對照」三列（十誦・僧・根有）。

   與 pair66apx 同法：摘句須為鏡身原行之連續子串＋命中該部語料＋卷次與行首卷題位移相合。
   語料四夾俱載，路由依鏡身所標之律名。
   用法：python -X utf8 _work/pair67apx2.py [--write]
"""
import io
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F1 = os.path.join(ROOT, u"起心動念：四分律的心智顯微鏡與唯識解剖.txt")
F2 = os.path.join(ROOT, u"如法推尋：僧伽憲政、法權審理與修復正義.txt")
CORPS = {u"五分": u"五分律", u"十誦": u"十誦律", u"僧祇": u"摩訶僧祇律",
         u"根有": u"根本說一切有部律"}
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


DATA = {}
for key, d in CORPS.items():
    parts, marks, n = [], [], 0
    for fn in sorted(os.listdir(os.path.join(ROOT, d))):
        if not fn.endswith(u".txt"):
            continue
        txt = io.open(os.path.join(ROOT, d, fn), encoding="utf-8",
                      errors="replace").read().replace(u"\r", u"")
        for line in txt.split(u"\n"):
            m = RX_HEAD.match(line)
            if m:
                marks.append((n, cn2int(m.group(1))))
            s = re.sub(u"[「」『』]", u"", line)
            n += len(s)
            parts.append(s)
    DATA[key] = (u"".join(parts), marks)


def juan_at(key, pos):
    cur = None
    for off, v in DATA[key][1]:
        if off <= pos:
            cur = v
        else:
            break
    return cur


def mirror_line(label):
    tag = u"> **〔部派之鏡・" + label + u"〕**"
    for fp in (F1, F2):
        for l in io.open(fp, encoding="utf-8").read().replace(u"\r", u"").split(u"\n"):
            if l.startswith(tag):
                return l
    raise SystemExit(u"鏡身未見：" + label)


# (鏡名, 語料, 摘句, 出處欄, 釋義欄)
JOBS = [
    (u"說一切有部", u"十誦",
     u"有五事故僧與下意：說佛過、法過、僧過、戒過、作非威儀。",
     u"說一切有部《十誦律》卷第五十一",
     u"三組各五事。本律之下意但曰『遮不至白衣家』，唯約白衣；此鏡並列向三寶・向僧兩組。"),
    (u"大眾部", u"僧祇",
     u"隨次付房，阿練若、阿練若共，乞食、乞食共",
     u"大眾部《摩訶僧祇律》卷第二十一",
     u"同德同行乃得同房，隨次而付；分房之權在僧不在人，與無根謗之防互照。"),
    (u"根本說一切有部", u"根有",
     u"若自恐怖、若教人恐怖他苾芻，下至戲笑者，波逸底迦。",
     u"根本說一切有部《根本說一切有部毘奈耶》卷第四十一",
     u"以非語惱他之實體清單：色聲氣觸皆入，標尺在是否令他生不樂，不在有無惡言。"),
]

rows = []
for label, ck, q, vol, gloss in JOBS:
    line = mirror_line(label)
    if q not in line:
        raise SystemExit(u"非鏡身連續子串：" + label + u"｜" + q[:16])
    j = DATA[ck][0].find(q)
    if j < 0:
        raise SystemExit(u"%s 語料未中：%s" % (ck, q[:16]))
    v = juan_at(ck, j)
    lbl = {cn2int(m.group(1)) for m in RX_JUAN.finditer(line)}
    if lbl and v not in lbl:
        raise SystemExit(u"卷次不合：%s 標%s 實%s" % (label, sorted(lbl), v))
    rows.append(u"| **%s** | %s | 「**%s**」——%s |"
                % (u"下意三向" if ck == u"十誦" else
                   u"分房隨行" if ck == u"僧祇" else u"恐怖新學", vol, q, gloss))

BLOCK = ([u"### 第六節　他部之鏡名相對照（十誦・僧祇・根有）", u"",
          u"> 本節所收，為第四節總表中三鏡之逐字摘句，各就其部語料覆核；今三列。"
          u"其不充本律逐字、不入百零二案之帳，一如凡例第九律。", u"",
          u"| 名相 | 出處 | 釋義 |", u"|---|---|---|"] + rows)

ANCHOR = u"**界說**：四波羅夷五部同號、同序"
LS = io.open(F2, encoding="utf-8").read().replace(u"\r", u"").split(u"\n")
k = next((i for i, l in enumerate(LS) if l.startswith(ANCHOR)), None)
if k is None:
    raise SystemExit(u"錨點未中（四波羅夷界說）")
if any(l.startswith(u"### 第六節　他部之鏡名相對照") for l in LS):
    raise SystemExit(u"第六節已存在，不落第二刀")
print(u"\n".join(BLOCK))
print(u"\n插入點：L%d 之後（第五節之末、附錄四之前）" % (k + 1))
if u"--write" not in sys.argv:
    print(u"（乾跑，未落刀）")
    raise SystemExit(0)

bak = os.path.join(ROOT, u"_archive", u"備份", u"AI清理前",
                   u"w67_如法推尋：僧伽憲政、法權審理與修復正義.txt")
io.open(bak, "w", encoding="utf-8", newline="").write(u"\r\n".join(LS))
new = LS[:k + 1] + [u""] + BLOCK + LS[k + 1:]
txt = u"\r\n".join(new)
assert txt.count(u"\n") == txt.count(u"\r\n"), u"CRLF 之防破"
open(F2, "wb").write(txt.encode("utf-8"))
print(u"落刀：%d 行 → %d 行；備份 w67_" % (len(LS), len(new)))
