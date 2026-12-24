# -*- coding: utf-8 -*-
"""《無事的法度》單一建構入口（第 486 波重構整合）。

一次執行完整交付鏈，六步序列：
  sync     從單冊正本同步 PDF 產器稿 _print/daoxuan_書稿.txt
  pdf      單一產器 _print/build_books.py 一次出五正冊＋別冊十二式 PDF（print／screen）
  epub     五正冊＋別冊轉 EPUB3（pandoc＋框線圖 SVG 化＋封面）
  combined 影印版合訂上冊（卷一＋卷二）／下冊（卷三＋卷四＋單冊），奇偶對齊
  verify   產物唯讀覆核（新鮮度／頁數／書籤／文字層／EPUB 結構與 XHTML）
  parity   合訂奇偶精確驗證（專封面全文嚴格全等定位）

用法：
  python -X utf8 _print/build_all.py            # 全流程（預設）
  python -X utf8 _print/build_all.py pdf        # 僅跑單步
  python -X utf8 _print/build_all.py epub parity  # 多步

本檔由 _work/ 下六支歷史腳本（r427_sync_daoxuan、r437_build、build_epub、
build_combined、r427_verify_products、r483_parity）逐行等價整合，行為不變。
"""
import html
import os
import re
import subprocess
import sys
import unicodedata
import zipfile
from pathlib import Path
from xml.etree import ElementTree as ET

import pymupdf
import pymupdf as pm

ROOT = Path(__file__).resolve().parent.parent
PDF = ROOT / "PDF"
EPUB = ROOT / "EPUB"
WORK = ROOT / "_work"
PRINT = ROOT / "_print"
WINDIR = os.environ.get("WINDIR", r"C:\Windows")
FENCE = chr(96) * 3
date_time_stamp = (2026, 12, 15, 8, 0, 0)
VOID = re.compile(r"<(br|hr|img|input|meta|link)(?=[\s>])(?![^>]*/>)([^>]*?)(?<!/)>", re.I)


# ══════════════════════════════════════════════════════════════════
# 1. sync：從單冊正本同步 PDF 產器稿
# ══════════════════════════════════════════════════════════════════
def step_sync():
    import hashlib
    SRC = ROOT / "原稿/轉譯與爭議：道宣〈南山三大部〉與漢傳律學千年考辯.txt"
    PROD = PRINT / "daoxuan_書稿.txt"
    raw = SRC.read_bytes()
    assert raw.count(b"\n") == raw.count(b"\r\n") == raw.count(b"\r"), "正本非纯 CRLF"
    lines = raw.decode("utf-8").split("\r\n")
    idx = [i for i, l in enumerate(lines) if l.startswith("## 【自序】")]
    assert len(idx) == 1, "自序錨應唯一，got %d" % len(idx)
    body = lines[idx[0]:]
    n_toc = sum(1 for l in body if l == "## 【目錄】")
    assert n_toc == 1, "目錄錨應唯一，got %d" % n_toc
    body = ["## 【全書開卷標準目錄】" if l == "## 【目錄】" else l for l in body]
    assert body[0].startswith("## 【自序】"), "首行非自序"
    assert "從「神聖追尊」回到「歷史現場」" in body[0], "自序標題非新稿"
    assert not any("祖師神龕" in l for l in body), "產器稿殘留舊自序標題"
    assert any(l == "## 【全書開卷標準目錄】" for l in body), "缺目錄標題"
    prod_text = "\n".join(body) + "\n"
    assert prod_text.count("\r") == 0, "產器稿不應含 CR"
    PROD.write_bytes(prod_text.encode("utf-8"))
    chk = PROD.read_bytes()
    assert chk == prod_text.encode("utf-8"), "產器稿寫入不符"
    print("WROTE %s %d B sha12 %s lines %d"
          % (PROD.name, len(chk), hashlib.sha256(chk).hexdigest()[:12], len(body)))


