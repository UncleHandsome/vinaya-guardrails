# -*- coding: utf-8 -*-
"""第 140 輪記帳：兩式重建之帳（長帳補一節・索引更新；形從法源取・數由產物算）。"""
import io
import os
import sys

sys.path.insert(0, u"_work")
sys.path.insert(0, u".")
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
import hashlib
import hulan_path as HP
import _simpmap as SM
import _simpdict as SD
MAP = dict(SD.MAP)
MAP.update(SM.MAP)

raw = io.open(HP.SRC, "rb").read()
SHA = hashlib.sha256(raw).hexdigest()[:12]
P1 = os.path.join(HP.ROOT, u"_print", u"佛陀的護欄_四分律戒律之行為心理學解析_影印版.pdf")
P2 = os.path.join(HP.ROOT, u"_print", u"佛陀的護欄_四分律戒律之行為心理學解析_螢幕版.pdf")
import pymupdf
n1 = len(pymupdf.open(P1))
n2 = len(pymupdf.open(P2))
print(u"產物實量｜正本 %d 行・%d B・sha %s｜影印 %d 頁・螢幕 %d 頁" % (
    raw.count(b"\r\n") + 1, len(raw), SHA, n1, n2))

D = os.path.expanduser(u"~/.qoder/projects/C--Users-lionc-OneDrive-----------------/memory")
LED = os.path.join(D, u"project-hulan-book-cases.md")
IDX = os.path.join(D, u"MEMORY.md")

ADD = u"""## 第 140 輪（2026-11-02・兩式重建：積輪 4 清債）

- **令**：『重建』。依次出影印版・螢幕版（**不用並行**——兩式共用 `_toccache*.json`／`_hulantoc*.json`，
  並行則 cache 相噬；此約自此輪寫明）。
- **產物**：影印版 **%d 頁**・6589 KB（總用時 56 秒）・內嵌大綱 401 條（定位失敗 0）・
  目錄頁碼注入 312 條／實測 312 條（1 回合收斂）・圍欄回量 28/28 段俱合版寬・頁眉蓋 196 頁跳前置 23。
  螢幕版 **%d 頁**・6590 KB・同綱。
- **驗**：兩式 `verify_hulan.py` 甲乙丙丁戊己庚**七檢俱中**（己：歷號 79 枚印面缺 0・字母誤植 0；
  庚：管轄 218 頁・應蓋而無 0／題不合 0／應無而蓋 0，四判俱點名）。
- **尺**：`hlbattery` **30 尺全綠**（hlgrid 之『陳印鑑』隨重建而解——積輪 4：134–139 之書刀今俱入冊）。
- **量**：正本未動（重建不改源檔）**6,615 行・834,338 B・sha `%s`**。
""" % (n1, n2, SHA)

CUTS = [
    (IDX, u"**第 139 輪止：6,615 行・834,338 B・sha `03b3a185f50b`",
     u"**第 140 輪止：6,615 行・834,338 B・sha `03b3a185f50b`"),
    (IDX, u"・兩式 241 頁（21 章・125 案；印面仍 133 版）・七檢俱中・30 尺全綠（hlgrid 紅於『陳印鑑』，積輪 4：134–139 之書刀未出冊）",
     u"・兩式 %d 頁（21 章・125 案；140 重建，印面即 139 版）・七檢俱中・30 尺全綠（**積輪 0**）" % n1),
    (IDX, u"歷戒明細俱在檔內（113 節）。", u"歷戒明細俱在檔內（114 節）。"),
]
t1 = io.open(LED, encoding="utf-8").read()
t2 = io.open(IDX, encoding="utf-8").read()
assert u"第 140 輪（2026-11-02" not in t1, u"帳已記過"
picked = sorted({c for c in (ADD + u"".join(b for _f, _a, b in CUTS)) if c in MAP})
ADD = u"".join(MAP[c] if c in MAP else c for c in ADD)
CUTS = [(f, a, u"".join(MAP[c] if c in MAP else c for c in b)) for f, a, b in CUTS]
print(u"歸簡換形｜%s" % (u"、".join(u"%s→%s" % (c, MAP[c]) for c in picked) or u"無需"))
rest = sorted({c for c in (ADD + u"".join(b for _f, _a, b in CUTS)) if c in MAP})
bad = []
print(u"字形｜簡形 %d 枚：%s" % (len(rest), u"".join(rest) or u"無"))
if rest:
    bad.append((u"簡形", u"".join(rest)))
for f, a, b in CUTS:
    t = t1 if f == LED else t2
    if t.count(a) != 1:
        bad.append((os.path.basename(f), t.count(a), a[:16]))
    print(u"錨｜%-30s｜命中 %d" % (os.path.basename(f), t.count(a)))
if bad:
    print(u"停刀｜%s" % bad)
    sys.exit(1)
print(u"校目｜俱中%s" % (u"（乾跑）" if u"--go" not in sys.argv else u""))
if u"--go" in sys.argv:
    io.open(LED, "w", encoding="utf-8", newline="\n").write(t1.rstrip("\n") + "\n\n" + ADD)
    for _f, a, b in CUTS:
        t2 = t2.replace(a, b, 1)
    io.open(IDX, "w", encoding="utf-8", newline="\n").write(t2)
    r1 = io.open(LED, encoding="utf-8").read()
    r2 = io.open(IDX, encoding="utf-8").read()
    print(u"覆讀｜帳 %d 行・索引見第 140：%s・見積輪 0：%s" % (
        r1.count("\n"), u"是" if u"第 140 輪止" in r2 else u"否", u"是" if u"積輪 0" in r2 else u"否"))
