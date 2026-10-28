# -*- coding: utf-8 -*-
"""第 88 輪・外路第三十六報之真病（其四項已於 87 輪修畢：上半部×2・附錄索引・平鉢視他・摩訶男）：
   甲、十線地圖第八線之條號：第十五章案例二實為『第121～127、165～168條』（其題自明），
       圖上誤作『121～127、129～131、168』——129 屬案外之條目、131 屬案例三。
   乙、『次弟』→『次第』（全書次第 14 見，此為孤例之誤）。
   丙、導讀指南三類讀者俱未及第二部（第41～138頁，全書最厚）——於第一類補之。
   丁、第一章『波逸提第10條／第56條』——波逸提兼攝捨墮與單提，讀者無以辨；全書成例作『單提第N條』，歸一。
   戊、『六次「佛言聽」』——六答之中三作『聽』、三作『無犯』（病者無犯・為守護故無犯・若為堅牢無犯），
       引號內之宣稱失實；改『六度佛為開緣』（目錄・案例題・十線・剖析四處同文）。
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
    (u"尼單提第121～127、129～131、168條", u"尼單提第121～127、165～168條", 1),
    (u"兩事之次弟亦從本律", u"兩事之次第亦從本律", 1),
    (u"波逸提第10條", u"單提第10條", 1),
    (u"波逸提第56條", u"單提第56條", 1),
    (u"五次「我不敢」、六次「佛言聽」", u"五次「我不敢」、六度佛為開緣", 3),
    (u"五次「我不敢」與六次「佛言聽」", u"五次「我不敢」與六度佛為開緣", 1),
]
for a, b, want in REP:
    n = sum(s.count(a) for s in L)
    print(u"%-34s 命中 %d（宜 %d）" % (a, n, want))
    if n != want:
        errs.append(u"錨『%s』命中 %d（宜 %d）" % (a, n, want))
    for k, s in enumerate(L):
        if a in s:
            L[k] = s.replace(a, b)

# 丙：導讀補第二部
i = next((k for k, s in enumerate(L) if u"建議通讀全書。特別是**【第一部（理論奠基）】**" in s), None)
if i is None:
    errs.append(u"丙｜導讀之句未見")
else:
    L[i] = L[i].replace(
        u"建議通讀全書。特別是**【第一部（理論奠基）】**與**【第四部（宗派義理）】**",
        u"建議通讀全書，其中**【第二部（比丘戒的防禦體系）】**乃戒相之現場解剖，可按戒次隨查；"
        u"特別是**【第一部（理論奠基）】**與**【第四部（宗派義理）】**")

if errs:
    for e in errs:
        print(u"✗ " + e)
    sys.exit(1)
print(u"行數 %d → %d" % (len(raw.split(u"\r\n")), len(L)))
if not GO:
    print(u"（乾跑：加 --go 始寫檔）")
    sys.exit(0)
BK = HP.bakpath(u"88a")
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