# ══════════════════════════════════════════════════════════════════
# 2. pdf：單一產器五冊十式
# ══════════════════════════════════════════════════════════════════
def step_pdf():
    STEPS = [
        ("books_print", ["_print/build_books.py", "print"]),    # 五正冊＋別冊影印版（精簡・刪附錄；別冊全收）
        ("books_screen", ["_print/build_books.py", "screen"]),  # 五正冊＋別冊螢幕版（完整）
    ]
    for tag, args in STEPS:
        cmd = [sys.executable, "-X", "utf8"] + args
        print("=== %s : %s" % (tag, " ".join(args)), flush=True)
        r = subprocess.run(cmd, cwd=str(ROOT), capture_output=True, text=True,
                           encoding="utf-8", errors="replace")
        tail = "\n".join((r.stdout or "").rstrip().split("\n")[-6:])
        print(tail, flush=True)
        print("--- rc=%d" % r.returncode, flush=True)
        if r.returncode != 0:
            print((r.stderr or "")[-2000:], flush=True)
            raise SystemExit("BUILD STOPPED at %s rc=%d" % (tag, r.returncode))
    print("ALL PDF BUILDS DONE", flush=True)


# ══════════════════════════════════════════════════════════════════
# 3. epub：五冊轉 EPUB3
# ══════════════════════════════════════════════════════════════════
PANDOC = "pandoc"
EPUB_BOOKS = [
    ("卷一_防非衛性：律藏的行為防禦與制度治理析論.txt", "卷一_防非衛性.epub",
     "PDF/卷一_防非衛性_律藏的行為防禦與制度治理析論_影印版.pdf",
     "防非衛性：律藏的行為防禦與制度治理析論"),
    ("卷二_起心動念：四分律的心智顯微鏡與唯識解剖.txt", "卷二_起心動念.epub",
     "PDF/卷二_起心動念_四分律的心智顯微鏡與唯識解剖_影印版.pdf",
     "起心動念：四分律的心智顯微鏡與唯識解剖"),
    ("卷三_如法推尋：僧伽自治、程序審理與過失修復.txt", "卷三_如法推尋.epub",
     "PDF/卷三_如法推尋_僧伽自治程序審理與過失修復_影印版.pdf",
     "如法推尋：僧伽自治、程序審理與過失修復"),
    ("轉譯與爭議：道宣〈南山三大部〉與漢傳律學千年考辯.txt", "轉譯與爭議.epub",
     "PDF/轉譯與爭議_道宣南山三大部與漢傳律學千年考辯_影印版.pdf",
     "轉譯與爭議：道宣〈南山三大部〉與漢傳律學千年考辯"),
    ("卷四_隨方應行：現代戒律持守與當代道場治理.txt", "卷四_隨方應行.epub",
     "PDF/卷四_隨方應行_現代戒律持守與當代道場治理_影印版.pdf",
     "卷四・隨方應行：現代戒律持守與當代道場治理"),
    ("別冊_總附錄暨跨冊檢索工具冊.txt", "別冊_總附錄暨跨冊檢索工具冊.epub",
     "PDF/別冊_總附錄暨跨冊檢索工具冊_影印版.pdf",
     "別冊・總附錄暨跨冊檢索工具冊"),
]
EPUB_CSS = """@page { margin: 1.1em 1em; }
body { font-family: "Noto Sans TC", "Microsoft JhengHei", "PingFang TC", serif; line-height: 1.75; }
h1 { page-break-before: always; margin-top: 1.2em; }
h2, h3, h4, h5 { page-break-after: avoid; }
table { border-collapse: collapse; width: 100%; font-size: .88em; margin: 1em 0; }
th, td { border: 1px solid #999; padding: .3em .45em; vertical-align: top; }
th { background: #f2f2f2; }
blockquote { margin: .8em 1.2em; color: #333; }
pre { white-space: pre-wrap; font-family: monospace; font-size: .78em; }
figure.ascii-diagram { margin: 1.1em 0; page-break-inside: avoid; }
figure.ascii-diagram svg { display: block; width: 100%; height: auto; }
code { font-family: monospace; }
"""


def dwidth(s):
    return sum(2 if unicodedata.east_asian_width(ch) in ("W", "F") else 1 for ch in s)


