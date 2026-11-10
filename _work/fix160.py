# -*- coding: utf-8 -*-
"""第 160 輪・二不定法獨立成節（報告⑤之結構面，奉丁令）。

今：第六章第三節末之【過渡專題／附論】（L1733〜1752）。
改：移於第四節（殘之治）之後、結語之前，升為「### 五、 二不定法…」（獨立一節）；
    結語順移為第六節。查「第六章第四／五／六節」全書 0 見，故順移無死鏈。
連動：第三章按語之自制宣告・卷首詳目之附論條・十一線表之一 row・附錄兩號之落點（俟產生器重生）。
用法：python -X utf8 _work/fix160.py [--go]
"""
import io
import os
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
for w in (u"第六章第四節", u"第六章第五節", u"第六章第六節"):
    assert sum(1 for l in L if w in l) == 0, u"%s 已有指針，順移須先掃" % w

# ── 取塊 ────────────────────────────────────────────────────
a = [k for k, l in enumerate(L) if l.startswith(u"#### 【過渡專題／附論】：二不定法")]
assert len(a) == 1, a
a = a[0]
b = next(j for j in range(a + 1, len(L)) if L[j].startswith(u"### "))
blk = L[a:b]
while blk and not blk[-1].strip():
    blk.pop()
while blk and blk[-1].strip() == u"---":
    blk.pop()
while blk and not blk[-1].strip():
    blk.pop()
assert blk[0].startswith(u"#### 【過渡專題"), blk[0]
ORIG_CONTENT = list(blk[1:])
i0 = [j for j, l in enumerate(L) if l.strip().startswith(u"* 【過渡專題／附論】：二不定法")]
assert len(i0) == 1, i0
del L[i0[0]]
print(u"【〇・詳目舊條】削 L%d（新節條俟 tocsync 重生）" % (i0[0] + 1))
a = [j for j, l in enumerate(L) if l.startswith(u"#### 【過渡專題／附論】：二不定法")][0]
b = next(j for j in range(a + 1, len(L)) if L[j].startswith(u"### "))  #  削詳目後重取，不可用陳舊之 b
NEW_H = u"### 五、 二不定法（不定法第1、2條）——嫌疑案件的物理篩查閥門（立案審查之程序）"
blk[0] = NEW_H
print(u"【一・取塊】L%d〜L%d（%d 行）→ 新節題：%s" % (a + 1, a + len(blk), len(blk), NEW_H))

#  自原位削去（含其後之 --- 與空行），保留其前之 --- 為第三節與第四節之界
end = b
while end < len(L) and (not L[end].strip() or L[end].strip() == u"---"):
    end += 1
assert L[end].startswith(u"### "), u"削界及於節題：L%d=%s" % (end + 1, L[end][:30])
n_before = sum(1 for l in L if l.startswith(u"### "))
del L[a:end]
n_sec0 = sum(1 for l in L if l.startswith(u"### "))
assert n_sec0 == n_before, u"削塊吞及節題：%d → %d" % (n_before, n_sec0)
print(u"     原位削 L%d〜L%d（%d 行）" % (a + 1, end, end - a))

# ── 插於結語之前 ────────────────────────────────────────────
k = [j for j, l in enumerate(L) if l.startswith(u"### 五、 結語與過渡：宮牆修好了")]
assert len(k) == 1, k
k = k[0]
L[k] = L[k].replace(u"### 五、", u"### 六、", 1)
L[k:k] = blk + [u"", u"---", u""]
print(u"【二・插入】新第五節置於 L%d；結語順移為第六節" % (k + 1))
n_sec1 = sum(1 for l in L if l.startswith(u"### "))
assert n_sec1 == n_sec0 + 1, u"節數有失：%d → %d（宜＋1）" % (n_sec0, n_sec1)
print(u"     全書 ### 節數 %d → %d（第六章由五節為六節，總數宜＋1）" % (n_sec0, n_sec1))

# ── 連動諸處 ────────────────────────────────────────────────
CUTS = [
    (u"三・按語之宣告",
     u"本書依戒本次第把它列在第六章第三節之附論，其如何斷、如何滅則歸在第十章第三節。",
     u"本書今立之於第六章第五節（獨立一節，不附於僧殘案例之末），其如何斷、如何滅則歸在第十章第三節；"
     u"所以獨立者：它是跨越三檔之立案審查程序，非僧殘之附庸。"),
    (u"四・十一線表之一 row",
     u"| 第六章第三節 | 二不定法第1、2條 | 【過渡專題／附論】獨處屏處",
     u"| 第六章第五節 | 二不定法第1、2條 | 獨立一節·獨處屏處"),
]
for tag, old, new in CUTS:
    idx = [j for j, l in enumerate(L) if old in l]
    assert len(idx) == 1, u"%s：錨見 %d" % (tag, len(idx))
    L[idx[0]] = L[idx[0]].replace(old, new)
    print(u"【%s】L%d" % (tag, idx[0] + 1))

#  詳目舊條已於取塊前削去（見上）

out = CR.join(L)
assert out.count(chr(13)) == len(L) - 1 == out.count(chr(10)), u"CRLF 形制不合"
bad = []
seg = NEW_H + u"".join(n for _t, _o, n in CUTS)
for c in sorted({x for x in seg if x in MAP}):
    bad.append(u"簡形 U+%04X %s" % (ord(c), c))
if chr(0x30FB) in seg:
    bad.append(u"U+30FB")
#  塊之內容須一字不失（除首行節題）
kh = [j for j, l in enumerate(L) if l == NEW_H]
assert len(kh) == 1, kh
new_blk = L[kh[0] + 1:kh[0] + 1 + len(ORIG_CONTENT)]
if ORIG_CONTENT != new_blk:
    bad.append(u"塊內容有失：%d 行 vs %d 行" % (len(old_blk), len(new_blk)))
print(u"【檢】病 %d｜%s" % (len(bad), u"・".join(bad) or u"無"))
assert not bad, bad
if not GO:
    print(u"（乾跑・未寫檔）%d 行→%d 行" % (N0, len(L)))
    sys.exit(0)
BK = HP.bakpath(u"r160")
io.open(BK, "wb").write(raw.encode("utf-8"))
io.open(HP.SRC, "wb").write(out.encode("utf-8"))
assert io.open(HP.SRC, encoding="utf-8", newline=u"").read() == out
print(u"【入冊】備份 %s・%d 行・%d B・sha %s" % (
    os.path.basename(BK), len(L), len(out.encode("utf-8")),
    hashlib.sha256(out.encode("utf-8")).hexdigest()[:12]))
