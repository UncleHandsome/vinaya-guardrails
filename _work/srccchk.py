# -*- coding: utf-8 -*-
"""路徑法源尺（srccchk）：本書正文檔之位址，唯 `hulan_path` 得而知之。

緣起（第 52 輪）：正文檔原在舊鏡射目錄（兩枚大寫字母為其代號），49 支工具各別硬編同一路徑；
    搬回工作資料夾須逐支改寫，而改漏一支即以後每輪拿舊路徑之殘檔為據而不自知。此即『名單之外』
    之敗在路徑層。故立此尺，四檢俱硬：
  甲 工具檔（_work/_print 之 .py）字串面值中，指向本書之絕對路徑 → 須 0
  乙 工具檔任何一行不再出現舊鏡射之代號 → 須 0
  丙 HP.SRC 須存在，且其所在層須為工作資料夾根或 `_archive/舊本`（2026-10-18 奉令：兩本舊本移出正本層，
     唯仍作合編之素材與逐字校據，故舊尺照跑），且該層恰有此檔一支
  丁 桌面他處之同名檔：與正本全等、或改動時間不早於正本者 → 須 0（此二類皆『兩份正本』之形；
    明顯較舊之殘稿只軟報列出，不判死——殘稿在作者自己目錄內，刪否非尺所裁）
  戊 正本同層不得留備份檔（2026-10-27 奉令「備份檔案另外找地方放」）：備份一律取
    `HP.bakpath(tag)` ➔ `_archive/備份/護欄/`，根目錄只該有一支正本
    （另軟報舊刀檔仍作 `BOOK + ".bakNN"` 之數——一次性之器既已跑畢，不追改，唯重跑會髒根目錄）
退出碼：任一不合格 1。
用法：python -X utf8 _work/srccchk.py
"""
import os as _hp_os, sys as _hp_sys; _hp_sys.path.insert(0, _hp_os.path.dirname(_hp_os.path.dirname(_hp_os.path.abspath(__file__)))); import hulan_path as HP  # hulan-path
import io
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = HP.ROOT
BN = os.path.basename(HP.SRC)
PREFIX = HP.PREFIX
SEED = "".join(chr(c) for c in (0x58, 0x57))          # 舊鏡射目錄之代號（兩枚大寫字母）
# 第 211 輪：外部律本語料在 XW/律本，正當路徑，非舊正本鏡射；乙軸只認舊正本所在 XW/戒律2。
OLD_MIRROR = SEED + u"戒律2"
ABS_TXT = re.compile(r"[\"'](?:[A-Za-z]:[\\\\/][^\"'\n]*|[\\\\/]{2}[^\"'\n]*\.txt)[\"']")

fails = []


def live_tools():
    for sub in ("_work", "_print"):
        d = os.path.join(ROOT, sub)
        for dirpath, dirnames, filenames in os.walk(d):
            dirnames[:] = [x for x in dirnames
                           if x != "__pycache__" and not x.startswith("_retired")]
            for fn in filenames:
                if fn.endswith(".py"):
                    yield os.path.join(dirpath, fn)


n_a = n_b = n_files = 0
for fp in live_tools():
    rel = os.path.relpath(fp, ROOT)
    if rel.endswith("hulan_path.py"):
        continue
    n_files += 1
    lines = io.open(fp, encoding="utf-8", errors="replace").read().splitlines()
    for i, l in enumerate(lines, 1):
        _norm = l.replace(u"\\", u"/")
        if OLD_MIRROR in _norm or (SEED in l and u"佛陀的護欄" in l):
            n_b += 1
            fails.append(u"乙 %s:%d 殘留舊鏡射代號 → %s" % (rel, i, l.strip()[:70]))
        for m in ABS_TXT.findall(l):
            if os.path.basename(m.strip("\"'")).startswith(PREFIX):
                n_a += 1
                fails.append(u"甲 %s:%d 硬編正文檔路徑 → %s" % (rel, i, l.strip()[:70]))
print(u"甲 硬編路徑 %d 處｜乙 舊徑殘留 %d 處｜工具檔 %d 支" % (n_a, n_b, n_files))

BASES = [ROOT, os.path.join(ROOT, "_archive", u"舊本")]   # 舊 = U+820A（勿誤寫 U+8208「興」）
src_dir = os.path.dirname(HP.SRC) if HP.SRC else None
ok_c = bool(src_dir) and os.path.isfile(HP.SRC) and src_dir in BASES
layer_hits = [f for f in os.listdir(src_dir)] if src_dir and os.path.isdir(src_dir) else []
layer_hits = [f for f in layer_hits if f.startswith(PREFIX) and f.endswith(".txt")]
if not ok_c or len(layer_hits) != 1:
    fails.append(u"丙 HP.SRC 所在層非根目錄亦非 `_archive/舊本`，或該層不止一支：%s" % layer_hits)
