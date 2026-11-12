# -*- coding: utf-8 -*-
"""第三十八波・第二批（B17.2・B17.3・B19・B17.8）。

用法：python -X utf8 _work/pair38b.py [--write]
"""
import hashlib
import os
import shutil
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
J1 = os.path.join(ROOT, u"起心動念：四分律的心智顯微鏡與唯識解剖.txt")
BAK = os.path.join(ROOT, "_archive", u"備份", u"AI清理前")
WRITE = "--write" in sys.argv
CR = chr(13) + chr(10)

FIXES = [
    (J1, u"將這場心識閃電戰放慢至毫秒級，剖析其微觀相續：",
     u"**【序說】五遍行俱時而轉，本無先後**；上圖之序，取「取像先於領納」之義說——想心所安立名相，受方有苦樂之領納。"
     u"若依《成唯識論》作觸・作意・受・想・思，亦不相礙：遍行俱起，序為義說，非謂想先受生。" + CR + CR +
     u"將這場心識閃電戰放慢至毫秒級，剖析其微觀相續：", u"B17.2 序說"),
    (J1, u"（如將他人曬晾之新衣誤認作死人無主糞掃衣）。",
     u"（如將他人曬晾之新衣誤認作死人無主糞掃衣）。**不知戒之免責，唯限遮戒；性罪雖不知，仍不免。**", u"B17.3 限遮"),
    (J1, u"> **兩冊法度之一脈**：八大正理是稱量動機之**法碼**（本冊主之）",
     u"> **兩冊之界（補）**：本冊主心法與判準，後半仍多涉羯磨程序之原理；**程序之全體操作在《如法推尋》，本冊不重出**——"
     u"讀者見羯磨之名，取其在心識與責任上之意義可也。" + CR + CR +
     u"> **兩冊法度之一脈**：八大正理是稱量動機之**法碼**（本冊主之）", u"B19 邊界"),

]

b = open(J1, "rb").read()
txt = b.decode("utf-8")
for old, new, tag in [(b, c, d) for _a, b, c, d in FIXES]:
    n = txt.count(old)
    print(u"%s：%d" % (tag, n))
    if n != 1:
        raise SystemExit(u"✗ 錨不唯一：%s" % tag)
for old, new, tag in [(b, c, d) for _a, b, c, d in FIXES]:
    txt = txt.replace(old, new, 1)
nb = txt.encode("utf-8")
if (nb.count(b"\n") - nb.count(b"\r\n")) != (b.count(b"\n") - b.count(b"\r\n")):
    raise SystemExit(u"✗ 裸 LF")
print(u"%s｜%s → %s｜%d → %d B"
      % (os.path.basename(J1), hashlib.sha256(b).hexdigest()[:12],
         hashlib.sha256(nb).hexdigest()[:12], len(b), len(nb)))
if WRITE:
    if not os.path.isdir(BAK):
        os.makedirs(BAK)
    shutil.copyfile(J1, os.path.join(BAK, os.path.basename(J1) + ".pre_a38b"))
    with open(J1, "wb") as f:
        f.write(nb)
    print(u"已落盤（備份 .pre_a38b）")
else:
    print(u"乾跑：未寫檔")
