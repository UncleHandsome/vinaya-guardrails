# -*- coding: utf-8 -*-
"""第三十八波・收尾批（B17.8・B17.7・C1/C10）。

用法：python -X utf8 _work/pair38c.py [--write]
"""
import hashlib
import os
import shutil
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
J2 = os.path.join(ROOT, u"如法推尋：僧伽憲政、法權審理與修復正義.txt")
BAK = os.path.join(ROOT, "_archive", u"備份", u"AI清理前")
WRITE = "--write" in sys.argv
CR = chr(13) + chr(10)
F = chr(96) * 3

BOX = (u"**【三步極簡算定（執事用）】**" + CR + CR + F + u"text" + CR +
       u"第一步　定基數：以最長之罪為底（同罪以本罪），不併加。" + CR +
       u"第二步　減已服：行治中已服之清淨日，依修合折抵；遇本日治則清零重起。" + CR +
       u"第三步　加覆藏：每跨一次明相未發露，加一日；發露即止。" + CR +
       u"　　　　　（失宿一夜：唯該夜不成就，期滿順延一日，不清零。）" + CR +
       F + CR + CR +
       u"**【範例】** 見同章第三節之修合別住沙盤（含「舊罪長於新罪」之變例），"
       u"依上三步套入即可；本章不另造數，免與沙盤牴觸。" + CR + CR)

FIXES = [
    (u"* **從嚴懲處**：查實確係詐狂脫罪者，其原本之罪相從嚴頂格論處，並額外加判欺誑大眾罪。",
     u"* **善意不知之阻卻**：若當事人善意不知而誤述事實（非明知其偽），阻卻欺誑之故意；"
     u"惟惡意隱匿、明知其偽而故作者，仍以故妄語論。" + CR +
     u"* **從嚴懲處**：查實確係詐狂脫罪者，其原本之罪相從嚴頂格論處，並額外加判欺誑大眾罪。", u"B17.8"),
    (u"### 第三節　心理時間對沖算定力學——「破曉明相出」之自然法時間觀",
     u"**【競合之序】** 同一行治期內，若新罪應本日治、舊罪應修合別住者，**先本日治、後修合別住**："
     u"本日治清零之後，再以修合折抵舊罪；不得同時併算，亦不得以舊罪折抵新罪之清零。" + CR + CR +
     u"### 第三節　心理時間對沖算定力學——「破曉明相出」之自然法時間觀", u"B17.7"),
    (u"### 第十一章　意喜勞役防線與六大急難時效合法凍結體系",
     BOX + u"### 第十一章　意喜勞役防線與六大急難時效合法凍結體系", u"C1/C10"),
]

b = open(J2, "rb").read()
txt = b.decode("utf-8")
for old, new, tag in FIXES:
    n = txt.count(old)
    print(u"%s：%d" % (tag, n))
    if n != 1:
        raise SystemExit(u"✗ 錨不唯一：%s" % tag)
for old, new, tag in FIXES:
    txt = txt.replace(old, new, 1)
nb = txt.encode("utf-8")
if (nb.count(b"\n") - nb.count(b"\r\n")) != (b.count(b"\n") - b.count(b"\r\n")):
    raise SystemExit(u"✗ 裸 LF")
print(u"%s｜%s → %s｜%d → %d B"
      % (os.path.basename(J2), hashlib.sha256(b).hexdigest()[:12],
         hashlib.sha256(nb).hexdigest()[:12], len(b), len(nb)))
if WRITE:
    if not os.path.isdir(BAK):
        os.makedirs(BAK)
    shutil.copyfile(J2, os.path.join(BAK, os.path.basename(J2) + ".pre_a38c"))
    with open(J2, "wb") as f:
        f.write(nb)
    print(u"已落盤（備份 .pre_a38c）")
else:
    print(u"乾跑：未寫檔")