print(u"丙 HP.SRC＝該層之唯一 護欄 檔：%s（所在層 %s・該層 %d 支）"
      % (ok_c and len(layer_hits) == 1, os.path.relpath(src_dir or ".", ROOT), len(layer_hits)))

n_d = 0
n_soft = 0
home = os.path.expanduser("~")
desk = None
for cand in (os.path.join(home, "OneDrive", u"\u684c\u9762"), os.path.join(home, u"\u684c\u9762")):
    if os.path.isdir(cand):
        desk = cand
        break
SKIP = {"Python", "__pycache__", "node_modules", "cbeta", "wiki_juan", "cache", "Cache"}
if desk:
    import hashlib
    import time
    live_h = hashlib.sha256(io.open(HP.SRC, "rb").read()).hexdigest()
    live_m = os.path.getmtime(HP.SRC)
    for dirpath, dirnames, filenames in os.walk(desk):
        depth = dirpath[len(desk):].count(os.sep)
        dirnames[:] = [x for x in dirnames if x not in SKIP and not x.startswith(".")]
        if depth >= 4:
            dirnames[:] = []
        for fn in filenames:
            if fn != BN:
                continue
            fp = os.path.join(dirpath, fn)
            # 第 211 輪：Git Bash 喚起時 HP.SRC 之碟符為小寫 `c:`，os.walk 自桌面
            # 得大寫 `C:`；abspath 在 Windows 不正規化碟符大小寫，正本遂自認「外份」。
            if os.path.normcase(os.path.realpath(fp)) == os.path.normcase(os.path.realpath(HP.SRC)):
                continue
            b = io.open(fp, "rb").read()
            tag = "size=%d sha=%s mt=%s" % (
                len(b), hashlib.sha256(b).hexdigest()[:12],
                time.strftime("%Y-%m-%d %H:%M",
                              time.localtime(os.path.getmtime(fp))))
            if hashlib.sha256(b).hexdigest() == live_h:
                n_d += 1
                fails.append(u"丁 與正本全等之外份（兩份正本必有一份是陷阱）：%s｜%s" % (fp, tag))
            elif os.path.getmtime(fp) >= live_m:
                n_d += 1
                fails.append(u"丁 不早於正本之外份（恐為平行改稿，正本 mt=%s）：%s｜%s" % (
                    time.strftime("%Y-%m-%d %H:%M", time.localtime(live_m)), fp, tag))
            else:
                n_soft += 1
                print(u"  · 軟報 舊同名稿（不在正本之災，惟勿誤編輯）：%s｜%s" % (fp, tag))
    print(u"丁 桌面同名檔：硬病 %d 處｜較舊之稿 %d 處（掃描深度 ≤4）" % (n_d, n_soft))
else:
    print(u"丁 找不到桌面目錄，此檢未行")

n_e = 0
stale = []
for f in sorted(os.listdir(ROOT)):
    if os.path.isfile(os.path.join(ROOT, f)) and u".bak" in f:
        n_e += 1
        stale.append(f)
if n_e:
    fails.append(u"戊 正本同層留 %d 枚備份檔（今制：俱入 `_archive/備份/%s`，取 HP.bakpath(tag)）：%s" % (
        n_e, os.path.basename(HP.BACKUP), u"、".join(stale[:3])))
print(u"戊 正本同層之備份：%d 枚（須 0）｜備份庫＝%s" % (n_e, os.path.relpath(HP.BACKUP, ROOT)))
n_legacy = 0
for fp in live_tools():
    try:
        s = io.open(fp, encoding="utf-8", errors="replace").read()
    except Exception:
        continue
    if u"BOOK + u\".bak" in s or u"BOOK + \".bak" in s:
        n_legacy += 1
if n_legacy:
    print(u"· 軟報 尚有 %d 支一次性之刀檔作 `BOOK + \".bakNN\"`（已跑畢之舊器，重跑會髒根目錄）" % n_legacy)

for f in fails[:20]:
    print(u"  ✗ " + f)
print(u"判：甲乙戊須 0、丁須 0、丙須真｜今 %s" % (u"合格" if not fails else u"不合格（%d 項）" % len(fails)))
sys.exit(1 if fails else 0)
