# -*- coding: utf-8 -*-
"""第 190 輪補・PDF 獨立驗收三項（唯讀）。

甲・全書籤：build_outline 同一標題法源，逐條確認目標頁確見其題，且實際大綱與重算大綱全等。
乙・全目錄：cache 注入頁碼、印面 toc_scan 重算頁碼、PDF 目錄右緣數字三序列逐項對合。
丙・結構：可開未修復、頁尺寸一致、字型全嵌、全白頁0、正文細字0、字框不出頁、書訊合式。
輸出：_work/pdfaccept190.tsv（暫存明細）；不重建、不改 PDF。
用法：python -X utf8 _work/pdfaccept190.py
"""
import csv
import hashlib
import io
import json
import os
import re
import sys

_R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
for _p in (_R, os.path.join(_R, "_work"), os.path.join(_R, "_print")):
    if _p not in sys.path:
        sys.path.insert(0, _p)
import hulan_path as HP
import _tk
import pymupdf
import build_hulan as BH

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
NL = chr(13) + chr(10)
OUT = os.path.join(_R, "_work", "pdfaccept190.tsv")
WRITE = u"--write" in sys.argv
PDFS = [
    (u"影印", u"佛陀的護欄_四分律戒律之行為心理學解析_影印版.pdf", u"_hulantoc.json"),
    (u"螢幕", u"佛陀的護欄_四分律戒律之行為心理學解析_螢幕版.pdf", u"_hulantoc_screen.json"),
]
src = io.open(HP.SRC, encoding="utf-8-sig", newline="").read().replace(chr(13) + chr(10), chr(10)).split(chr(10))
md_src = BH.MD if os.path.isfile(BH.MD) else HP.SRC
md_lines = io.open(md_src, encoding="utf-8-sig", newline="").read().replace(chr(13) + chr(10), chr(10)).split(chr(10))
hs = BH.headings(md_lines)
assert len(hs) == 408
items, ths = BH.toc_items(src), BH.toc_headings(src)
assert len(items) == 311 and len(ths) > 0
OK, BAD = [], []


def chk(tag, cond, detail=u""):
    (OK if cond else BAD).append(tag)
    print(u"  %s %s｜%s" % (u"✓" if cond else u"✗", tag, detail))


def norm(s):
    return _tk.norm(s)


def printed_toc_numbers(doc):
    """目錄右緣純數字 span，依頁／行序回；排除頁腳。"""
    got = []
    for pi, page in enumerate(doc):
        w, h = page.rect.width, page.rect.height
        cand = []
        for block in page.get_text("dict")["blocks"]:
            for ln in block.get("lines", []):
                for sp in ln.get("spans", []):
                    t = sp["text"].strip()
                    x0, y0, x1, y1 = sp["bbox"]
                    if re.fullmatch(r"\d+", t) and x0 > w * 0.75:
                        cand.append((round(y0, 1), x0, int(t), pi + 1))
        if len(cand) >= 5:
            got.extend((pg, num) for _y, _x, num, pg in sorted(cand))
    return got


rows = []
for tag, f, cache_name in PDFS:
    p = os.path.join(_R, "_print", f)
    raw = io.open(p, "rb").read()
    doc = pymupdf.open(p)
    npage = len(doc)
    print(u"\n== %s ＝=" % tag)

    expected, miss = BH.build_outline(doc, hs)
    actual = doc.get_toc()
    page_bad = []
    for lv, title, pg in actual:
        if not (1 <= pg <= npage) or norm(title) not in norm(doc[pg - 1].get_text()):
            page_bad.append((lv, title[:30], pg))
    chk(u"甲・全書籤", not miss and not page_bad and actual == expected and len(actual) == 408,
        u"實際 %d・重算 %d·定位缺 %d·頁面缺題 %d" % (len(actual), len(expected), len(miss), len(page_bad)))

    cache = json.load(io.open(os.path.join(_R, "_print", cache_name), encoding="utf-8"))
    recomputed, _scan_rows, lost, via_full = BH.toc_scan(doc, items, ths)
    printed = printed_toc_numbers(doc)
    seq_cache = list(cache["pages"].values())
    seq_real = list(recomputed.values())
    seq_pdf = [n for _pg, n in printed]
    chk(u"乙・全目錄", not lost and via_full == 0
        and cache.get(u"ver") == BH.TOC_VER and cache.get(u"npage") == npage
        and len(seq_cache) == len(seq_real) == len(seq_pdf) == 311
        and seq_cache == seq_real == seq_pdf,
        u"cache %d・重算 %d・印面數字 %d｜版本 %s／頁數 %s｜全頁退路 %d"
        % (len(seq_cache), len(seq_real), len(seq_pdf), cache.get(u"ver"), cache.get(u"npage"), via_full))

    sizes = {(round(pg.rect.width, 2), round(pg.rect.height, 2), pg.rotation) for pg in doc}
    blank = [i + 1 for i, pg in enumerate(doc) if len(pg.get_text().strip()) < 5]
    fonts = {}
    small, overflow = [], []
    for i, pg in enumerate(doc):
        w, h = pg.rect.width, pg.rect.height
        for ft in pg.get_fonts(full=True):
            xref, ext, typ, basefont = ft[:4]
            embedded = bool(doc.extract_font(xref)[3])
            fonts[(basefont, ext, typ)] = embedded
        for block in pg.get_text("dict")["blocks"]:
            for ln in block.get("lines", []):
                for sp in ln.get("spans", []):
                    t = sp["text"].strip()
                    if not t:
                        continue
                    x0, y0, x1, y1 = sp["bbox"]
                    if y0 > 55 and y1 < h - 55 and sp["size"] < 8.99:
                        small.append((i + 1, round(sp["size"], 2), t[:16]))
                    if x0 < -1 or y0 < -1 or x1 > w + 1 or y1 > h + 1:
                        overflow.append((i + 1, t[:16], (x0, y0, x1, y1)))
    unembedded = [k for k, yes in fonts.items() if not yes]
    title = (doc.metadata or {}).get("title") or u""
    chk(u"丙・PDF 結構", not doc.is_repaired and not doc.needs_pass and len(sizes) == 1
        and not blank and not unembedded and not small and not overflow
        and tag in title and npage == 257,
        u"修復 %s・密碼 %s｜尺寸 %s｜白頁 %s｜字型 %d／未嵌 %s｜細字 %d｜出框 %d"
        % (doc.is_repaired, doc.needs_pass, sizes, blank, len(fonts), unembedded, len(small), len(overflow)))
    rows.append([tag, f, len(raw), hashlib.sha256(raw).hexdigest()[:12], npage,
                 len(actual), len(seq_pdf), len(sizes), len(blank), len(fonts),
                 len(unembedded), len(small), len(overflow), title])
    doc.close()

print(u"\n== PDF 獨立驗收：%d 合・%d 不合 ==" % (len(OK), len(BAD)))
if BAD:
    print(u"不合者：%s" % BAD)

if WRITE:
    with io.open(OUT, "w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh, delimiter=chr(9), lineterminator=NL)
        w.writerow([u"式", u"檔", u"bytes", u"sha", u"頁", u"書籤", u"目錄", u"尺寸種",
                    u"白頁", u"字型", u"未嵌", u"細字", u"出框", u"title"])
        w.writerows(rows)
    print(u"明細 %s" % OUT)
else:
    print(u"明細未寫（預設唯讀；--write 才出 TSV）")
sys.exit(1 if BAD else 0)
