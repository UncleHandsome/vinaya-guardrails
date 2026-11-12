# -*- coding: utf-8 -*-
"""第三十四波・外路第三十四報告之四刀：
  A 卷二 凡例第七律：跨卷承諾過寬（謂凡判例之臨床深描俱在卷一之卡，而卷一今只二十六卡）
  B 卷一 案卷12 解剖層：放狗案誤標『想差』——比丘明知其為有主之物，非取相錯位，乃無盜心
  C 卷二 第四節 節題：作『羯磨防癱瘓』而所論者為執事會之表決（名實不符）
  D 卷二 覆藏行舍羅：只設一受籌器，則『自取之籌』與『所擇之票』無以相應（物理介質缺）

用法：python -X utf8 _work/pair34fix.py [--write]
"""
import hashlib
import os
import shutil
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
J1 = os.path.join(ROOT, u"起心動念：四分律的心智顯微鏡與唯識解剖.txt")
J2 = os.path.join(ROOT, u"如法推尋：僧伽憲政、法權審理與修復正義.txt")
BAK = os.path.join(ROOT, "_archive", u"備份", u"AI清理前")
WRITE = "--write" in sys.argv

FIXES = [
    (J2,
     u"凡判例之心靈解剖（臨床深描）在姊妹篇《起心動念》之【案卷】卡，以號索之即可，行文不逐處冠以冊名。",
     u"凡**入選為臨床深描之案**，其心靈解剖在姊妹篇《起心動念》之【案卷】卡（今二十六卡），以號索之即可；"
     u"**未入選者，其法相唯在本冊之集群矩陣與附錄二**，勿向彼冊強索。行文不逐處冠以冊名。",
     u"A 跨卷承諾"),
    (J1,
     u"1. 【前段：純淨悲憫（想差阻卻盜心）】：",
     u"1. 【前段：純淨悲憫（無盜心阻卻故意；此非想差——比丘明知其為有主之物）】：",
     u"B 想差標籤"),
    (J2,
     u"### 第四節　羯磨防癱瘓之利益迴避法相：親教門徒與直接涉案者之迴避",
     u"### 第四節　執事會防癱瘓之利益迴避法相：親教門徒與直接涉案者之迴避",
     u"C 節題名實"),
    (J2,
     u"**取籌之後，另設一覆布之受籌器（或由行籌人持缽私收），比丘於布下將所取之籌投入——領票與投開票二器分立，方成閉環**",
     u"**取籌之後，另設二覆布之受籌器（一白一黑，各覆其布；或由行籌人持二缽私收），"
     u"比丘於布下將所取之籌投入自擇之一器——所投之器即其所擇，領票與投開票二器分立，方成閉環**",
     u"D 行籌介質"),
]

files = {}
for path, old, new, tag in FIXES:
    b = files.get(path) or open(path, "rb").read()
    files[path] = b
    n = b.decode("utf-8").count(old)
    print(u"%s：錨命中 %d" % (tag, n))
    if n != 1:
        raise SystemExit(u"✗ 錨不唯一：%s" % tag)

for path in files:
    b = files[path]
    txt = b.decode("utf-8")
    for p2, old, new, tag in FIXES:
        if p2 == path:
            txt = txt.replace(old, new, 1)
            print(u"✓ %s" % tag)
    nb = txt.encode("utf-8")
    if nb.count(b"\r\n") != b.count(b"\r\n"):
        raise SystemExit(u"✗ 換行數變動：%s" % os.path.basename(path))
    print(u"  %s｜%s → %s｜%d → %d B"
          % (os.path.basename(path), hashlib.sha256(b).hexdigest()[:12],
             hashlib.sha256(nb).hexdigest()[:12], len(b), len(nb)))
    if WRITE:
        if not os.path.isdir(BAK):
            os.makedirs(BAK)
        shutil.copyfile(path, os.path.join(BAK, os.path.basename(path) + ".pre_a34"))
        with open(path, "wb") as f:
            f.write(nb)

print(u"\n%s" % (u"已落盤（備份 .pre_a34）" if WRITE else u"乾跑：未寫檔"))
