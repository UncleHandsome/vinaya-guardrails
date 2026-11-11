# -*- coding: utf-8 -*-
"""第 163 輪・十一線改三層檢索模組＋部派對勘抽入附錄（報告⑩・奉丁令）。

三層各依一維：模組一依人物（跋難陀・迦留陀夷），模組二依情境之物理設置（空間光線・醫療照護・微觀生態），
模組三依制度運作（議事・言語秩序・公信力・人資・降級）。原第十一線（四分與五分之鏡）屬文獻異文比對，
抽出為附錄之「部派律典對勘專題」（由 gen_appendix 承接，故漂移檢仍得以器今態對合）。
線仍作 `## N、`（mapchk 之線序・導引・現代維度三檢得以不动），模組作 `## 【模組N　…】`，
mapchk 只須排除模組於線計之外。線號重編（舊十→新五，舊五〜九→新六〜十），其遠指三處同改。
用法：python -X utf8 _work/fix163.py [--go]
"""
import io
import os
import re
import sys
import hashlib

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, u"_work"))
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
import hulan_path as HP  # noqa: E402
import _simpdict as SD  # noqa: E402
try:
    import _simpmap as SM
except Exception:
    SM = None
MAP = dict(SD.MAP)
if SM is not None:
    MAP.update(SM.MAP)
CR = chr(13) + chr(10)
GO = u"--go" in sys.argv[1:]
U = u"零一二三四五六七八九"

raw = io.open(HP.SRC, encoding="utf-8", newline=u"").read()
L = raw.split(CR)
N0 = len(L)
print(u"【起】%d 行・sha %s" % (N0, hashlib.sha256(raw.encode("utf-8")).hexdigest()[:12]))

mlo = next(i for i, l in enumerate(L) if l.startswith(u"# 十一線地圖"))
mhi = next(i for i in range(mlo + 1, len(L)) if L[i].startswith(u"# 【"))
h2 = [i for i in range(mlo, mhi) if L[i].startswith(u"## ")]
blocks = {}
for k, i in enumerate(h2):
    j = h2[k + 1] if k + 1 < len(h2) else mhi
    t = L[i][3:].strip()
    key = u"附記" if t.startswith(u"附記") else t.split(u"、")[0]
    blocks[key] = L[i:j]
assert len(blocks) == 12, sorted(blocks)
lead = L[mlo:h2[0]]
mirror = blocks[u"十一"]

# ── 模組之編排與線之重編 ────────────────────────────────────
ORDER = [(u"模組一　人物之行為演化鏈", [u"一", u"二"],
          u"依「同一個人」檢索：把他的諸案連讀，看的不是戒條之瑣碎，而是一種計算如何逐步接管一個人。"),
         (u"模組二　情境行為工程之物理設置", [u"三", u"四", u"十"],
          u"依「物理情境」檢索：空間與視線、醫療與肉體、微觀生態——三者俱是藉器具與邊界而立的慈悲。"),
         (u"模組三　僧團自治之憲政與訴訟法理", [u"五", u"六", u"七", u"八", u"九"],
          u"依「制度運作」檢索：議事與程序、言語之秩序、公信力、人資審查、緊急降級——共同體如何自治。")]
RENUM = {u"一": 1, u"二": 2, u"三": 3, u"四": 4, u"十": 5,
         u"五": 6, u"六": 7, u"七": 8, u"八": 9, u"九": 10}


def cn(n):
    return U[n] if n < 10 else (u"十" if n == 10 else u"十" + U[n % 10])


new = [u"# 三層檢索模組　跨章合併閱讀指引", u""]
new += lead[2:]
for name, keys, intro in ORDER:
    new += [u"## 【%s】" % name, u"", intro, u""]
    for k in keys:
        blk = list(blocks[k])
        n = RENUM[k]
        old_t = blk[0][3:].strip()
        body_t = old_t.split(u"、", 1)[1]
        blk[0] = u"## %s、%s" % (cn(n), body_t)
        new += blk
new += blocks[u"附記"]
#  附記與導言用語之平
new = [l.replace(u"如何調用這十一線", u"如何調用這三層十線")
        .replace(u"十一線之間必有大段重疊", u"十線之間必有大段重疊")
        .replace(u"跋難陀也在第七線", u"跋難陀也在第八線")
        .replace(u"以下十一線不是新的一章", u"以下三層十線不是新的一章")
        .replace(u"以下十一線專供節讀", u"以下三層十線專供節讀")
        .replace(u"只讀第五部與本節十一線，把十一線當作演講與備課的骨架",
                 u"只讀第五部與本節三層模組，把十線當作演講與備課的骨架")
        .replace(u"十一線共九十行", u"十線共九十行")
       for l in new]
L[mlo:mhi] = new
print(u"【一】卷首改三層十線：%d 行→%d 行" % (mhi - mlo, len(new)))

# ── 第十一線抽入附錄（由產生器承接） ────────────────────────
mir = list(mirror)
mir[0] = u"## 部派律典對勘專題　四分與五分之鏡（原卷首第十一線，今抽入附錄）"
mir = [l for l in mir]
while mir and not mir[-1].strip():
    mir.pop()
GEN = os.path.join(ROOT, u"_work", u"gen_appendix.py")
g = io.open(GEN, encoding="utf-8").read()
ANCHOR = u'txt = u"\\r\\n".join(md) + u"\\r\\n"'
assert g.count(ANCHOR) == 1, g.count(ANCHOR)
LIT = u"# ── 附・部派律典對勘專題（第 163 輪：自卷首第十一線抽出，屬文獻異文比對，不與檢索線混）──\n"
LIT += u"DUIJIAN = u'''\\n" + u"\n".join(mir) + u"\\n'''\n"
LIT += u'md += DUIJIAN.split(u"\\n") + [u""]\n'
g2 = g.replace(ANCHOR, LIT + ANCHOR)
bad = [u"U+%04X %s" % (ord(c), c) for c in sorted({x for x in u"\n".join(new) + u"\n".join(mir) if x in MAP})]
print(u"【二】對勘專題 %d 行入產生器｜簡形 %d" % (len(mir), len(bad)))
assert not bad, bad

# ── 全書遠指之平 ────────────────────────────────────────────
CUTS = [(u"面別立於第十一線之末", u"面別立於附錄之部派對勘專題"),
        (u"第十一線所標《五分律》卷次", u"附錄對勘專題所標《五分律》卷次"),
        (u"* **十一線地圖　跨章合併閱讀指引**", u"* **三層檢索模組　跨章合併閱讀指引**")]
for a, b in CUTS:
    n = sum(l.count(a) for l in L)
    assert n >= 1, a
    for j, l in enumerate(L):
        if a in l:
            L[j] = l.replace(a, b)
    print(u"【三】%s → %s（%d 處）" % (a[:18], b[:18], n))

out = CR.join(L)
assert out.count(chr(13)) == len(L) - 1 == out.count(chr(10))
if not GO:
    print(u"（乾跑・未寫檔）%d 行→%d 行" % (N0, len(L)))
    sys.exit(0)
BK = HP.bakpath(u"r163")
io.open(BK, "wb").write(raw.encode("utf-8"))
io.open(HP.SRC, "wb").write(out.encode("utf-8"))
io.open(GEN, "wb").write(g2.encode("utf-8"))
assert io.open(HP.SRC, encoding="utf-8", newline=u"").read() == out
print(u"【入冊】%d 行・%d B・sha %s" % (len(L), len(out.encode("utf-8")),
                                       hashlib.sha256(out.encode("utf-8")).hexdigest()[:12]))
