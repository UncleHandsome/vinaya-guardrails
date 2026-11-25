# -*- coding: utf-8 -*-
"""第 190 輪・專案記憶索引更新——唯索引一行，topic 檔已由 mem190.py 入帳。

自證：先跑 hl190memchk（43 合），再自量正本、積輪與索引錨。
用法：python -X utf8 _work/hl190idx.py [--go]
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
import hulan_shape as HS
import hlpara
import _simpmap
import _simpdict

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
GO = u"--go" in sys.argv
MEM = r"C:\Users\lionc\.qoder\projects\C--Users-lionc-OneDrive-----------------\memory"
P = os.path.join(MEM, "MEMORY.md")
LED = os.path.join(MEM, "project-hulan-book-cases.md")

print(u"== 甲・同齡自證 ==")
p = subprocess.run([sys.executable, u"-X", u"utf8", os.path.join(_R, "_work", "hl190memchk.py")],
                   capture_output=True, cwd=_R)
out = p.stdout.decode("utf-8", "replace")
m = re.search(u"第 190 輪帳文覆核：(\\d+) 合[・‧]\\s*(\\d+)\\s*不合", out)
print(u"  hl190memchk rc=%d｜%s" % (p.returncode, m.group(0) if m else u"無總結"))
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
    (904505, u"da0e2e8a8a2d", HS.EXPECTED_LINES, 21, 129, 6234, 617, 2644)
assert all_ov == [(696, 4518)] and not ov and JILEI == [184, 185, 186, 187, 188, 189, 190]

HEAD_A = u"**第 189 輪止（2026-11-26）："
HEAD_B = u"；165〜182 收十批外路報告"
TAIL_OLD = (u"**債：①靶點呈裁案候裁（甲・乙宜採／丙擇要／丁宜駁）——未奉裁前靶點欄一字不動**"
            u"・②戒名／術語／評語之語義例外仍須人工目驗，器可硬守邊界，不能代判名字"
            u"・③**積輪 6**（184・185・186・187・188・189 未出冊，俟「重建」之令）"
            u"・④commit `b871728` 訊息之簡形舊債仍候示，非奉明令不 amend"
            u"・**待推二十四筆**（188 止之二十二筆＋本輪書・帳兩筆）")

NEW_HEAD = (
    u"**第 190 輪止（2026-11-26）：6,850 行・904,505 B・sha `da0e2e8a8a2d`・21 章・129 案"
    u"・附錄起 L6234（617 行）・印面段落 2,644／逾 320 字 0（唯一逾限者 L4518 之 696 字乃『十一條如次』連綴豁免）"
    u"・靶點欄 134（一字未動，候裁）"
    u"・兩式各 257 頁（11-17 20:53／20:55，該次重建已含 183）"
    u"・**積輪 7**（184・185・186・187・188・189・190 未出冊；`hlgrid` 紅即此，非病）"
    u"・32 尺（紅唯 `srccchk`〔九項俱在雙子星 `pair*.py`，依前裁不碰〕＋`hlgrid`）"
    u"・**十二單俱綠 282 目**（verify172 43・180 25・181 21・182 24・183 23・184 32・185 31・186 19・187 15・188 15・189 20・190 14）**")

NEW_190 = (
    u"；**190 查現代學術著作登記：六作・八作者・六列表・章次全合，0 缺・0 幽靈**"
    u"・Nudge（塞勒／桑斯坦）・Fogg・Atomic Habits・Ego Depletion・The Buddhist Monastic Code・Broken Windows（凱林／威爾遜）"
    u"・阿姜系宗教師承七名明列排除，不當學術著作"
    u"；**真病在產生器覆蓋**：MODERN 每作原只驗一人，合著者未逐枚斷言；新增 `AUTHOR_ANCHORS` 八錨，缺任一即紅"
    u"・重算草稿前後 sha 均 `dc648e002c53`，書身與附錄一字未漂，`apxchk` 同齡"
    u"；**新器 `probe190a.py`＋`verify190.py`（14 合）＋`hl190memchk.py`（43 合）**；"
    u"verify190 三植各一子進程，合著者改字／錯章／幽靈鍵俱一點名、零旁及"
    u"；**教：生成物與生成器各立一尺、合著者逐枚驗、範圍先定、負測分層**")

NEW_TAIL = (
    u"**債：①靶點呈裁案候裁（甲・乙宜採／丙擇要／丁宜駁）——未奉裁前靶點欄一字不動**"
    u"・②戒名／術語／評語之語義例外仍須人工目驗，器可硬守邊界，不能代判名字"
    u"・③**積輪 7**（184・185・186・187・188・189・190 未出冊，俟「重建」之令）"
    u"・④commit `b871728` 訊息之簡形舊債仍候示，非奉明令不 amend"
    u"・**待推二十六筆**（189 止之二十四筆＋本輪書・帳兩筆）")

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
new = old[:a] + NEW_HEAD + NEW_190 + old[b:]
new = new.replace(TAIL_OLD, NEW_TAIL, 1)
assert new.count(u"第 190 輪止") == 1 and u"第 189 輪止" not in new
assert new.count(NEW_TAIL) == 1 and TAIL_OLD not in new
lines[k] = new
t2 = chr(10).join(lines)
assert t2.count(u"](project-hulan-book-cases.md)") == 1 and t2.count(chr(13)) == 0
print(u"  索引行 L%d｜%d→%d 字｜新檔 %d B" % (k + 1, len(old), len(new), len(t2.encode("utf-8"))))
NEW = NEW_HEAD + NEW_190 + NEW_TAIL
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
bak = HP.bakpath(u"idx190", src=P)
io.open(bak, "wb").write(rawm)
io.open(P, "wb").write(t2.encode("utf-8"))
rb = io.open(P, "rb").read()
assert rb == t2.encode("utf-8")
print(u"\n落刀成｜%d→%d B・sha %s→%s" % (
    len(rawm), len(rb), hashlib.sha256(rawm).hexdigest()[:12], hashlib.sha256(rb).hexdigest()[:12]))
print(u"備份 %s" % bak)
