# -*- coding: utf-8 -*-
"""第三十八波・第一批（B1・B3・B12・B4・B17.1・B20）。

用法：python -X utf8 _work/pair38a.py [--write]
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
CR = chr(13) + chr(10)

FIXES = [
    # B1 觸與法益之措辭
    (J1, u"* **法理本相**：根、境、識三者和合，觸心所（Sparśa）警醒接通，客觀法益現前。",
     u"* **法理本相**：根、境、識三者和合，觸心所（Sparśa）警醒接通。**「觸」是能緣之心所，「法益現前」是所緣之客觀面**——"
     u"二者一為心識事件、一為評價客體，不可混同：觸但明「已相接」，法益現前則明「所接者為何、其歸屬誰屬」。", u"B1 觸"),

    # B3 捨受三層
    (J1, u"##### 2. 思（Cetanā·驅役心智造作三階流轉）",
     u"* **捨受之三層（補）**：①**五識相應之捨受**，是身受之無記（不苦不樂）；②**第六意識相應之捨受**，是心受之捨，通善・不善・無記；"
     u"③**聖者之捨**，與行捨相應，非無記之零度。本書論「遭暴無樂」，所取者為身受與染污心受之捨；"
     u"第六意識之捨受，須與行捨別觀，不得逕以「無記」概之。" + CR + CR +
     u"##### 2. 思（Cetanā·驅役心智造作三階流轉）", u"B3 捨受"),

    # B12 二諦界說
    (J1, u"> **【二諦四疆之憲政格言】**",
     u"> **〔界說〕** 本書借「二諦」之名，非取中觀之二諦實相：**世俗諦**者，指僧團與國法所共許之行事秩序（身口表業、程序與處分）；"
     u"**勝義諦**者，指業果與發心之究竟照臨（意業、菩提心）。二者非本體與現象之形上二分，乃**治理與觀照之二層**；"
     u"讀者取其分域之用，勿以宗義相繩。" + CR + CR +
     u"> **【二諦四疆之憲政格言】**", u"B12 二諦"),

    # B4 法人票票等值
    (J2, u"* **絕對禁止挪用『八敬法』剝奪女眾投票權**：",
     u"* **票票等值之界**：世俗法人之表決，受實定法「一人一票、票票等值」之拘束；宗教倫理之敬法（含八敬法）"
     u"不得對抗法人章程之平等表決，亦不得作為限制女眾被選舉權之依據；" + CR +
     u"* **絕對禁止挪用『八敬法』剝奪女眾投票權**：", u"B4 法人"),

    # B17.1 增上慢之教誡
    (J1, u"* **真證量之遮防**：",
     u"* **無犯仍應教誡**：增上慢者雖依正理四宣告無犯，仍應教誡——未得謂得之語，縱無欺心，已啟大妄語之嫌；"
     u"宜默然自省，不復稱說。" + CR +
     u"* **真證量之遮防**：", u"B17.1 教誡"),

    # B20 咬合表之白話過渡
    (J1, u"### 第二節　「三階思 ╳ 三時心」時序咬合表",
     u"### 第二節　「三階思 ╳ 三時心」時序咬合表" + CR + CR +
     u"上一節把一念拆成五遍行、再把造業拆成三階思；本節只答一問：**這三階，與律制的三時心，怎樣對得上？**"
     u"對得上，斷案才有時間軸；對不上，定罪便只能靠印象。下表即為此對位。", u"B20 過渡"),
]

files = {}
for path, old, new, tag in FIXES:
    b = files.get(path) or open(path, "rb").read()
    files[path] = b
    n = b.decode("utf-8").count(old)
    print(u"%s：%d" % (tag, n))
    if n != 1:
        raise SystemExit(u"✗ 錨不唯一：%s" % tag)

for path in files:
    b = files[path]
    txt = b.decode("utf-8")
    for p2, old, new, tag in FIXES:
        if p2 == path:
            txt = txt.replace(old, new, 1)
    nb = txt.encode("utf-8")
    if (nb.count(b"\n") - nb.count(b"\r\n")) != (b.count(b"\n") - b.count(b"\r\n")):
        raise SystemExit(u"✗ 裸 LF：%s" % os.path.basename(path))
    print(u"  %s｜%s → %s｜%d → %d B"
          % (os.path.basename(path), hashlib.sha256(b).hexdigest()[:12],
             hashlib.sha256(nb).hexdigest()[:12], len(b), len(nb)))
    if WRITE:
        if not os.path.isdir(BAK):
            os.makedirs(BAK)
        shutil.copyfile(path, os.path.join(BAK, os.path.basename(path) + ".pre_a38a"))
        with open(path, "wb") as f:
            f.write(nb)

print(u"\n%s" % (u"已落盤（備份 .pre_a38a）" if WRITE else u"乾跑：未寫檔"))