def svg_for(block, mode="cell"):
    lines = block.rstrip("\n").split("\n")
    while lines and not lines[0].strip():
        lines.pop(0)
    while lines and not lines[-1].strip():
        lines.pop()
    if not lines:
        return ""
    cs, lh, pad = 7.4, 16.0, 10
    w = max(dwidth(x) for x in lines) * cs + pad * 2
    h = len(lines) * lh + pad * 2
    texts = []
    for i, line in enumerate(lines):
        if not line.strip():
            continue
        y = pad + lh * (i + 0.82)
        if mode == "row":
            line = line.rstrip()
            texts.append('<text xml:space="preserve" x="%d" y="%.1f" '
                         'textLength="%.1f" lengthAdjust="spacingAndGlyphs">%s</text>'
                         % (pad, y, dwidth(line) * cs, html.escape(line, quote=False)))
            continue
        x = float(pad)
        for ch in line.rstrip():
            if ch.strip():
                texts.append('<text x="%.1f" y="%.1f">%s</text>'
                             % (x, y, html.escape(ch, quote=False)))
            x += cs * (2 if unicodedata.east_asian_width(ch) in ("W", "F") else 1)
    return "\n".join([
        '<figure class="ascii-diagram">',
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %.1f %.1f" '
        'width="100%%" height="auto" role="img" aria-label="框線流程圖">' % (w, h),
        '<g font-family="monospace, \'Noto Sans Mono CJK TC\', \'Microsoft JhengHei\'" '
        'font-size="13" fill="#111">',
        *texts,
        '</g></svg>',
        '</figure>',
    ])


def epub_preprocess(text):
    lines = text.split("\n")
    out, i, n = [], 0, 0
    while i < len(lines):
        if lines[i].startswith(FENCE):
            j = i + 1
            while j < len(lines) and not lines[j].startswith(FENCE):
                j += 1
            body = "\n".join(lines[i + 1:j])
            out += ["", svg_for(body), ""]
            n += 1
            i = j + 1
            continue
        out.append("***" if lines[i] == "---" else lines[i])
        i += 1
    return "\n".join(out), n


def normalize_xhtml(dest):
    with zipfile.ZipFile(dest) as z:
        entries = [(i, z.read(i.filename)) for i in z.infolist()]
    fixed = 0
    out = []
    for info, data in entries:
        if info.filename.endswith(".xhtml"):
            s = data.decode("utf-8")
            s, n = VOID.subn(lambda m: "<%s%s />" % (m.group(1), m.group(2)), s)
            fixed += n
            data = s.encode("utf-8")
        out.append((info, data))
    tmp = dest.with_suffix(".epub.tmp")
    with zipfile.ZipFile(tmp, "w") as z:
        for info, data in out:
            zi = zipfile.ZipInfo(info.filename, date_time=date_time_stamp)
            zi.compress_type = (zipfile.ZIP_STORED if info.filename == "mimetype"
                                else zipfile.ZIP_DEFLATED)
            z.writestr(zi, data)
    tmp.replace(dest)
    return fixed


def epub_cover(pdf, dest):
    doc = pymupdf.open(pdf)
    pix = doc[0].get_pixmap(matrix=pymupdf.Matrix(1.25, 1.25), alpha=False)
    pix.save(dest)
    doc.close()
    return dest


def step_epub():
    TMP = WORK / "epub_tmp"
    TMP.mkdir(parents=True, exist_ok=True)
    EPUB.mkdir(parents=True, exist_ok=True)
    css = TMP / "epub.css"
    css.write_text(EPUB_CSS, encoding="utf-8")
    for src_name, epub_name, pdf_name, title in EPUB_BOOKS:
        src = ROOT / "原稿" / src_name
        raw = src.read_bytes().decode("utf-8")
        assert raw.count("\n") == raw.count("\r\n"), "正本非純 CRLF：" + src_name
        md, n = epub_preprocess(raw.replace("\r\n", "\n"))
        stem = src_name.split("：")[0]
        tmp_md = TMP / (stem + ".md")
        tmp_md.write_text(md, encoding="utf-8")
        cov = TMP / (stem + "_cover.png")
        epub_cover(ROOT / pdf_name, cov)
        dest = EPUB / epub_name
        cmd = [
            PANDOC, "-f", "markdown+raw_html+pipe_tables", "-t", "epub3",
            "--standalone", "--toc", "--toc-depth=3", "--split-level=1",
            "--metadata", "title=" + title,
            "--metadata", "creator=無事的法度",
            "--metadata", "lang=zh-Hant",
            "--css=" + str(css),
            "--epub-cover-image=" + str(cov),
            "-o", str(dest), str(tmp_md),
        ]
        r = subprocess.run(cmd, capture_output=True, text=True)
        if r.returncode:
            print("FAIL", src_name, r.stderr[-1200:])
            raise SystemExit(1)
        fixed = normalize_xhtml(dest)
        print("OK %-16s 流程圖 %3d 張  %8d B  void修 %3d  <- %s"
              % (epub_name, n, dest.stat().st_size, fixed, src_name))


