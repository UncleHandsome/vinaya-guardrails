# -*- coding: utf-8 -*-
"""第 184 輪・探針甲（唯讀）：量【防禦靶點】欄之形制與分佈。

外路留一案未辦：「防禦靶點機械貼標籤」（把藏衣缽・乞美食・七日藥一律掛第二重盜戒，
生草便溺・不瞻病掛第三重殺戒，忽略僧團和合・少欲知足・息世譏嫌諸法益）。
依前裁須先立判準、另案呈裁，不逕改——本探針只量，不動一字。

用法：python -X utf8 _work/probe184a.py
"""
import os as _os
import sys as _sys

_ROOT = _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))
_sys.path.insert(0, _ROOT)
_sys.path.insert(1, _os.path.join(_ROOT, "_work"))
import hulan_path as HP
import collections
import io
import re
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
T = io.open(HP.SRC, encoding="utf-8-sig").read().replace(u"\r\n", u"\n")
L = T.split(u"\n")

TAG = u"防禦靶點"
idx = [i for i, l in enumerate(L) if TAG in l]
print(u"== 甲・形制 ==")
print(u"全檔含『防禦靶點』之行：%d（全書 %d 行）" % (len(idx), len(L)))
# 實形乃條列項：`* **【防禦靶點】：**【…】、【…】。`（184 甲探針第一版以「行首即【」為判，得 0 欄＝器病，今改）
HEAD = re.compile(u"^\\s*(?:\\*\\s*)?\\*\\*【" + TAG + u"】")
heads = [i for i in idx if HEAD.match(L[i])]
print(u"其中居欄位之形（條列項首）：%d｜散見於散文者：%d" % (len(heads), len(idx) - len(heads)))
print(u"案例標題（#### 案例）：%d" % sum(1 for l in L if l.startswith(u"#### 案例")))
print(u"\n-- 前四欄之原形（各印其行與其後三行，截 100 字）--")
for i in heads[:4]:
    print(u"L%d: %s" % (i + 1, L[i][:100]))
    for j in range(i + 1, min(i + 4, len(L))):
        print(u"    L%d: %s" % (j + 1, L[j][:100]))

# 欄之範圍：自欄首行起，至次一欄首或空行為止。
# 次欄之實形是 `* **【行為心理剖析】：**`（條列項），故界判須容條列星號——
# 第一版只認「行首即 **【」，遂把 25 欄之剖析全文吞入靶點窗（量錯層，今改）。
NEXT = re.compile(u"^\\s*(?:\\*\\s*)?(?:\\*\\*)?【")


def block(i):
    out = [L[i]]
    j = i + 1
    while j < len(L):
        s = L[j].strip()
        if not s:
            break
        if NEXT.match(L[j]):
            break
        out.append(L[j])
        j += 1
    return u"\n".join(out)

BL = [block(i) for i in heads]
print(u"\n== 乙・欄內之掛名（【…】片段）==")
print(u"欄之行數分佈：%s" % dict(collections.Counter(len(b.split(u"\n")) for b in BL)))
spans = []
for b in BL:
    spans += re.findall(u"【([^【】]{1,80})】", b)
spans = [s for s in spans if s != TAG]
print(u"欄內【…】片段總數：%d（欄 %d，已除欄名自身）" % (len(spans), len(BL)))
cnt = collections.Counter(spans)
print(u"-- 重出者（前 25）--")
for k, v in cnt.most_common(25):
    print(u"  %3d  %s" % (v, k[:78]))

print(u"\n== 丙・四重之掛（欄內『第N重』）==")
CH = u"一二三四"
tally = collections.Counter()
for b in BL:
    for m in re.finditer(u"第([一二三四1234])重", b):
        c = m.group(1)
        c = CH[int(c) - 1] if c.isdigit() else c
        tally[c] += 1
for k in CH:
    print(u"  第%s重：%d 欄次" % (k, tally[k]))
print(u"  欄內全無『第N重』者：%d／%d" % (sum(1 for b in BL if not re.search(u"第[一二三四1234]重", b)), len(BL)))

print(u"\n== 丁・他法益之掛（和合・少欲・譏嫌・慈心・敬法…）==")
KEY = [u"和合", u"少欲", u"知足", u"譏嫌", u"慈心", u"敬", u"僧團", u"威儀", u"信心", u"施主", u"檀越",
       u"貪", u"慢", u"瞋", u"癡", chr(0x60ED) + chr(0x6127), u"慚愧", u"正法", u"久住"]
for k in KEY:
    n = sum(1 for b in BL if k in b)
    print(u"  %-4s 見於 %3d 欄" % (k, n))

print(u"\n== 戊・報告所舉五事之今形（全書搜，含靶點與散文）==")
for k in [u"藏衣", u"藏缽", u"藏鉢", u"乞美食", u"七日藥", u"生草", u"便溺", u"不瞻病", u"瞻病"]:
    hits = [i + 1 for i, l in enumerate(L) if k in l]
    inbl = [i + 1 for i, b in zip(heads, BL) if k in b]
    print(u"  %-5s 全書 %2d 行｜靶點欄內 %d 行 %s" % (k, len(hits), len(inbl), inbl[:8]))
    for i in hits[:3]:
        print(u"      L%d: %s" % (i, L[i - 1][:110]))
