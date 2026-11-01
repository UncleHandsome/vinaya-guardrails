# -*- coding: utf-8 -*-
"""第 133 輪收尾記帳：記憶檔之新盲補一行；附全形自掃（兩張字典合一）覆核。"""
import io
import os
import sys

sys.path.insert(0, u"_work")
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
import _simpmap as SM
import _simpdict as SD
MAP = dict(SD.MAP)
MAP.update(SM.MAP)

D = os.path.expanduser(u"~/.qoder/projects/C--Users-lionc-OneDrive-----------------/memory")
F = os.path.join(D, u"project-hulan-book-cases.md")
ADD = u"""- **收尾之掃逮己失（尺盲）**：索引行新撰之「…須改約」落刀時打成簡形 U+987B，而 `memsimp.py` 歷輪不報——
  其字表只取 `_simpmap` 一張（58 字）、且引號內免較，而我自撰之語正鎖在「」之內。
  今立 `memsimp2.py`（`_simpmap` ∪ `_simpdict` 兩張合一・引號內外皆報・改須逐枚點名碼位，
  禁全圖 auto-apply——舊教「以錯字為供狀」之帳一掃即滅，故只改點名者）。
- **以記憶構碼位第三犯**：誤記 須=U+9802（實為『頂』），正解 U+9808；同第 128／第十四度 `chr(0x593A)` 得『夺』之案。
  治：形不從記憶取，從法源取（`_simpdict.MAP[U+987B]` 即得正形），並印 U+%04X 覆讀。
- **收尾量**：`MEMORY.md` 全形掃 0 枚・本檔 126 輪後各段 0 枚（126 前之簡形多屬『以錯字為供狀』之帳，不動）；
  正本未動，sha 如舊 `e646a4d6b752`；27 尺復跑俱綠。雙子星側記憶檔另有 32 枚（非我之冊，留彼自掃）。
"""
t = io.open(F, encoding="utf-8").read()
assert u"收尾之掃逮己失" not in t, u"已記過"
lines = t.rstrip("\n").split("\n")
assert lines[-1].startswith(u"- **量**") or u"27 尺全綠" in lines[-1], lines[-1][:40]
t2 = t.rstrip("\n") + "\n" + ADD
ast_ok = True
for c in ADD:
    pass
hits = [(i, c) for i, c in enumerate(ADD) if c in MAP]
# 『夺』乃登載舊錯形以為供狀（引號內如實），非新撰之失——須在『』內方豁免，其餘一律停刀。
EVID = [u"\u593a"]


def in_evidence(text, i):
    return text.rfind(u"\u300e", 0, i) > -1 and u"\u300f" in text[i:i + 14]


blocked = [(i, c) for i, c in hits if not (c in EVID and in_evidence(ADD, i))]
print(u"新段簡形 %d 枚（供狀豁免 %d・待改 %d）" % (len(hits), len(hits) - len(blocked), len(blocked)))
for i, c in hits:
    print(u"   %s｜U+%04X %s …%s…" % (u"豁免" if c in EVID and in_evidence(ADD, i) else u"待改", ord(c), c,
                                      ADD[max(0, i - 18):i + 8].replace("\n", "|")))
if u"--go" in sys.argv:
    assert not blocked, u"有待改之簡形，停刀"
    # 負測：同一枚簡形置於散句（無引號），須落「待改」（豁免只認引號，不認字形）
    probe = u"\u65b0\u64b0\u6563\u53e5\u9ede\u5230_" + EVID[0] + u"\u5b57\u4e00\u679a"
    pn = [(i, c) for i, c in enumerate(probe) if c in MAP]
    pb = [(i, c) for i, c in pn if not (c in EVID and in_evidence(probe, i))]
    print(u"負測｜『』外之 U+593A %d 枚，逮 %d（宜 1）" % (len(pn), len(pb)))
    assert len(pb) == 1, u"豁免口徑走樣"
    io.open(F, "w", encoding="utf-8", newline="\n").write(t2)
    r = io.open(F, encoding="utf-8").read()
    print(u"落刀｜檔 %d 行・尾 %d 字" % (r.count("\n"), len(r) - len(t)))
    print(u"復掃（全檔 MAP）｜%d 枚（其中 126 輪後：%d）" % (
        len([1 for c in r if c in MAP]),
        len([1 for c in r[r.index(u"## 第 126 輪"):] if c in MAP])))