# ══════════════════════════════════════════════════════════════════
# 4. combined：影印版合訂（奇偶對齊）
# ══════════════════════════════════════════════════════════════════
def cjk_font(pg, kind="serif", tag="cb"):
    cands = ("mingliu.ttc", "simsun.ttc") if kind == "serif" else ("msjh.ttc", "msyh.ttc")
    for n in cands:
        p = os.path.join(WINDIR, "Fonts", n)
        if os.path.isfile(p):
            nm = tag + ("s" if kind == "serif" else "h")
            pg.insert_font(fontname=nm, fontfile=p)
            return nm
    raise SystemExit("找不到可嵌入中文字型")


def draw_cover(pg, lines, edition):
    w, h = pg.rect.width, pg.rect.height
    fs, fh = cjk_font(pg, "serif", "cbs"), cjk_font(pg, "sans", "cbh")
    for m, sw in ((34, 1.6), (41, 0.5)):
        pg.draw_rect(pm.Rect(m, m, w - m, h - m), color=(0, 0, 0), width=sw)
    IN = 56

    def cen(y, s, txt, font=None, lh=1.5):
        font = font or fs
        rc = pg.insert_textbox(pm.Rect(IN, y, w - IN, y + s * lh * 6), txt,
                               fontname=font, fontsize=s, lineheight=lh,
                               color=(0, 0, 0), align=1)
        if rc < 0:
            raise SystemExit("合訂封面文字溢出：%s" % txt[:20])

    cen(h * 0.17, 12.5, "無 事 的 法 度", font=fh)
    cen(h * 0.225, 20, "影 印 合 訂 本", font=fs)
    pg.draw_line(pm.Point(w / 2 - 70, h * 0.285), pm.Point(w / 2 + 70, h * 0.285),
                 color=(0, 0, 0), width=1.1)
    y = h * 0.34
    for title, sub in lines:
        cen(y, 16, title, font=fs)
        cen(y + 20, 10.5, sub, font=fh)
        y += 58
    cen(h * 0.74, 11, "封面後依次接排：各冊原封面・空白頁・正文（奇偶對齊）", font=fh)
    cen(h * 0.80, 11.5, "第一版・%s" % edition, font=fh)


def combine(out_name, edition, vols, cover_lines):
    d = pm.open()
    base_size = pm.open(str(vols[0][0]))[0].rect
    cov = d.new_page(pno=0, width=base_size.width, height=base_size.height)
    draw_cover(cov, cover_lines, edition)
    toc = [[1, "合訂封面", 1]]
    WANT_PARITY = 0
    for path, label in vols:
        if (d.page_count + 1) % 2 != WANT_PARITY:
            d.new_page(pno=d.page_count, width=base_size.width, height=base_size.height)
        src = pm.open(str(path))
        base = d.page_count
        d.insert_pdf(src, from_page=0, to_page=0)
        d.new_page(pno=d.page_count, width=src[0].rect.width, height=src[0].rect.height)
        if src.page_count > 1:
            d.insert_pdf(src, from_page=1, to_page=src.page_count - 1)
        for lvl, title, pg in src.get_toc():
            np = base + 1 if pg == 1 else base + pg + 1
            toc.append([lvl, title, np])
        src.close()
    d.set_metadata({"title": "無事的法度・%s・影印合訂" % edition,
                    "author": "編者", "creator": "build_combined（沿用 build38 交付 PDF）",
                    "producer": "build_combined"})
    d.set_toc(toc)
    d.subset_fonts()
    out = PDF / out_name
    d.save(str(out), garbage=3, deflate=True)
    n = d.page_count
    d.close()
    chk = pm.open(str(out))
    lands = []
    p = 1
    for path, _ in vols:
        if (p) % 2 != WANT_PARITY:
            p += 1
        lands.append(p)
        p += 1
        p += pm.open(str(path)).page_count - 1
    parity = {i % 2 for i in lands}
    print("合訂：%s｜%d 頁｜%d KB｜書籤 %d 條｜分冊封面頁 %s（奇偶 %s）"
          % (out_name, n, out.stat().st_size // 1024, len(toc), lands,
             "一致" if len(parity) == 1 else "不一致"))
    chk.close()


