# -*- coding: utf-8 -*-
"""第 186 輪・專案記憶索引更新——唯索引一行，topic 檔已由 mem186.py 入帳。

法：以兩唯一標記切出第 185 輪頭段（含 185 詳情），整段易為 186 今態；舊詳情仍在 topic 檔。
自證：先跑 hl186memchk（69 合），再自量正本、積輪與索引錨。
用法：python -X utf8 _work/hl186idx.py [--go]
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
p = subprocess.run([sys.executable, u"-X", u"utf8", os.path.join(_R, "_work", "hl186memchk.py")],
                   capture_output=True, cwd=_R)
out = p.stdout.decode("utf-8", "replace")
m = re.search(u"第 186 輪帳文覆核：(\\d+) 合[・‧]\\s*(\\d+)\\s*不合", out)
print(u"  hl186memchk rc=%d｜%s" % (p.returncode, m.group(0) if m else u"無總結"))
assert p.returncode == 0 and m and m.group(1) == u"69" and m.group(2) == u"0"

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
    (907293, u"e274ddb27df4", 6848, 21, 129, 6234, 615, 2644)
assert all_ov == [(696, 4518)] and not ov and JILEI == [184, 185, 186]

HEAD_A = u"**第 185 輪止（2026-11-19）："
HEAD_B = u"；165〜182 收十批外路報告"
TAIL_OLD = (u"**債：①靶點呈裁案候裁（甲・乙宜採／丙擇要／丁宜駁）——未奉裁前靶點欄一字不動**"
            u"・②引文閘未全書掃（184 覆六案 125 枚＋185 六行；白話引號與逐字宣稱之界無明文凡例，宜併靶點案裁）"
            u"・③粗體兼表強調與逐字，故無形制之尺能判「此引號是否自稱逐字」＝尺之盲側"
            u"・④有戒文行而其文無罪級詞者 2 欄（L3146／L3176 眾學法）宜另輪量而後刀"
            u"・**積輪 2**（184・185 未出冊，俟「重建」之令）"
            u"・**待推十六筆**（184 止之十四筆＋本輪書・帳兩筆）")

NEW_HEAD = (
    u"**第 186 輪止（2026-11-26）：6,848 行・907,293 B・sha `e274ddb27df4`・21 章・129 案"
    u"・附錄起 L6234（615 行）・印面段落 2,644／逾 320 字 0（唯一逾限者 L4518 之 696 字乃『十一條如次』連綴豁免）"
    u"・靶點欄 134（一字未動，候裁）"
    u"・兩式各 257 頁（11-17 20:53／20:55，該次重建已含 183）"
    u"・**積輪 3**（184・185・186 未出冊；`hlgrid` 紅即此，非病）"
    u"・32 尺（紅唯 `srccchk`〔九項俱在雙子星 `pair*.py`，依前裁不碰〕＋`hlgrid`）"
    u"・**八單俱綠 219 目**（verify172 43・180 25・181 21・182 24・183 23・184 32・185 31・186 20）**")

NEW_186 = (
    u"；**186 乃全書逐字引文普查：凡例 L73 之機讀判準＝引號與粗體邊界正好相合**"
    u"（`「**內容**」`／`**「內容」**`）；粗體包住整句評語者 400 枚，屬強調，不入逐字管轄"
    u"・**704 枚＝full 671＋ellipsis 18＋miss 15**，15 枚逐一有名：13 戒名／術語／本書喻名＋2 組字碼正字化"
    u"（L6794 依 L6242，`_tk.norm` 整句與書同口徑；`corpslice` 逐字元之盲第 180 輪已記，不重開共用器）"
    u"・省略號最大缺口 **87,771→804 字**，跨句黏字疑點 3 枚皆純標點之異，未定組字改字 0"
    u"；**八行歸真**（`fix186a-e.py`・diff 恰八行）：L1158 假通式開頭→本樁前句・"
    u"L1463 外層評語同型混拼→「即與非藥令命過」・L2239 跨 87,771 字假相連→只留斷僧物戒文・"
    u"L3827 漏「聽」＋跨樁→「聽著一重革屣」・L3919 厭患／貪利混拼＋跨卷→兩引各冠雜／受戒犍度並閉合內引號・"
    u"L3922 敘事之有害飲食→「暗中即與非藥令命過」・L4042 原檔倒序＋末句截半→便廁／客僧兩引拆冠・L3140 粗體邊界歸位"
    u"；**新器 `probe186a/b.py`＋`verify186.py`（20 合）＋`hl186memchk.py`（69 合）**；"
    u"verify186 三植各跑一子進程，偽引文／來源冠／粗體復舊俱一點名、零旁及"
    u"；**教：包含≠相合、各段存在≠依序存在、跨卷省略號須拆冠、Q(tail) 不含閉引號、全局否定須搜全載體、缺口長度須量、已知器盲不可誤當書病**")

NEW_TAIL = (
    u"**債：①靶點呈裁案候裁（甲・乙宜採／丙擇要／丁宜駁）——未奉裁前靶點欄一字不動**"
    u"・②篇末歷條總表另有「不加粗體而仍逐字」之形制，未併入本探針，宜另輪以表格解析器掃"
    u"・③戒名／術語／評語之語義例外仍須人工目驗，器可硬守邊界，不能代判名字"
    u"・④**積輪 3**（184・185・186 未出冊，俟「重建」之令）"
    u"・⑤commit `b871728` 訊息之簡形舊債仍候示，非奉明令不 amend"
    u"・**待推十八筆**（185 止之十六筆＋本輪書・帳兩筆）")

rawm = io.open(P, "rb").read()
t = rawm.decode("utf-8")
print(u"\n== 丙・索引之刀 ==")
lines = t.split(chr(10))
hit = [i for i, l in enumerate(lines) if u"](project-hulan-book-cases.md)" in l]
assert len(hit) == 1
k = hit[0]
old = lines[k]
assert old.count(HEAD_A) == 1 and old.count(HEAD_B) == 1
assert old.index(HEAD_A) < old.index(HEAD_B)
a, b = old.index(HEAD_A), old.index(HEAD_B)
assert t.count(TAIL_OLD) == 1
new = old[:a] + NEW_HEAD + NEW_186 + old[b:]
new = new.replace(TAIL_OLD, NEW_TAIL, 1)
assert new.count(u"第 186 輪止") == 1 and u"第 185 輪止" not in new
assert new.count(NEW_TAIL) == 1 and TAIL_OLD not in new
lines[k] = new
t2 = chr(10).join(lines)
assert t2.count(u"](project-hulan-book-cases.md)") == 1 and t2.count(chr(13)) == 0
print(u"  索引行 L%d｜%d→%d 字｜新檔 %d B" % (k + 1, len(old), len(new), len(t2.encode("utf-8"))))
NEW = NEW_HEAD + NEW_186 + NEW_TAIL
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
bak = HP.bakpath(u"idx186", src=P)
io.open(bak, "wb").write(rawm)
io.open(P, "wb").write(t2.encode("utf-8"))
rb = io.open(P, "rb").read()
assert rb == t2.encode("utf-8")
print(u"\n落刀成｜%d→%d B・sha %s→%s" % (
    len(rawm), len(rb), hashlib.sha256(rawm).hexdigest()[:12], hashlib.sha256(rb).hexdigest()[:12]))
print(u"備份 %s" % bak)
