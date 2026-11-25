# -*- coding: utf-8 -*-
"""第 188 輪・專案記憶索引更新——唯索引一行，topic 檔已由 mem188.py 入帳。

自證：先跑 hl188memchk（43 合），再自量正本、積輪與索引錨。
用法：python -X utf8 _work/hl188idx.py [--go]
"""
import hashlib
import io
import os
import re
import subprocess
import sys

_R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
for _p in (_R, os.path.join(_R, "_work")):
    if _p not in sys.path:
        sys.path.insert(0, _p)
import hulan_path as HP
import hlpara
import _simpmap
import _simpdict

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
GO = u"--go" in sys.argv
MEM = r"C:\Users\lionc\.qoder\projects\C--Users-lionc-OneDrive-----------------\memory"
P = os.path.join(MEM, "MEMORY.md")
LED = os.path.join(MEM, "project-hulan-book-cases.md")

print(u"== 甲・同齡自證 ==")
p = subprocess.run([sys.executable, u"-X", u"utf8", os.path.join(_R, "_work", "hl188memchk.py")],
                   capture_output=True, cwd=_R)
out = p.stdout.decode("utf-8", "replace")
m = re.search(u"第 188 輪帳文覆核：(\\d+) 合[・‧]\\s*(\\d+)\\s*不合", out)
print(u"  hl188memchk rc=%d｜%s" % (p.returncode, m.group(0) if m else u"無總結"))
assert p.returncode == 0 and m and m.group(1) == u"43" and m.group(2) == u"0"

print(u"\n== 乙・自量今產物 ==")
raw = io.open(HP.SRC, "rb").read()
T = raw.decode("utf-8")
L = T.split(chr(13) + chr(10))
NB, SHA, NL_ = len(raw), hashlib.sha256(raw).hexdigest()[:12], len(L)
NCH = sum(1 for x in L if re.match(u"^# 第[一二三四五六七八九十]+章", x))
NCA = sum(1 for x in L if x.startswith(u"#### 案例"))
apx = hlpara.apx_of(L)
cen = hlpara.census(L, apx)
all_ov = [(c, n) for c, n in cen if c > 320]
ov = [x for x in all_ov if u"十一條如次" not in L[x[1] - 1]]
led = io.open(LED, encoding="utf-8", newline="").read()
BUILDS, DATED = [], []
for mm in re.finditer(u"^## 第 (\\d+) 輪(.*)$", led, re.M):
    n, rest = int(mm.group(1)), mm.group(2)
    if rest.startswith(u"補・印面重建"):
        BUILDS.append(n)
    elif rest.startswith(u"（2026-"):
        DATED.append(n)
built = max(BUILDS) if BUILDS else 0
JILEI = [n for n in DATED if n > built]
print(u"  %d B・sha %s・%d 行｜章 %d・案 %d｜附錄 L%d／%d 行｜段 %d・逾320 %s"
      % (NB, SHA, NL_, NCH, NCA, apx + 1, NL_ - apx, len(cen), ov))
print(u"  末次重建 %d｜積輪 %d %s" % (built, len(JILEI), JILEI))
assert (NB, SHA, NL_, NCH, NCA, apx + 1, NL_ - apx, len(cen)) == \
    (904290, u"b1103c376f11", 6848, 21, 129, 6234, 615, 2644)
assert all_ov == [(696, 4518)] and not ov and JILEI == [184, 185, 186, 187, 188]

HEAD_A = u"**第 187 輪止（2026-11-26）："
HEAD_B = u"；165〜182 收十批外路報告"
TAIL_OLD = (u"**債：①靶點呈裁案候裁（甲・乙宜採／丙擇要／丁宜駁）——未奉裁前靶點欄一字不動**"
            u"・②戒名／術語／評語之語義例外仍須人工目驗，器可硬守邊界，不能代判名字"
            u"・③**積輪 4**（184・185・186・187 未出冊，俟「重建」之令）"
            u"・④commit `b871728` 訊息之簡形舊債仍候示，非奉明令不 amend"
            u"・**待推二十筆**（186 止之十八筆＋本輪書・帳兩筆）")

NEW_HEAD = (
    u"**第 188 輪止（2026-11-26）：6,848 行・904,290 B・sha `b1103c376f11`・21 章・129 案"
    u"・附錄起 L6234（615 行）・印面段落 2,644／逾 320 字 0（唯一逾限者 L4518 之 696 字乃『十一條如次』連綴豁免）"
    u"・靶點欄 134（一字未動，候裁）"
    u"・兩式各 257 頁（11-17 20:53／20:55，該次重建已含 183）"
    u"・**積輪 5**（184・185・186・187・188 未出冊；`hlgrid` 紅即此，非病）"
    u"・32 尺（紅唯 `srccchk`〔九項俱在雙子星 `pair*.py`，依前裁不碰〕＋`hlgrid`）"
    u"・**十單俱綠 249 目**（verify172 43・180 25・181 21・182 24・183 23・184 32・185 31・186 19・187 15・188 16）**")

