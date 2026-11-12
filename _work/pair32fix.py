# -*- coding: utf-8 -*-
"""第三十二波・外路報告之四真病（字句與計數）：
  A 卷二 總表題『十五專題』→『十六專題』（章題與全章俱作十六，含 12B）
  B 卷二 總表專題 04 之欄『未制不犯未制』→『未制不犯』（贅字）
  C 卷二 人名表『阿[少/兔]樓陀』→『阿㝹樓陀』（CBETA 組字式歸正；兩字型俱收 U+3779）
  D 卷一 正理四口訣『認錯不坐』→『錯想不坐』（免與『認罪』混讀；同書表格自作『想差阻卻』）

用法：python -X utf8 _work/pair32fix.py [--write]
"""
import hashlib
import io
import os
import shutil
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
J1 = os.path.join(ROOT, u"起心動念：四分律的心智顯微鏡與唯識解剖.txt")
J2 = os.path.join(ROOT, u"如法推尋：僧伽憲政、法權審理與修復正義.txt")
BAK = os.path.join(ROOT, "_archive", u"備份", u"AI清理前")
WRITE = "--write" in sys.argv

FIXES = [
    (J2, u"【調部十五專題法理全景對照總表】", u"【調部十六專題法理全景對照總表】", u"A 總表題"),
    (J2, u"〔專題 04〕未制不犯未制", u"〔專題 04〕未制不犯", u"B 贅字"),
    (J2, u"阿[少/兔]樓陀", u"阿㝹樓陀", u"C 組字式"),
    (J1, u"認錯不坐，遭暴自清", u"錯想不坐，遭暴自清", u"D 口訣"),
]

plan, bad = [], []
for path, old, new, tag in FIXES:
    b = open(path, "rb").read()
    txt = b.decode("utf-8")
    n = txt.count(old)
    if n != 1:
        bad.append(u"%s：命中 %d（應 1）" % (tag, n))
    plan.append((path, old, new, tag, n, b))

for msg in bad:
    print(u"✗ " + msg)
if bad:
    raise SystemExit(1)

if WRITE and not os.path.isdir(BAK):
    os.makedirs(BAK)

files = {}
for path, old, new, tag, n, b in plan:
    files.setdefault(path, b)

for path, b in files.items():
    before = hashlib.sha256(b).hexdigest()[:12]
    txt = b.decode("utf-8")
    for p2, old, new, tag, n, _ in plan:
        if p2 == path:
            txt = txt.replace(old, new, 1)
            print(u"✓ %s：%s → %s" % (tag, old[:18], new[:18]))
    nb = txt.encode("utf-8")
    after = hashlib.sha256(nb).hexdigest()[:12]
    print(u"  %s｜%s → %s｜%d → %d B｜行 %d"
          % (os.path.basename(path), before, after, len(b), len(nb), txt.count(u"\r\n")))
    if nb.count(b"\r\n") != b.count(b"\r\n"):
        raise SystemExit(u"✗ 換行數不合（改動不得動換行）")
    if WRITE:
        shutil.copyfile(path, os.path.join(BAK, os.path.basename(path) + ".pre_a32"))
        with open(path, "wb") as f:
            f.write(nb)

print(u"\n%s" % (u"已落盤（備份於 _archive/備份/AI清理前/*.pre_a32）" if WRITE else u"乾跑：未寫檔"))
