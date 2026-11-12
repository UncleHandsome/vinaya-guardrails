# -*- coding: utf-8 -*-
"""第三十九波・B17.6：四種僧物 × 數位資產之四分俱全圖。

用法：python -X utf8 _work/pair39a.py [--write]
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

OLD = (u"* **第四分・十方現前**：亡僧遺物中已受用者——**界內現前僧應分**，"
       u"先償瞻病與囑付，方入均分（詳本章末案卷 104）。")
BOX = (u"```text" + CR +
       u"【四種僧物 × 數位資產（四分俱全）】" + CR +
       u"第一分・常住常住：官方網域、商標、官方帳號——不可分割、不可買賣。" + CR +
       u"第二分・十方常住：共用之數位設備、頻寬、平台授權——十方來僧皆有分，不得私授。" + CR +
       u"第三分・現前現前：當期廣告分潤、直播打賞、小額贊助——現前僧平等受用。" + CR +
       u"第四分・十方現前：亡僧裝置、私密筆記、未刊稿與電子版稅——界內現前僧應分，先償瞻病與囑付。" + CR +
       F + CR)

b = open(J2, "rb").read()
txt = b.decode("utf-8")
n = txt.count(OLD)
print(u"錨：%d" % n)
if n != 1:
    raise SystemExit(u"✗ 錨不唯一")
txt = txt.replace(OLD, OLD + CR + BOX, 1)
nb = txt.encode("utf-8")
if (nb.count(b"\n") - nb.count(b"\r\n")) != (b.count(b"\n") - b.count(b"\r\n")):
    raise SystemExit(u"✗ 裸 LF")
print(u"%s｜%s → %s｜%d → %d B"
      % (os.path.basename(J2), hashlib.sha256(b).hexdigest()[:12],
         hashlib.sha256(nb).hexdigest()[:12], len(b), len(nb)))
if WRITE:
    if not os.path.isdir(BAK):
        os.makedirs(BAK)
    shutil.copyfile(J2, os.path.join(BAK, os.path.basename(J2) + ".pre_a39a"))
    with open(J2, "wb") as f:
        f.write(nb)
    print(u"已落盤")
else:
    print(u"乾跑：未寫檔")