NEW_188 = (
    u"；**188 補鏡像／稜鏡盲側：23 鏡＋4 面・106 枚＝84 full＋22 exempt＋0 miss**"
    u"・鏡像按 「」＝五分、『』＝四分；稜鏡只認『』，按最近前標部名路由，不先切句"
    u"・省略號同檔依序，只折已知組字，22 枚戒名／程序名／人名／術語／評語／工具註記逐一豁免"
    u"；**三枚真病皆四分源文誤用五分引號**：L2963 斷僧物而自入己・L4222 腋已下膝已上／犯此八事故，"
    u"只改引號樣式，文字不動，位元組數不變"
    u"；**新器 `probe188a.py`＋`verify188.py`（16 合）＋`hl188memchk.py`（43 合）**；"
    u"verify188 三植各一子進程，偽源文／刪來源標記／改評語文字俱一點名、零旁及"
    u"・既有 `wufenchk`／`pentachk` rc0"
    u"；**verify187 去硬綁**：固定 r187a 備份差刪除，保留四行初制內容尺，17→15，免新輪書身假紅"
    u"；**教：引號樣式是來源宣稱、語義例外須具名、負測子進程不跑舊尺、累積尺不綁輪次備份**")

NEW_TAIL = (
    u"**債：①靶點呈裁案候裁（甲・乙宜採／丙擇要／丁宜駁）——未奉裁前靶點欄一字不動**"
    u"・②戒名／術語／評語之語義例外仍須人工目驗，器可硬守邊界，不能代判名字"
    u"・③**積輪 5**（184・185・186・187・188 未出冊，俟「重建」之令）"
    u"・④commit `b871728` 訊息之簡形舊債仍候示，非奉明令不 amend"
    u"・**待推二十二筆**（187 止之二十筆＋本輪書・帳兩筆）")

rawm = io.open(P, "rb").read()
t = rawm.decode("utf-8")
print(u"\n== 丙・索引之刀 ==")
lines = t.split(chr(10))
hit = [i for i, l in enumerate(lines) if u"](project-hulan-book-cases.md)" in l]
assert len(hit) == 1
k = hit[0]
old = lines[k]
assert old.count(HEAD_A) == 1 and old.count(HEAD_B) == 1 and old.index(HEAD_A) < old.index(HEAD_B)
a, b = old.index(HEAD_A), old.index(HEAD_B)
assert t.count(TAIL_OLD) == 1
new = old[:a] + NEW_HEAD + NEW_188 + old[b:]
new = new.replace(TAIL_OLD, NEW_TAIL, 1)
assert new.count(u"第 188 輪止") == 1 and u"第 187 輪止" not in new
assert new.count(NEW_TAIL) == 1 and TAIL_OLD not in new
lines[k] = new
t2 = chr(10).join(lines)
assert t2.count(u"](project-hulan-book-cases.md)") == 1 and t2.count(chr(13)) == 0
print(u"  索引行 L%d｜%d→%d 字｜新檔 %d B" % (k + 1, len(old), len(new), len(t2.encode("utf-8"))))
NEW = NEW_HEAD + NEW_188 + NEW_TAIL
M = set(_simpmap.MAP) | set(_simpdict.MAP)
bad = [(c, M[c]) for c in NEW if c in M]
print(u"  新文簡形：%d %s" % (len(bad), bad))
assert not bad
for w in u"后台干里面服沉":
    if w in NEW:
        print(u"  盯形 U+%04X %s 須目驗" % (ord(w), [x[:80] for x in NEW.split(u"・") if w in x]))
if not GO:
    print(u"\n[乾跑] 未寫檔。加 --go 落刀。")
    sys.exit(0)
bak = HP.bakpath(u"idx188", src=P)
io.open(bak, "wb").write(rawm)
io.open(P, "wb").write(t2.encode("utf-8"))
rb = io.open(P, "rb").read()
assert rb == t2.encode("utf-8")
print(u"\n落刀成｜%d→%d B・sha %s→%s" % (
    len(rawm), len(rb), hashlib.sha256(rawm).hexdigest()[:12], hashlib.sha256(rb).hexdigest()[:12]))
print(u"備份 %s" % bak)
