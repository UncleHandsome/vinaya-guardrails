# -*- coding: utf-8 -*-
"""第三十三波・境想雙矩陣補兩列（皆以本地語料取證）：
  A 偷盜矩陣補『無主物｜有主物疑』——語料：『無主物疑取五錢若過五錢偷蘭遮』
  B 殺生矩陣補『畜生｜畜生想』——語料：『若比丘故殺畜生命者波逸提』

用法：python -X utf8 _work/pair33fix.py [--write]
"""
import hashlib
import os
import shutil
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
J1 = os.path.join(ROOT, u"起心動念：四分律的心智顯微鏡與唯識解剖.txt")
BAK = os.path.join(ROOT, "_archive", u"備份", u"AI清理前")
WRITE = "--write" in sys.argv

A_OLD = u"| **無主物** | 有主物想 | 妄執有主，下手偷盜五錢以上 | **偷蘭遮（客體不能之未遂中罪）** |"
A_NEW = (A_OLD + u"\r\n"
         u"| **無主物** | **有主物疑** | 客體無主，心疑其有主而仍起盜心，取五錢以上 | "
         u"**偷蘭遮（客體不能兼生疑，律文仍結中罪；本地語料：『無主物疑取五錢若過五錢偷蘭遮』）** |")

B_OLD = u"| **畜生** | 人想 | 誤鹿為仇人而射殺，鹿死 | **殺人未遂偷蘭遮**（畜生分無殺思不犯） |"
B_NEW = (B_OLD + u"\r\n"
         u"| **畜生** | **畜生想** | 如實知為畜生，故斷其命 | "
         u"**波逸提（故殺畜生；律文：『若比丘故殺畜生命者波逸提』）** |")

b = open(J1, "rb").read()
txt = b.decode("utf-8")
bad = []
for tag, old in ((u"A 偷盜矩陣", A_OLD), (u"B 殺生矩陣", B_OLD)):
    n = txt.count(old)
    print(u"%s：錨命中 %d" % (tag, n))
    if n != 1:
        bad.append(tag)
if bad:
    raise SystemExit(u"✗ 錨不唯一：%s" % u"、".join(bad))

before = hashlib.sha256(b).hexdigest()[:12]
txt = txt.replace(A_OLD, A_NEW, 1).replace(B_OLD, B_NEW, 1)
nb = txt.encode("utf-8")
print(u"%s｜%s → %s｜%d → %d B｜行 %d"
      % (os.path.basename(J1), before, hashlib.sha256(nb).hexdigest()[:12],
         len(b), len(nb), nb.count(b"\r\n")))
if nb.count(b"\r\n") != b.count(b"\r\n") + 2:
    raise SystemExit(u"✗ 換行數應恰增 2（兩個插入行）")
if WRITE:
    if not os.path.isdir(BAK):
        os.makedirs(BAK)
    shutil.copyfile(J1, os.path.join(BAK, os.path.basename(J1) + ".pre_a33"))
    with open(J1, "wb") as f:
        f.write(nb)
    print(u"已落盤（備份 .pre_a33）")
else:
    print(u"乾跑：未寫檔")