def byprefix(prefix):
    hits = sorted(PDF.glob(prefix + "*影印版.pdf"))
    assert len(hits) == 1, (prefix, hits)
    return hits[0]


def step_combined():
    J1, J2, J3, J4, DX = (byprefix(p) for p in
                          ("卷一_", "卷二_", "卷三_", "卷四_", "轉譯與爭議_"))
    combine("無事的法度_影印合訂_上冊_防非衛性＋起心動念.pdf", "上冊（卷一・卷二）",
            [(J1, "卷一"), (J2, "卷二")],
            [("卷一《防非衛性》", "律藏的行為防禦與制度治理析論"),
             ("卷二《起心動念》", "四分律的心智顯微鏡與唯識解剖")])
    combine("無事的法度_影印合訂_下冊_如法推尋＋隨方應行＋轉譯與爭議.pdf", "下冊（卷三・卷四・轉譯與爭議）",
            [(J3, "卷三"), (J4, "卷四"), (DX, "單冊")],
            [("卷三《如法推尋》", "僧伽自治、程序審理與過失修復"),
             ("卷四《隨方應行》", "現代戒律持守與當代道場治理"),
             ("《轉譯與爭議》", "道宣〈南山三大部〉與漢傳律學千年考辯")])


# ══════════════════════════════════════════════════════════════════
# 5. verify：產物唯讀覆核
# ══════════════════════════════════════════════════════════════════
VER_PDFS = [
    ("原稿/卷一_防非衛性：律藏的行為防禦與制度治理析論.txt",
     "PDF/卷一_防非衛性_律藏的行為防禦與制度治理析論_影印版.pdf", "防非衛性"),
    ("原稿/卷二_起心動念：四分律的心智顯微鏡與唯識解剖.txt",
     "PDF/卷二_起心動念_四分律的心智顯微鏡與唯識解剖_影印版.pdf", "起心動念"),
    ("原稿/卷三_如法推尋：僧伽自治、程序審理與過失修復.txt",
     "PDF/卷三_如法推尋_僧伽自治程序審理與過失修復_影印版.pdf", "如法推尋"),
    ("原稿/轉譯與爭議：道宣〈南山三大部〉與漢傳律學千年考辯.txt",
     "PDF/轉譯與爭議_道宣南山三大部與漢傳律學千年考辯_影印版.pdf", "轉譯與爭議"),
    ("原稿/卷四_隨方應行：現代戒律持守與當代道場治理.txt",
     "PDF/卷四_隨方應行_現代戒律持守與當代道場治理_影印版.pdf", "隨方應行"),
    ("原稿/卷一_防非衛性：律藏的行為防禦與制度治理析論.txt",
     "PDF/卷一_防非衛性_律藏的行為防禦與制度治理析論_螢幕版.pdf", "防非衛性·螢幕"),
    ("原稿/卷二_起心動念：四分律的心智顯微鏡與唯識解剖.txt",
     "PDF/卷二_起心動念_四分律的心智顯微鏡與唯識解剖_螢幕版.pdf", "起心動念·螢幕"),
    ("原稿/卷三_如法推尋：僧伽自治、程序審理與過失修復.txt",
     "PDF/卷三_如法推尋_僧伽自治程序審理與過失修復_螢幕版.pdf", "如法推尋·螢幕"),
    ("原稿/轉譯與爭議：道宣〈南山三大部〉與漢傳律學千年考辯.txt",
     "PDF/轉譯與爭議_道宣南山三大部與漢傳律學千年考辯_螢幕版.pdf", "轉譯與爭議·螢幕"),
    ("原稿/卷四_隨方應行：現代戒律持守與當代道場治理.txt",
     "PDF/卷四_隨方應行_現代戒律持守與當代道場治理_螢幕版.pdf", "隨方應行·螢幕"),
    ("原稿/別冊_總附錄暨跨冊檢索工具冊.txt",
     "PDF/別冊_總附錄暨跨冊檢索工具冊_影印版.pdf", "別冊·影印"),
    ("原稿/別冊_總附錄暨跨冊檢索工具冊.txt",
     "PDF/別冊_總附錄暨跨冊檢索工具冊_螢幕版.pdf", "別冊·螢幕"),
]
VER_EPUBS = [
    ("EPUB/卷一_防非衛性.epub", "防非衛性"),
    ("EPUB/卷二_起心動念.epub", "起心動念"),
    ("EPUB/卷三_如法推尋.epub", "如法推尋"),
    ("EPUB/轉譯與爭議.epub", "轉譯與爭議"),
    ("EPUB/卷四_隨方應行.epub", "隨方應行"),
    ("EPUB/別冊_總附錄暨跨冊檢索工具冊.epub", "別冊"),
]


