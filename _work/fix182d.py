# -*- coding: utf-8 -*-
"""第 182 輪・刀丁：⑪動線九之兩缺卡（案例十三・尼119）。

動線九「佛門人資審查」之表今十行，行5（121〜126、127）與行10（165〜168）之條號重出已由刀甲分清；
外路第四批案11又指其漏二卡：其一為准入之總綱——受戒前所問之十三難十六遮（第十一章案例十三），
其二為尼119（度妊娠女人——第十六章案例一之條文欄與剖析俱有此條，獨此表不錄）。
"""
import os as _hp_os
import sys as _hp_sys

_ROOT = _hp_os.path.dirname(_hp_os.path.dirname(_hp_os.path.abspath(__file__)))
_hp_sys.path.insert(0, _ROOT)
_hp_sys.path.insert(1, _hp_os.path.join(_ROOT, "_work"))
import hulan_path as HP
import io
import os
import re
import sys
import hashlib

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
GO = u"--go" in sys.argv
NL = u"\r\n"
raw = io.open(HP.SRC, "rb").read()
txt = raw.decode("utf-8-sig")

R13 = u"| 第十一章案例十三 | 受戒犍度 | 十三難與十六遮——准入之總綱：先問不可懺者，次問未了之俗務 |"
R119 = u"| 第十六章案例一 | 尼單提第119條 | 收留孕婦——產子之醜聞引爆全城，事後追悔無及 |"

CUTS = [
    (u"⑪一・動線九補『准入總綱』一卡",
     NL + u"| 第十一章案例十五 | 雜犍度 |",
     NL + R13 + NL + u"| 第十一章案例十五 | 雜犍度 |"),
    (u"⑪二・動線九補『尼119』一卡",
     NL + u"| 第十六章案例一 | 尼單提第120條 |",
     NL + R119 + NL + u"| 第十六章案例一 | 尼單提第120條 |"),
]

bad = 0
for tag, a, _b in CUTS:
    n = txt.count(a)
    if n != 1:
        bad += 1
    print(u"【%s】命中 %d" % (tag, n))
print(u"判｜刀 %d 事・不中 %d" % (len(CUTS), bad))
assert bad == 0, u"有刀不中，未寫檔"

import _simpmap
import _simpdict
try:
    import pairsimp
    WATCH = set(pairsimp.WATCH)
except Exception:
    WATCH = set(u"后台干里面服沉")
SIMP = (set(_simpmap.MAP.keys()) | set(_simpdict.MAP.keys())) - WATCH
n_simp = 0
for tag, _a, b in CUTS:
    for ch in sorted({c for c in (tag + b) if c in SIMP} | {c for c in b if c in u"・"}):
        n_simp += 1
        print(u"✗【%s】禁形『%s』U+%04X" % (tag, ch, ord(ch)))
assert n_simp == 0, u"新文有禁形，未寫檔"
if not GO:
    print(u"（試跑，未寫檔）")
    sys.exit(0)

bk = HP.bakpath(u"r182d")
io.open(bk, "wb").write(raw)
for tag, a, b in CUTS:
    txt = txt.replace(a, b, 1)
L2 = txt.split(NL)
assert txt.count(u"\r") == len(L2) - 1 == txt.count(u"\n"), u"CRLF 自證失敗"
body = txt.encode("utf-8")
if raw.startswith(b"\xef\xbb\xbf"):
    body = b"\xef\xbb\xbf" + body
io.open(HP.SRC, "wb").write(body)
assert io.open(HP.SRC, "rb").read() == body, u"回讀不合"
print(u"【書】%d 行｜%d B｜sha %s｜備檔 %s" % (
    len(L2), len(body), hashlib.sha256(body).hexdigest()[:12], os.path.basename(bk)))
i0 = next(i for i, s in enumerate(L2) if s.startswith(u"## 九、佛門人資審查"))
rows = [s for s in L2[i0:i0 + 24] if s.startswith(u"| 第")]
print(u"覆量｜動線九今 %d 卡" % len(rows))
for r in rows:
    print(u"   %s" % r[:104])
