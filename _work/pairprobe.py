# -*- coding: utf-8 -*-
"""圍欄格寬之探針：量印面上每一枚「非全形而疑為全形」之字實占幾格。

病根：源檔之框線圖一律以「ord≥0x2E80＝兩格、其餘＝一格」排格（`pre_wide_span` 亦依此
加 `.pw` 至 1.1em，使 CJK 步進恰為框線之兩倍）。然 ord<0x2E80 之字若 Consolas 無其形，
瀏覽器退向正黑，其 advance 未必仍是一格——第卅九波實測『➔』之行右欄右漂 1.6 格，
歷波無尺知之（第 57 輪之探針只試過 →↑↓▼ 四箭，未試 ➔◄★╳）。

故立此器：以同一 CSS・同一字級，逐字印十枚，量其行寬，折算為格。
用法：python -X utf8 _work/pairprobe.py            # 自建探針冊並印
      python -X utf8 _work/pairprobe.py --pdf PATH # 改量既有探針冊
"""
import io
import os
import re
import subprocess
import sys
import tempfile
import unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "_print"))

CSS = (
    "@page { size: A4; margin: 10mm; }\n"
    "html, body { margin: 0; padding: 0; }\n"
    "pre { font-family: \"Consolas\", \"Courier New\", \"Microsoft JhengHei\", monospace;"
    " font-size: 10.8pt; line-height: 1.34; margin: 0; padding: 0; }\n"
)

CAND = [
    "\u2500", "\u00b7", "\u2502", "\u25bc", "\u25ba", "\u2510", "\u250c", "\u2534",
    "\u2014", "\u2605", "\u252c", "\u253c", "\u2514", "\u251c", "\u2573", "\u2794",
    "\u0101", "\u2192", "\u25b2", "\u2518", "\u25c4", "\u2524", "\u2026", "\u1e47",
    "\u2267", "\u1e43", "\u00f1", "\u012b", "\u0100", "\u016b", "\u1e6d", "\u00d7",
    "\u2191", "\u2193", "\u250c", "\u25c6", "\u25cf", "\u25a0", "\u2501", "\uff0b",
]


def fences_chars():
    """掃兩正本每一段圍欄內出現之非全形字（ord<0x2E80），回 Counter。"""
    import collections
    got = collections.Counter()
    for fn in (u"起心動念：四分律的心智顯微鏡與唯識解剖.txt",
               u"如法推尋：僧伽憲政、法權審理與修復正義.txt"):
        inf = False
        for l in io.open(os.path.join(ROOT, fn), encoding="utf-8").read().split("\n"):
            if l.startswith("```"):
                inf = not inf
                continue
            if inf:
                for c in l:
                    if 0x80 <= ord(c) < 0x2E80:
                        got[c] += 1
    return got


def build_html(path, lines):
    html = ("<!doctype html><html><head><meta charset=\"utf-8\"><style>%s</style></head>"
            "<body><pre>%s</pre></body></html>") % (CSS, "\n".join(lines))
    io.open(path, "w", encoding="utf-8").write(html)


def render(html, pdf):
    from build38 import find_browser
    if os.path.exists(pdf):
        os.remove(pdf)
    profile = tempfile.mkdtemp(prefix="probe-profile-")
    subprocess.run([find_browser(), "--headless=new", "--disable-gpu", "--no-first-run",
                    "--no-default-browser-check", "--disable-extensions",
                    "--user-data-dir=" + profile, "--no-pdf-header-footer",
                    "--print-to-pdf=%s" % pdf,
                    "file:///" + os.path.abspath(html).replace("\\", "/")],
                   check=True, cwd=HERE, timeout=600)
    for _ in range(600):
        if os.path.exists(pdf) and os.path.getsize(pdf) > 0:
            break
        import time
        time.sleep(0.25)
    return pdf


def rows(pdf):
    import pymupdf as pm
    d = pm.open(pdf)
    out = {}
    for bl in d[0].get_text("dict")["blocks"]:
        if bl["type"] != 0:
            continue
        for ln in bl["lines"]:
            txt = "".join(sp["text"] for sp in ln["spans"])
            if txt.strip():
                out[txt] = (ln["bbox"][0], ln["bbox"][2])
    d.close()
    return out


def main():
    chars = sorted(set(CAND) | set(fences_chars()))
    lines = ["0123456789" * 4]                       # 基準：40 個半形
    for c in chars:
        lines.append(c * 10)
    html = os.path.join(HERE, "_probe.html")
    pdf = os.path.join(HERE, "_probe.pdf")
    build_html(html, lines)
    if "--pdf" in sys.argv:
        pdf = sys.argv[sys.argv.index("--pdf") + 1]
    else:
        render(html, pdf)
    R = rows(pdf)
    base = R.get("0123456789" * 4)
    if not base:
        raise SystemExit("基準行未見——探針冊形制有變")
    cell = (base[1] - base[0]) / 40.0
    print(u"半形一格 = %.3fpt・候選 %d 字" % (cell, len(chars)))
    bad = []
    for c in chars:
        r = R.get(c * 10)
        if not r:
            print(u"  U+%04X %s 未印出（缺字？）" % (ord(c), unicodedata.name(c, "?")))
            bad.append((c, 0.0))
            continue
        g = (r[1] - r[0]) / 10.0 / cell
        flag = "" if abs(g - 1.0) < 0.12 else (u"★兩格" if g > 1.5 else u"△異格")
        if flag:
            bad.append((c, g))
        print(u"  U+%04X %s %.2f 格  %s" % (ord(c), c, g, flag))
    print(u"—— 非一格者 %d 枚：%s" % (len(bad), "".join(c for c, _ in bad)))
    print(u"（源檔格寬模型：ord>=0x2E80 為兩格，其餘一律一格）")


main()
