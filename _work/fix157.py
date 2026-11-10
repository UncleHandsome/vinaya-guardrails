# -*- coding: utf-8 -*-
"""第 157 輪・第一批刀：城郭模型之圖文一致（六處）。

由：外路反駁指出「以按語避架構之失」，其中二事经量屬實——
  甲・第十章末之比丘戒全景圖（L3304〜3320）仍作階梯，且把九十單提腰斬為
      「外城牆（1～45）」與「內城防暴陣地（46～90）」，與第三章 L1066／L1090
      「罪質平行・一條防線不是階梯」自相矛盾（圖文互搏）；
  乙・同處 L3324 作「絕對不可能滑落」之保證語，與 L962〜964「破城之路只畫給已有城的人・
      四波羅夷初制因緣沒有一樁沿斜坡上來」相衝；L1106 更以「歷代律師看得清清楚楚」
      担保因果必然（無據之古德說＋必然語）。
  丙・報告③之可取面：犍度於總圖無位，今補作「全城之地基與市政」（只增圖與按語，不動章次）。
口徑：三圖俱補地基；全景圖改平行雙翼並去其腰斬；保證語與必然語俱收為「減其緣非保其必不犯」。
     「第三重／第四重」之舊稱的全書 sweep 另批（本批先立雙翼之實，名之 sweep 俟下輪）。
用法：python -X utf8 _work/fix157.py [--go]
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

raw = io.open(HP.SRC, encoding="utf-8", newline=u"").read()
L = raw.split(CR)
N0 = len(L)
print(u"【起】%d 行・%d B・sha %s" % (N0, len(raw.encode("utf-8")),
                                    hashlib.sha256(raw.encode("utf-8")).hexdigest()[:12]))
touched = set()

# ── 一・全景圖改平行雙翼（整塊圍欄代換） ──────────────────────
NEW_PAN = u"""【比丘二百五十戒：立體城郭防禦全景（由外而內；單提與捨墮為平行雙翼，非縱深先後）】
├─ 最外層護城河與斥候哨所｜百眾學法（100條）、四提舍尼（4條）
│    監控行走、穿衣、飲食細行與受食邊界，時刻啟動身念處「動態雷達」。
├─ 生活警戒層·平行雙翼｜同屬波逸提，罪質平行，無分深淺
│    ├─ 西翼·身口動態牆｜九十單提法（90條）
│    │    妄語、獨處、飲食、生態、暴力、邪見、議事與器物之界，管身口之現行。
│    └─ 東翼·資財管制門｜三十捨墮法（30條）
│         長衣、長鉢、金銀、販賣與器物之私蓄，管物資之囤積；犯者先捨物而後懺。
│    （二不定法 2條·立案審查之程序閘門，見第六章；非罪名，故不與雙翼並列）
├─ 皇城宮牆與加護救治所｜十三僧殘法（13條）
│    攔截性騷擾、造謠誣告與組織分裂；以別住、摩那埵開復健之路。
├─ 國王的心臟與宗廟｜四大波羅夷（4條·根本性戒）
│    絕對不可逾越的死線：斷絕婬、盜、殺、妄，失守即僧格暴斃。
├─ 全城之法庭｜七滅諍法（7條·司法閉環）
│    爭端爆發時以現前、憶念、罪處所與如草覆地平息內亂，守護和合。
└─ 全城之地基與市政｜二十犍度（受戒、說戒、安居、自恣、羯磨諸法）
     城牆所防者外敵，犍度所司者內治：法定人數、議事程序、准入與退場、
     爭端之滅與僧格之復。無地基則城牆雖固而無人能修，無市政則城內自潰。
     （犍度不在二百五十戒之數，乃戒本外之僧團法制；說詳第十一、十二章）""".split(u"\n")

i = [k for k, l in enumerate(L) if l.startswith(u"【比丘二百五十戒：立體城郭防禦全景")]
assert len(i) == 1, u"全景圖錨非唯一：%s" % i
a = i[0]
assert L[a - 1].startswith(u"```"), u"全景圖之前無圍欄"
b = next(k for k in range(a, len(L)) if L[k].startswith(u"```"))
old_n = b - a
L[a:b] = NEW_PAN
touched.update(range(a - 1, a + len(NEW_PAN) + 1))
print(u"【一・全景圖】L%d〜L%d（%d 行→%d 行）：去單提之腰斬，改平行雙翼，補犍度為地基" % (
    a + 1, b, old_n, len(NEW_PAN)))


def fence_append(anchor, add, tag):
    """於含 anchor 之圍欄塊，在閉欄前插入 add 諸行。"""
    global L
    idx = [k for k, l in enumerate(L) if anchor in l]
    assert len(idx) == 1, u"%s：錨非唯一 %s" % (tag, idx)
    k = idx[0]
    top = max(j for j in range(k, -1, -1) if L[j].startswith(u"```"))
    bot = next(j for j in range(k, len(L)) if L[j].startswith(u"```"))
    L[bot:bot] = add
    touched.update(range(top, bot + len(add) + 1))
    print(u"【%s】圍欄 L%d〜L%d 插入 %d 行" % (tag, top + 1, bot + 1, len(add)))


fence_append(u"第五重：外圍護城河與斥候哨所",
             [u"        【全城之地基與市政】二十犍度（不在五重之數，亦不在二百五十戒之數）",
              u"            受戒、說戒、安居、自恣、羯磨——城牆防外，犍度治內；無地基則城無所立。"],
             u"二・第三章五重圖補地基")
fence_append(u"【最外層護城河】百眾學法",
             [u"      【全城之地基與市政】二十犍度（戒本外之僧團法制，承載上列諸層）"],
             u"三・首章防線圖補地基")

# ── 四・保證語與必然語俱收 ──────────────────────────────────
CUTS = [
    (u"四・絕對保證語",
     u"只要最外圍的護城河裡有正念之水（眾學法），外城門嚴加把關（單提、捨墮），城內的修行者就絕對不可能滑落至毀滅法身慧命的波羅夷深淵。",
     u"護城河有正念之水（眾學法），雙翼嚴加把關（單提管身口、捨墮管物資），便把滑落深淵的緣一格格截斷。"
     u"**惟此是減其緣，不是保其必不犯**：四波羅夷的初制因緣，沒有一樁是沿這條斜坡走上來的"
     u"（第三章第二節之按已逐案辨明）。"),
    (u"五・破城必然語",
     u"不！歷代律師看得清清楚楚：**這座城堡真正的死因，是在幾個月前，當他決定「走路隨意張望、吃飯大聲咀嚼、不在乎護城河裡有沒有水」的那一刻，悲劇的劇本就已經寫下了第一個字。**",
     u"不！**就本書所設之心理模型而言**，這座城堡的裂痕，是在幾個月前他決定「走路隨意張望、吃飯大聲咀嚼、"
     u"不在乎護城河裡有沒有水」的那一刻，先已出現在最外圈。**此是心理學之警示，不是制度史之斷言，"
     u"亦不是代古德立言**——律中四波羅夷的初制因緣，沒有一樁是沿這條斜坡走上來的（本章第二節之按已逐案辨明）；"
     u"讀者若把這四階段讀成「凡犯重者必先犯細」的鐵律，便辜負了律，也辜負了這個比喻。"),
    (u"六・按語增犍度",
     u"**按：同心圓外還有兩類法，而此圖的名數只依比丘戒本。**",
     u"**按：同心圓外還有三類法，而此圖的名數只依比丘戒本。**"),
]
for tag, old, new in CUTS:
    idx = [k for k, l in enumerate(L) if old in l]
    assert len(idx) == 1, u"%s：錨非唯一 %s" % (tag, idx)
    L[idx[0]] = L[idx[0]].replace(old, new)
    touched.add(idx[0])
    print(u"【%s】L%d｜%d 字→%d 字" % (tag, idx[0] + 1, len(old), len(new)))

# 犍度之 clause 插入同一按語（於「又此五重之名」前）
k = [j for j, l in enumerate(L) if l.startswith(u"**按：同心圓外還有三類法")]
assert len(k) == 1
OLD_T = u"又此五重之名與條數皆從比丘戒本"
NEW_T = (u"二十犍度亦不入五重之數：它不是城防的一圈，而是全城的地基與市政"
         u"（受戒、說戒、安居、自恣、羯磨諸法），圖今補之於最下，明其為承載而非防線；"
         u"本書於第十一、十二章專敘其制。又此五重之名與條數皆從比丘戒本")
assert L[k[0]].count(OLD_T) == 1
L[k[0]] = L[k[0]].replace(OLD_T, NEW_T)
touched.add(k[0])
print(u"【六・按語增犍度】L%d 插入犍度之辨（%d 字）" % (k[0] + 1, len(NEW_T)))

out = CR.join(L)
assert out.count(chr(13)) == len(L) - 1 == out.count(chr(10)), u"CRLF 形制不合"
#  塊代換會移位，故不以索引對索引；改以 diff 之 hunks 自證：每一改動須含本批之標記。
import difflib
MARKERS = [u"平行雙翼", u"全城之地基", u"減其緣", u"心理學之警示", u"三類法", u"二十犍度亦不入五重"]
bad, hunks = [], 0
sm = difflib.SequenceMatcher(None, raw.split(CR), L, autojunk=False)
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag == u"equal":
        continue
    hunks += 1
    seg = u"\n".join(L[j1:j2])
    if not any(m in seg for m in MARKERS):
        bad.append(u"意外之改 %s｜舊 L%d〜%d・新 L%d〜%d：%s" % (tag, i1 + 1, i2, j1 + 1, j2, seg[:40]))
    for ch in sorted({c for c in seg if c in MAP}):
        bad.append(u"簡形 U+%04X %s" % (ord(ch), ch))
    for l in L[j1:j2]:
        if l.count(u"**") % 2:
            bad.append(u"粗體奇數 L%d：%s" % (j1 + 1, l[:40]))
print(u"【檢】改動 %d  hunks・病 %d 事｜%s" % (hunks, len(bad), u"・".join(bad[:12]) if bad else u"無"))
assert not bad, bad
if not GO:
    print(u"（乾跑・未寫檔）行數 %d→%d" % (N0, len(L)))
    sys.exit(0)
BK = HP.bakpath(u"r157")
io.open(BK, "wb").write(raw.encode("utf-8"))
io.open(HP.SRC, "wb").write(out.encode("utf-8"))
assert io.open(HP.SRC, encoding="utf-8", newline=u"").read() == out
print(u"【入冊】備份 %s・%d 行・%d B・sha %s" % (
    os.path.basename(BK), len(L), len(out.encode("utf-8")),
    hashlib.sha256(out.encode("utf-8")).hexdigest()[:12]))
