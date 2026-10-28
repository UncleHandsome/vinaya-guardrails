# -*- coding: utf-8 -*-
"""第 87 輪・外路第三十五報之真病（附錄索引一刀已於產生器落，見 gen_appendix._put）：
   甲、第八・九章第三節題之『（上半部：…）』殘留——兩章之五板塊／五重鎮俱在此節之下，無下半部；
       目錄四處同文，須成對去之。
   乙、『平鉢視他』——生造之縮略；眾學法該組始於大摶嚼聲、終於平鉢受食（第27條），改歸平實。
   丙、摩訶男繫髮自溺之詳——本律衣犍度但記王嘆其『為親里故不惜身命』與釋種剝脫露形、佛聽借衣；
       其詳出於他典，加一按語以別源流（不以他典充本律）。
   丁、七滅諍第五『覓罪相』缺巴利語，餘六俱有——補（Tassapāpiyyasikā）。
"""
import hashlib
import io
import os
import sys
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
import hulan_path as HP                                        # noqa: E402

GO = u"--go" in sys.argv
raw = io.open(HP.SRC, encoding="utf-8", newline="").read()
L = raw.split(u"\r\n")
sha0 = hashlib.sha256(raw.encode("utf-8")).hexdigest()[:12]
errs = []

REP = [
    (u"（上半部：言語與空間）", u""),
    (u"（上半部：暴力、放逸、權力與成癮）", u""),
    (u"從大摶嚼聲到平鉢視他", u"從大摶嚼聲到平鉢受食"),
]
for a, b in REP:
    n = sum(s.count(a) for s in L)
    print(u"%-22s 命中 %d" % (a, n))
    if n != 2:
        errs.append(u"錨『%s』命中 %d（宜 2：目錄與正文各一）" % (a, n))
    for k, s in enumerate(L):
        if a in s:
            L[k] = s.replace(a, b)

# 丙：摩訶男之按語（置於該段之後）
i = next((k for k, s in enumerate(L) if u"摩訶男躍入水中" in s), None)
if i is None:
    errs.append(u"丙｜摩訶男之段未見")
else:
    L[i + 1:i + 1] = [
        u"",
        u"*（按：繫髮自溺之詳，出於他典所傳；本律衣犍度但記琉璃王見而慈心，嘆其「為親里故不惜身命」，"
        u"遂放釋種，以及釋種剝脫露形、諸比丘不敢與衣、佛言「借衣」之文。此處取其義而足其文，"
        u"不以他典之詳充本律。）*",
    ]

# 丁：七滅諍第五之巴利語
i = next((k for k, s in enumerate(L) if s.startswith(u"#### 5. 覓罪相（犍度之羯磨文作")), None)
if i is None:
    errs.append(u"丁｜覓罪相之題未見")
else:
    L[i] = L[i].replace(u"#### 5. 覓罪相（犍度之羯磨文作",
                        u"#### 5. 覓罪相（Tassapāpiyyasikā；犍度之羯磨文作")

if errs:
    for e in errs:
        print(u"✗ " + e)
    sys.exit(1)
print(u"行數 %d → %d" % (len(raw.split(u"\r\n")), len(L)))
if not GO:
    print(u"（乾跑：加 --go 始寫檔）")
    sys.exit(0)
BK = HP.bakpath(u"87b")
io.open(BK, "wb").write(raw.encode("utf-8"))
out = u"\r\n".join(L)
for k in range(3):
    try:
        io.open(HP.SRC, "wb").write(out.encode("utf-8"))
        break
    except OSError as e:
        print(u"  寫檔重試 %d：%s" % (k + 1, e))
        time.sleep(2)
chk = io.open(HP.SRC, "rb").read().decode("utf-8")
print(u"已寫檔｜sha %s→%s｜回讀%s｜備份 %s" % (
    sha0, hashlib.sha256(chk.encode("utf-8")).hexdigest()[:12],
    u"全等" if chk == out else u"不等!", os.path.relpath(BK, ROOT)))