def step_verify():
    ok = 0
    fail = []

    def chk(tag, cond, detail=""):
        nonlocal ok
        if cond:
            ok += 1
        else:
            fail.append(tag + ("｜" + detail if detail else ""))

    for src, pdf, name in VER_PDFS:
        s, p = ROOT / src, ROOT / pdf
        chk(name + " 正本存在", s.exists())
        chk(name + " PDF 存在", p.exists())
        if not p.exists():
            continue
        chk(name + " PDF 新於正本", p.stat().st_mtime >= s.stat().st_mtime,
            "pdf=%s src=%s" % (p.stat().st_mtime, s.stat().st_mtime))
        d = pymupdf.open(p)
        n = d.page_count
        toc = d.get_toc()
        chk(name + " 頁數 > 0", n > 0, str(n))
        chk(name + " 書籤 > 20", len(toc) > 20, str(len(toc)))
        probe = min(n, 30)
        chars = sum(len(d[i].get_text()) for i in range(probe))
        chk(name + " 文字層充實", chars > 5000, "前 %d 頁 %d 字" % (probe, chars))
        pn = [t[2] for t in toc]
        chk(name + " 書籤頁碼單調", all(pn[i] <= pn[i + 1] for i in range(len(pn) - 1)))
        d.close()
        print("PDF %-8s %4d 頁／%4d 書籤／%6d 字（前 %d 頁）" % (name, n, len(toc), chars, probe))

    for rel, name in VER_EPUBS:
        p = ROOT / rel
        chk(name + " EPUB 存在", p.exists())
        if not p.exists():
            continue
        src = next((ROOT / s for s, _pdf, n in VER_PDFS
                    if n == name or n.startswith(name + "·")), None)
        if src is None:
            src = next((ROOT / s for s, _pdf, n in VER_PDFS
                        if name == "隨方應行" and n == "隨方應行"), None)
        if src is not None:
            chk(name + " EPUB 新於正本", p.stat().st_mtime >= src.stat().st_mtime)
        with zipfile.ZipFile(p) as z:
            names = z.namelist()
            chk(name + " mimetype 為首", names[0] == "mimetype", names[0] if names else "空")
            chk(name + " mimetype 未壓縮", z.getinfo("mimetype").compress_type == zipfile.ZIP_STORED)
            chk(name + " mimetype 內容", z.read("mimetype") == b"application/epub+zip")
            chk(name + " container.xml", "META-INF/container.xml" in names)
            opfs = [x for x in names if x.endswith(".opf")]
            chk(name + " OPF 存在", len(opfs) == 1, str(opfs))
            if opfs:
                opf = z.read(opfs[0]).decode("utf-8")
                chk(name + " lang=zh-Hant", "zh-Hant" in opf)
            xh = [x for x in names if x.endswith(".xhtml")]
            chk(name + " XHTML 存在", len(xh) > 1, str(len(xh)))
            bad = []
            for x in xh:
                try:
                    ET.fromstring(z.read(x))
                except Exception as e:
                    bad.append("%s:%s" % (x, str(e)[:60]))
            chk(name + " XHTML well-formed", not bad, "；".join(bad[:3]))
            imgs = [x for x in names if re.search(r"\.(png|jpe?g)$", x, re.I)]
            chk(name + " 封面圖存在", bool(imgs), str(imgs[:2]))
        print("EPUB %-8s %7d B／%3d XHTML／%d 圖" % (name, p.stat().st_size, len(xh), len(imgs)))

    print("OK %d FAIL %d" % (ok, len(fail)))
    for f in fail:
        print("FAIL", f)
    if fail:
        raise SystemExit(1)


