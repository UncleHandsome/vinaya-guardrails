# -*- coding: utf-8 -*-
"""第三十六波・外路第三十六報告之六刀：
  A 卷一 案卷89：刪『琉璃太子之母末利夫人』之誤註（本律未載其母之名）
  B 卷一 但書三：大妄語無受話對象之限（舊誤作『向未受大戒之在家人或沙彌』——那是波逸提第八）
  C 卷二 如草覆地：羯磨為『白』（單白）而非『白二』
  D 卷二 附錄一：六個分組標題補『含分支共 N 條目』（宣告數為案號數，讀者所見為條目數）
  E 卷二 二部僧：補〔單向之界〕一段（唯尼部送大僧覆審，非對等互衡）

用法：python -X utf8 _work/pair36fix.py [--write]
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
    (J1, u"（琉璃太子之母末利夫人原為釋迦族婢女身份）",
     u"（諸釋種以『婢子所生』相辱；其母之名，本冊所依之《四分律》六十卷未載）",
     u"A 琉璃之母", 1),
    (J1, u"凡未證言證，向未受大戒之在家人或沙彌宣說自己得禪定",
     u"凡未證言證，向**任何人**（比丘・比丘尼・沙彌・白衣皆然）宣說自己得禪定",
     u"B 大妄語對象", 1),
    (J2, u"說白僧唱白二羯磨，全員默然通過；",
     u"說白僧**作白（單白羯磨，非白二；律文『應作白如草覆地懺……白如是』）**，"
     u"全員默然通過；白已，兩眾代表各自作草覆地懺悔；",
     u"C 草覆地單白", 1),
    (J2, u"##### 1. 【貪心所】（耽著、聚斂、索取、佔有，共 34 案）",
     u"##### 1. 【貪心所】（耽著、聚斂、索取、佔有，共 34 案；含分支共 38 條目）", u"D1", 1),
    (J2, u"##### 2. 【瞋心所】（忿怒、結恨、嫉妒、怨懟、殘害，共 20 案）",
     u"##### 2. 【瞋心所】（忿怒、結恨、嫉妒、怨懟、殘害，共 20 案；含分支共 21 條目）", u"D2", 1),
    (J2, u"##### 3. 【癡心所】（無明、散亂、放逸、盲從、事實差誤，共 26 案）",
     u"##### 3. 【癡心所】（無明、散亂、放逸、盲從、事實差誤，共 26 案；含分支共 27 條目）", u"D3", 1),
    (J2, u"##### 4. 【慢心所】（高舉、自盛、恃老、爭位，共 15 案）",
     u"##### 4. 【慢心所】（高舉、自盛、恃老、爭位，共 15 案；含分支共 16 條目）", u"D4", 1),
    (J2, u"##### 8. 【止犯心智】（懈怠放逸、推諉卸責、度人未審，共 6 案）",
     u"##### 8. 【止犯心智】（懈怠放逸、推諉卸責、度人未審，共 6 案；含分支共 7 條目）", u"D5", 1),
    (J2, u"##### 9. 【非染污端】（清淨心與無記軌，共 38 案）",
     u"##### 9. 【非染污端】（清淨心與無記軌，共 38 案；含分支共 43 條目）", u"D6", 1),
    (J2, u"#### 一、雙院分立的法政實質：一部之偏不得決定一人之去留",
     u"> **〔單向之界〕** 此制為**單向覆審**：唯尼部之受具與出罪須送大僧覆審；"
     u"比丘僧之受具與出罪，尼部無覆審權。兩院非對等互衡，勿逕以現代兩院制相比附。\n\n"
     u"#### 一、雙院分立的法政實質：一部之偏不得決定一人之去留",
     u"E 二部僧單向", 1),
]

files = {}
for path, old, new, tag, want in FIXES:
    b = files.get(path) or open(path, "rb").read()
    files[path] = b
    n = b.decode("utf-8").count(old)
    print(u"%s：錨命中 %d" % (tag, n))
    if n != want:
        raise SystemExit(u"✗ 錨數不合：%s（得 %d，應 %d）" % (tag, n, want))

for path in files:
    b = files[path]
    txt = b.decode("utf-8")
    for p2, old, new, tag, want in FIXES:
        if p2 == path:
            txt = txt.replace(old, new, 1)
    nb = txt.encode("utf-8")
    if nb.count(b"\r\n") != b.count(b"\r\n"):
        raise SystemExit(u"✗ 換行數變動：%s" % os.path.basename(path))
    print(u"  %s｜%s → %s｜%d → %d B"
          % (os.path.basename(path), hashlib.sha256(b).hexdigest()[:12],
             hashlib.sha256(nb).hexdigest()[:12], len(b), len(nb)))
    if WRITE:
        if not os.path.isdir(BAK):
            os.makedirs(BAK)
        shutil.copyfile(path, os.path.join(BAK, os.path.basename(path) + ".pre_a36"))
        with open(path, "wb") as f:
            f.write(nb)

print(u"\n%s" % (u"已落盤（備份 .pre_a36）" if WRITE else u"乾跑：未寫檔"))
