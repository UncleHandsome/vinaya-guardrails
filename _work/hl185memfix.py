# -*- coding: utf-8 -*-
"""第 185 輪・帳文之修（三處數與一則新教）：帳文自身亦是產物，器改則帳須隨改。

所修：
  ① hl185memchk 之目數 61→72（癸軸於入帳後始活，故初量 61 非全量）。
  ② 積輪推導之述：初版「NNN>183」會誤計舊系之「第 244 輪附」，今述其真法。
  ③ 自犯十六則→十七則，並增第 17 則（編號系屬不唯一之誤計）。
用法：python -X utf8 _work/hl185memfix.py
"""
import io
import os
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
MEM = os.path.join(os.path.expanduser(u"~"), u".qoder", u"projects",
                   u"C--Users-lionc-OneDrive-----------------", u"memory")
P = os.path.join(MEM, u"project-hulan-book-cases.md")
NL = chr(13) + chr(10)
s = io.open(P, encoding="utf-8", newline="").read()
if u"72 合・0 不合" in s:
    print(u"帳已修（72 合），勿重跑；行尾之治見 hl185memfix2.py")
    sys.exit(0)
i0 = s.find(u"## 第 185 輪")
assert i0 > 0, u"無 185 帳"

FIX = [
    (u"（帳文之事實覆核・十軸・61 合・0 不合）",
     u"（帳文之事實覆核・十軸・72 合・0 不合）"),
    (u"`hl185memchk` **61 合・0 不合**（十軸・含七單子進程實跑與跑批同齡自證）。",
     u"`hl185memchk` **72 合・0 不合**（十軸・含七單子進程實跑・跑批同齡自證・帳文之數對合）。"),
    (u"其數由帳內輪條實算（`## 第 NNN 輪` 之 NNN>183 者二），非遞加舊帳。",
     u"其數由帳內輪條實算：取末次「**印面重建**」之輪號（183）為基準，"
     u"數其後**有日期**（`（2026-`）之輪條（184・185），非遞加舊帳。"),
    (u"### 五・自犯與程序（十六則）", u"### 五・自犯與程序（十七則）"),
]
for old, new in FIX:
    n = s.count(old)
    print(u"錨命中 %d｜%s" % (n, old[:52]))
    assert n == 1, u"錨不唯一：" + old[:40]
    s = s.replace(old, new, 1)

ANCHOR = u"**教：疑己犯舊案時先量今檔，勿以舊稿之文定罪（「舊輪實測亦是宣稱」之反面亦然）。**"
assert s.count(ANCHOR) == 1
NEW17 = ANCHOR + NL + u"""17. **積輪之推導誤計他系輪條**——初版以「`## 第 NNN 輪` 之 NNN>183」逕數，
    然帳中另有舊系之「**第 244 輪附**：驗收尺之戊由手抄樣本改為送排檔自算」**無日期**，
    遂誤計 3；入帳前之所以得 2，乃 **184＋244 之偶合**，非真推導。
    今改：取末次「**印面重建**」之輪號為基準，數其後**有日期**（`（2026-`）之輪條。
    **教：以編號大小為鍵之推導，須先證其編號系屬唯一；帳內混有他系之附條即誤計。
    又「初量恰合」不足證其法之對——須於帳文變動後重跑，乃見其病。**"""
s = s.replace(ANCHOR, NEW17, 1)

io.open(P, "w", encoding="utf-8", newline="").write(s)
r = io.open(P, encoding="utf-8", newline="").read()
assert r == s, u"回讀不合"
for _o, nw in FIX:
    assert r.count(nw) == 1, u"新文不唯一"
assert u"17. **積輪之推導誤計他系輪條**" in r
print(u"\n修帳成｜%d B｜185 帳起於字元 %d" % (len(r.encode("utf-8")), r.find(u"## 第 185 輪")))

import sys as _s
_s.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _simpmap
import _simpdict
M = set(_simpmap.MAP) | set(_simpdict.MAP)
E = r[r.find(u"## 第 185 輪"):]
h = sorted({c for c in E if c in M})
print(u"帳文簡形（俱引證之形，宜目驗）：%s" % u"".join(h))