# ══════════════════════════════════════════════════════════════════
# 6. parity：合訂奇偶精確驗證（專封面全文嚴格全等）
# ══════════════════════════════════════════════════════════════════
PARITY_COMBOS = [
    ("無事的法度_影印合訂_上冊_防非衛性＋起心動念.pdf", ["卷一_", "卷二_"]),
    ("無事的法度_影印合訂_下冊_如法推尋＋隨方應行＋轉譯與爭議.pdf",
     ["卷三_", "卷四_", "轉譯與爭議_"]),
]


def step_parity():
    def norm(s):
        return "".join(s.split())

    all_pass = True
    for combo, prefixes in PARITY_COMBOS:
        cp = PDF / combo
        d = pm.open(str(cp))
        pages = [norm(d[i].get_text()) for i in range(d.page_count)]
        print("=" * 72)
        print("合訂：%s｜%d 頁" % (combo, d.page_count))
        lands = []
        for pref in prefixes:
            src = pm.open(str(byprefix(pref)))
            sig = norm(src[0].get_text())
            src_n = src.page_count
            src.close()
            hits = [i + 1 for i, t in enumerate(pages) if t == sig]
            assert len(hits) == 1, "%s 專封面命中 %d 次（應為 1）" % (pref, hits)
            p = hits[0]
            lands.append(p)
            blank_next = (p < d.page_count and pages[p] == "")
            print("  %-10s 專封面 P.%-4d（%s）｜後接空白頁：%s｜原冊 %d 頁"
                  % (pref, p, "偶 ✓" if p % 2 == 0 else "奇 ✗",
                     "是 ✓" if blank_next else "否 ✗", src_n))
            if p % 2 != 0 or not blank_next:
                all_pass = False
        parity = {i % 2 for i in lands}
        ok = (len(parity) == 1 and parity == {0})
        print("  分冊封面頁 %s｜奇偶一致（全偶）：%s" % (lands, "PASS" if ok else "FAIL"))
        if not ok:
            all_pass = False
        toc = d.get_toc()
        print("  書籤 %d 條｜首條：%s｜末條：%s" % (len(toc), toc[0][1], toc[-1][1]))
        d.close()
    print("=" * 72)
    print("=== 合訂跨頁奇偶一致：%s ===" % ("ALL PASS" if all_pass else "FAIL"))
    if not all_pass:
        raise SystemExit(1)


STEPS = [
    ("sync", step_sync),
    ("pdf", step_pdf),
    ("epub", step_epub),
    ("combined", step_combined),
    ("verify", step_verify),
    ("parity", step_parity),
]


def main():
    args = sys.argv[1:]
    if not args:
        chosen = [k for k, _ in STEPS]
    else:
        known = {k for k, _ in STEPS}
        chosen = []
        for a in args:
            if a not in known:
                raise SystemExit("未知步驟：%s（可用：%s）" % (a, ", ".join(sorted(known))))
            if a not in chosen:
                chosen.append(a)
        chosen = [k for k, _ in STEPS if k in chosen]  # 固定依賴順序
    for k, fn in STEPS:
        if k in chosen:
            print("\n########## STEP %s ##########" % k, flush=True)
            fn()
    print("\nALL STEPS DONE:", ", ".join(chosen), flush=True)


if __name__ == "__main__":
    main()
