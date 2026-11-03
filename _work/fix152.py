# -*- coding: utf-8 -*-
"""第 152 輪・尼三十捨墮之體例五刀（內容之同制／特設 ≠ 律文之裸宣／別起）。

量（`_work/_r152_*.py`・只讀）：
  本地 22-30 檔「三十捨墮法」一段＝第1〜18條，界標（一竟）〜（十八竟）俱在，段長 23〜382 字，
    十七條（除第2條）但宣戒相，無別立之制戒因緣（第1條前唯有一記結戒之式）。
  「三十捨墮法之二」以下＝第19〜30條，界標接連（十九竟）〜（三十竟），每條 524〜1268 字，
    各有起結與全段因緣；第27條（非時衣）正在此班。
書以『同制／特設』劃分乃依戒文之內容，與律之體例是兩軸；兩軸相交處有兩條易位：
  第2條（離五衣宿，內容不共而律文裸宣）、第27條（內容同制而律文別起全段因緣）。
刀只正其體例之述，不動其分組之义（分組屬作者之讀法，書中已自標）。
用法：python -X utf8 _work/fix152.py [--go]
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
import hulan_path as HP
import _tk
import corpslice as CS
import _simpdict as SD
try:
    import _simpmap as SM
except Exception:
    SM = None
MAP = dict(SD.MAP)
if SM is not None:
    MAP.update(SM.MAP)
CR = chr(13) + chr(10)
V = CS.V

HEQ = V(u"云何六群比丘尼！以非時衣受作時衣", True)

CUTS = [
    (4535, u"無別宣因緣",
     u"1. **十八條與大僧同制之條（戒本連誦，無別宣因緣）：**",
     u"1. **十八條與大僧同制之條（多在一氣連誦之段，但宣戒相）：**"),
    (4537, u"一句呵責",
     u"這十八條在《四分律》原文中，除第27條留有「云何六群比丘尼以非時衣受作時衣」之一句呵責外，"
     u"其餘十七條在尼犍度中皆無獨立的制戒因緣故事，律文僅宣其戒相，"
     u"其犯相、開緣與治法完全照準比丘戒（甲部）同名條目執行。",
     u"這十八條之中，第1條與第3〜18條凡十七條，在本地「三十捨墮法」一段但宣戒相——自（一竟）至（十八竟）一氣連數，"
     u"無別立之制戒因緣故事（第1條前只有一記結戒之式），其犯相、開緣與治法亦不逐條別解，一以比丘戒（甲部）同名條目為準。"
     u"唯第27條在下段（十九竟〜三十竟），與諸不共之條同例，各有起結、各有一段因緣："
     u"六群比丘尼以非時衣受作時衣，自諸比丘尼嫌責、白佛，至佛陀呵責結戒俱足（其呵責詞作%s）。" % HEQ),
    (4539, u"具足獨立因緣與微觀心理學",
     u"2. **十二條女眾特設之核心深解條目（具足獨立因緣與微觀心理學）：**",
     u"2. **十二條女眾特設之核心深解條目（十一條在下段、各有因緣；第2條除外，說見下文）：**"),
    (4540, u"第2條（離五衣宿）",
     u"包含第2條（離五衣宿）",
     u"包含第2條（離五衣宿——此條就比丘端之離衣宿戒改「三衣」為「五衣」而立，"
     u"律於尼端但宣其文，不別起因緣）"),    (4543, u"十八條只在戒本裡連誦一遍",
     u"#### （三） 十八條只在戒本裡連誦一遍（尼捨墮第1、3、4、5、6、7、8、9、10、11條，"
     u"第12、13、14、15、16、17、18、27條）",
     u"#### （三） 十七條在連誦之段，第二十七條別起（尼捨墮第1、3〜18條）"),
    (4545, u"而又留有因緣一句",
     u"唯第二十七條在各別起結之班，而又留有因緣一句：",
     u"唯第二十七條在下段各別起結之班，留有一段因緣（非只一句）："),
    (4545, u"餘皆作『當如是說』",
     u"餘皆作『當如是說』", u"餘皆作「當如是說」"),
]

GO = u"--go" in sys.argv[1:]
raw = io.open(HP.SRC, encoding="utf-8", newline=u"").read()
L = raw.split(CR)
N0 = len(L)
print(u"【起】正本 %s 行・%d B・sha %s" % (N0, len(raw.encode("utf-8")),
                                         hashlib.sha256(raw.encode("utf-8")).hexdigest()[:12]))
print(u"【刀】%d 事・涉行 %d 行" % (len(CUTS), len(set(c[0] for c in CUTS))))

newL = list(L)
for ln, key, old, new in CUTS:
    line = newL[ln - 1]
    assert key in line, u"鑰不中 L%d｜%s" % (ln, key)
    c = line.count(old)
    assert c == 1, u"舊文非唯一 L%d｜%d 見｜%s" % (ln, c, old[:30])
    b0 = line.count(u"「") - line.count(u"」")
    nl = line.replace(old, new)
    b1 = nl.count(u"「") - nl.count(u"」")
    assert b0 == b1, u"引號 balance 變了 L%d｜%d→%d" % (ln, b0, b1)
    newL[ln - 1] = nl
CH = sorted(set(c[0] for c in CUTS))
out = CR.join(newL)

bad = []
for i in CH:
    l = newL[i - 1]
    if l.count(u"**") % 2:
        bad.append((u"粗體奇數", i))
    if u"\u30fb" in l:
        bad.append((u"禁形 U+30FB", i))
    for ch in sorted(set(c for c in l if c in MAP)):
        bad.append((u"簡形 U+%04X %s L%d" % (ord(ch), ch, i), i))
    n = len(_tk.norm(re.sub(r"\s*", u"", l)))
    if n > 320:
        bad.append((u"段長 %d 字・逾 320 L%d" % (n, i), i))
    for m in re.finditer(u"[。！？；]\u300d[。！？；]", l):
        bad.append((u"疊點 L%d" % i, i))
print(u"【檢】病 %d 事｜%s" % (len(bad), u"・".join(b[0] for b in bad) or u"無"))
for kw in (u"一句呵責", u"十八條只在戒本裡連誦一遍", u"具足獨立因緣", u"在尼犍度中皆無"):
    print(u"   殘留・%-14s %d" % (kw, out.count(kw)))
print(u"【量】%s 行 → %s 行｜%d B → %d B" % (N0, len(newL), len(raw.encode("utf-8")),
                                            len(out.encode("utf-8"))))
assert not bad, u"先平檢"
if not GO:
    for i in CH:
        print(u"\n—— L%d ——\n%s" % (i, newL[i - 1]))
    sys.exit(0)
BK = HP.bakpath(u"r152")
io.open(BK, "wb").write(raw.encode("utf-8"))
io.open(HP.SRC, "wb").write(out.encode("utf-8"))
assert io.open(HP.SRC, encoding="utf-8", newline=u"").read() == out
print(u"【入冊】備份 %s・行 %s・sha %s" % (os.path.basename(BK), len(newL),
                                         hashlib.sha256(out.encode("utf-8")).hexdigest()[:12]))
