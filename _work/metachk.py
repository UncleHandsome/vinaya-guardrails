# -*- coding: utf-8 -*-
"""metachk.py —— 編輯元語言殘留尺（metachk）。

硬域：路徑／腳本名、輪次與外路報告、舊按今補、草稿待補、工具流程語。
引文、圍欄與正常評論詞豁免；當前零命中仍須以植入負測證明尺非啞。
用法：python -X utf8 _work/metachk.py
"""
import io
import os
import re
import sys

_R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
for _p in (_R, os.path.join(_R, "_work")):
    if _p not in sys.path:
        sys.path.insert(0, _p)
import hulan_path as HP

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
NL = chr(13) + chr(10)
L = HP.text().split(NL)
PATTERNS = [
    (u"路徑／腳本", re.compile(u"_work/|_print/|_archive/|\\.py\\b|\\.txt\\b|C:\\\\|Path\\(|build_hulan|refchk|chongzhi|hlregister|verify\\d+|probe\\d+")),
    (u"輪次／報告", re.compile(u"本輪|上輪|下輪|今輪|舊輪|第(?:[0-9]{2,}|[一二三四五六七八九十]{2,})輪|外路第?[0-9一二三四五六七八九十百]+|第[一二三四五六七八九十百]+批|審稿|審查報告|修訂建議|修改建議")),
    (u"舊補／草稿", re.compile(u"舊按|本輪今補|今補入|今補一條|今補一段|今補入冊|舊稿|新稿|前版|舊版|修訂版|編者按|編者注|作者按|作者注|筆者按|筆者注|校按|補記|新增專款|刪除段|待補|未完之稿|未完待續|TODO|FIXME|交付殘跡|草稿|腳手架|完美歸位|歸位的深遠意義|圖今補")),
    (u"工具流程", re.compile(u"驗收器|量尺|硬尺|常設尺|跑批|提交|產物層|生成器|產生器|校勘器|負測|探針")),
    (u"AI／報告", re.compile(u"外路|AI\\b|人工智慧|機器人|ChatGPT|GPT\\b|提示詞|prompt\\b")),
]
QUOTE = re.compile(u"「[^」]*」|『[^』]*』|`[^`]*`")


def inside(pos, spans):
    return any(a <= pos < b for a, b in spans)


def scan(lines):
    hits = []
    inf = False
    for n, line in enumerate(lines, 1):
        if line.startswith(u"```"):
            inf = not inf
            continue
        if inf:
            continue
        qs = [(m.start(), m.end()) for m in QUOTE.finditer(line)]
        for cat, rx in PATTERNS:
            for m in rx.finditer(line):
                if not inside(m.start(), qs):
                    hits.append((n, cat, m.group(0), line.strip()))
    return hits


hits = scan(L)
print(u"編輯元語言殘留｜命中 %d" % len(hits))
for n, cat, word, line in hits:
    print(u"  L%d｜%s｜%s｜%s" % (n, cat, word, line[:160]))

plants = [
    (u"路徑／腳本", u"_work/x.py"),
    (u"輪次／報告", u"第99輪"),
    (u"輪次／報告", u"第九十九批"),
    (u"舊補／草稿", u"TODO"),
    (u"工具流程", u"驗收器"),
    (u"舊補／草稿", u"完美歸位"),
    (u"AI／報告", u"人工智慧"),
]
results = []
for want, plant in plants:
    got = scan([plant])
    ok = bool(got) and all(x[1] == want for x in got)
    results.append(ok)
    print(u"  負測｜%s｜%s" % (plant, u"逮" if ok else u"失守"))

exempt = [
    [u"本書說：「_work/x.py」是工具。"],
    [u"```", u"_work/x.py", u"```"],
    [u"第一輪辯論結束。"],
    [u"心理模型與演算法不同。"],
]
for sample in exempt:
    ok = not scan(sample)
    results.append(ok)
    print(u"  豁免｜%s｜%s" % (sample[-1][:36], u"放" if ok else u"誤紅"))

print(u"負測／豁免｜%d/%d 合" % (sum(results), len(results)))
sys.exit(1 if hits or not all(results) else 0)
