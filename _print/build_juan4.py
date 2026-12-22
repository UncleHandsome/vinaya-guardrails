# -*- coding: utf-8 -*-
"""卷四《隨方應行》PDF 產器（最小管線：正本 → pandoc → 無頭瀏覽器 → 書籤）。

用法： python -X utf8 _print/build_juan4.py print|screen
  print ：影印版——鏡像邊距，章（H2）奇數頁起排
  screen：螢幕版——對稱邊距，章仍起新頁但不留裝訂空白

正本一字不動：只讀 .txt，純 CRLF 先轉 LF 再交 pandoc。中介檔在 _print/_juan4/，
交付檔在 PDF/，兩者俱可重建、俱不入庫。
"""
import glob
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "原稿" / "卷四_隨方應行：現代戒律持守與當代道場治理.txt"
TMP = ROOT / "_print" / "_juan4"
PDFDIR = ROOT / "PDF"

ARGS = [a.lower() for a in sys.argv[1:]]
LAYOUT = next((a for a in ARGS if a in ("print", "screen", "影印", "螢幕", "屏幕")), "print")
if LAYOUT in ("影印",):
    LAYOUT = "print"
elif LAYOUT in ("螢幕", "屏幕"):
    LAYOUT = "screen"
SCREEN = LAYOUT == "screen"
# 第437波：交付規格「影印版＝精簡（刪附錄）、螢幕版＝完整」；精簡綁定 print，
# 完整影印版不再出。檔名固定「影印版／螢幕版」，不見「精簡」字樣。
SLIM = not SCREEN
STEM = ("卷四_隨方應行_現代戒律持守與當代道場治理_" +
        ("螢幕版" if SCREEN else "影印版"))

MD = TMP / ("juan4_%s.md" % LAYOUT)
HTML = TMP / ("juan4_%s.html" % LAYOUT)
PDF = TMP / ("juan4_%s.pdf" % LAYOUT)
OUT = PDFDIR / (STEM + ".pdf")

CSS = """@page { size: A4; margin: 18mm 10mm 18mm 10mm; }
@page :left  { margin: 18mm 18mm 18mm 10mm; }
@page :right { margin: 18mm 10mm 18mm 18mm; }
html { font-family: "Microsoft JhengHei", "Noto Sans TC", serif; font-size: 13.2pt; }
body { line-height: 1.30; color: #111; margin: 0; }
h1 { break-before: page; font-size: 22pt; line-height: 1.35; margin: .7em 0 .45em; }
h2 { break-before: page; font-size: 17.5pt; line-height: 1.4; margin: .6em 0 .35em; }
h3 { font-size: 14.5pt; line-height: 1.4; margin: .5em 0 .3em; }
h4, h5, h6 { font-size: 13.4pt; margin: .4em 0 .25em; }
p { margin: .22em 0; orphans: 2; widows: 2; }
blockquote { margin: .3em 0; padding: .25em .6em; border-left: 2px solid #bbb; }
ul, ol { margin: .16em 0 .16em 1.4em; }
li { margin: .05em 0; }
table { font-size: 11.8pt; line-height: 1.25; border-collapse: collapse;
        width: 100%; margin: .3em 0; }
th, td { border: 1px solid #999; padding: .2em .35em; vertical-align: top; }
th { background: #f2f2f2; }
pre { white-space: pre-wrap; word-break: break-word; font-size: 10pt;
      line-height: 1.3; margin: .3em 0; padding: .3em .5em; background: #fafafa; }
code { font-family: Consolas, monospace; }
hr { margin: .6em 0; }
"""

SCREEN_CSS = """
/* 螢幕版覆寫：對稱邊距；章仍起新頁，唯無裝訂空白 */
@page { margin: 12mm 14mm 16mm 14mm; }
@page :left  { margin: 12mm 14mm 16mm 14mm; }
@page :right { margin: 12mm 14mm 16mm 14mm; }
"""


def find_pandoc():
    p = shutil.which("pandoc")
    if p:
        return p
    pats = [
        os.path.join(os.path.expandvars(r"%LOCALAPPDATA%"), "Microsoft", "WinGet",
                     "Packages", "JohnMacFarlane.Pandoc*", "pandoc-*", "pandoc.exe"),
        os.path.join(os.path.expandvars(r"%LOCALAPPDATA%"), "Pandoc", "pandoc.exe"),
        r"C:\Program Files\Pandoc\pandoc.exe",
    ]
    for pat in pats:
        for hit in sorted(glob.glob(pat), reverse=True):
            if os.path.isfile(hit):
                return hit
    raise SystemExit("找不到 pandoc")


def find_browser():
    for p in (r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
              r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
              r"C:\Program Files\Google\Chrome\Application\chrome.exe",
              r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe"):
        if os.path.isfile(p):
            return p
    raise SystemExit("找不到 Edge 或 Chrome")


def strip_md(s):
    s = re.sub(r"\*\*(.+?)\*\*", r"\1", s)
    s = re.sub(r"`([^`]*)`", r"\1", s)
    return re.sub(r"[*`<>]", "", s).strip()


def read_source():
    raw = SRC.read_bytes()
    assert raw.count(b"\n") == raw.count(b"\r\n") == raw.count(b"\r"), "正本非純 CRLF"
    s = raw.decode("utf-8")
    lines = s.split("\r\n")
    if SLIM:
        # 第437波：影印版（精簡）自正文『附錄一』起刪至檔尾（含其後之編校後記）。
        ap = next((i for i, l in enumerate(lines)
                   if re.match(r"^#{1,6}\s*附錄[一二三四五六七八九十]", l)), None)
        if ap is None:
            raise SystemExit("精簡本：找不到正文附錄起始——不敢截")
        while ap > 0 and not lines[ap - 1].strip():
            ap -= 1
        print("精簡本：削正文附錄 %d 行（自 L%d 起）" % (len(lines) - ap, ap + 1))
        lines = lines[:ap]
        # 手寫目錄塊：自『* **【附錄】**』分組起至其後 H1（開卷總綱）前整段削，
        # 與正文所截範圍一致（連『* 【編校後記】』一併削），不留孤立子條目。
        ds = next((i for i, l in enumerate(lines)
                   if l.lstrip().startswith("* **【附錄】**")), None)
        if ds is not None:
            de = next((i for i in range(ds + 1, len(lines))
                       if re.match(r"^#\s+\S", lines[i])), len(lines))
            print("精簡本：削目錄之附錄段 %d 行" % (de - ds))
            del lines[ds:de]
    out, hs = [], []
    in_fence = False
    for ln in lines:
        if ln.lstrip().startswith("```") or ln.lstrip().startswith("~~~"):
            in_fence = not in_fence
            out.append(ln)
            continue
        if not in_fence and ln.strip() == "---":
            out.append("***")
            continue
        out.append(ln)
        if not in_fence:
            m = re.match(r"^(#{1,3})\s+(.*)$", ln)
            if m:
                hs.append((len(m.group(1)), strip_md(m.group(2))))
    assert not in_fence, "正本圍欄未閉合"
    return "\n".join(out), hs


def render_html():
    subprocess.run([find_pandoc(), str(MD), "-f", "markdown+pipe_tables+raw_html-blank_before_header",
                    "-t", "html5", "-s", "--no-highlight", "--metadata", "lang=zh-Hant",
                    "-o", str(HTML)], check=True, cwd=TMP)
    html = HTML.read_text(encoding="utf-8")
    css = CSS + (SCREEN_CSS if SCREEN else "")
    # pandoc -s 自帶一段預設 <style>；本樣式後插，後勝先，不須改正本
    html = html.replace("</head>", "<style>\n%s\n</style>\n</head>" % css, 1)
    HTML.write_text(html, encoding="utf-8")


def print_pdf():
    if PDF.exists():
        PDF.unlink()
    profile = tempfile.mkdtemp(prefix="juan4-print-")
    t0 = time.time()
    abs_html = str(HTML).replace("\\", "/")
    cmd = [find_browser(), "--headless=new", "--disable-gpu", "--no-first-run",
           "--no-default-browser-check", "--disable-extensions",
           "--user-data-dir=" + profile, "--no-pdf-header-footer",
           "--print-to-pdf=%s" % PDF, "file:///" + abs_html]
    try:
        subprocess.run(cmd, check=True, cwd=TMP, timeout=1800)
    finally:
        shutil.rmtree(profile, ignore_errors=True)
    last, same = -1, 0
    while time.time() - t0 < 300:
        try:
            sz = PDF.stat().st_size
        except OSError:
            sz = -1
        if sz > 0 and sz == last:
            same += 1
            if same >= 3:
                break
        else:
            same = 0
        last = sz
        time.sleep(0.25)
    if not PDF.exists():
        raise SystemExit("列印失敗：瀏覽器未產出 %s" % PDF)
    if PDF.stat().st_mtime < t0 - 1:
        raise SystemExit("列印時序異常：產物早於本次起印")
    print("  落盤 %s，%d B，%.1f 秒" % (PDF.name, PDF.stat().st_size, time.time() - t0))


def stamp(hs):
    import pymupdf
    doc = pymupdf.open(PDF)
    norm = lambda s: re.sub(r"\s+", "", s)
    pages = [norm(doc[i].get_text()) for i in range(doc.page_count)]
    seen, outline, miss, cursor = {}, [], [], 0
    for idx, (lvl, title) in enumerate(hs):
        if not title:
            continue
        # 「本章實踐檢核表」之類同名標題按書序逐次定位，不因去重而漏书签
        occ = seen.get((lvl, title), 0) + 1
        seen[(lvl, title)] = occ
        probe = norm(title)[:12]
        if not probe:
            continue
        hit = None
        for p in range(cursor, doc.page_count):
            if probe in pages[p]:
                hit = p
                break
        if hit is None:
            for p in range(0, doc.page_count):
                if probe in pages[p]:
                    hit = p
                    break
        if hit is None:
            miss.append(title[:20])
            continue
        cursor = hit
        outline.append([lvl, title[:70], hit + 1])
    fixed, prev = [], 0
    for lv, ti, pg in outline:
        if not fixed:
            lv = 1
        elif lv > prev + 1:
            lv = prev + 1
        fixed.append([lv, ti, pg])
        prev = lv
    if not fixed:
        raise SystemExit("書籤定位全數失敗，拒絕交付")
    doc.set_toc(fixed)
    back = doc.get_toc()
    if len(back) != len(fixed):
        raise SystemExit("書籤寫入覆核失敗：%d != %d" % (len(back), len(fixed)))
    doc.set_metadata({"title": "隨方應行：現代戒律持守與當代道場治理｜" +
                                ("螢幕版" if SCREEN else "影印版"),
                      "author": "無事的法度",
                      "subject": "卷四：現代戒律持守與當代道場治理",
                      "creator": "build_juan4（pandoc → 無頭瀏覽器 → PyMuPDF）"})
    doc.save(str(OUT), garbage=3, deflate=True)
    doc.close()
    out = pymupdf.open(OUT)
    n = out.page_count
    toc = out.get_toc()
    chars = sum(len(out[i].get_text()) for i in range(min(n, 20)))
    out.close()
    assert n > 0 and chars > 1000, "產物頁面或文字層異常"
    print("  交付 %s：%d 頁／%d 書籤／前 20 頁 %d 字｜定位失敗 %d" %
          (OUT.name, n, len(toc), chars, len(miss)))
    if miss:
        print("    未入書籤：" + "、".join(miss[:8]))


def main():
    TMP.mkdir(parents=True, exist_ok=True)
    PDFDIR.mkdir(parents=True, exist_ok=True)
    md, hs = read_source()
    MD.write_text(md, encoding="utf-8")
    print("正本 %d 標題（H1 %d／H2 %d／H3 %d）" %
          (len(hs), sum(1 for l, _ in hs if l == 1),
           sum(1 for l, _ in hs if l == 2), sum(1 for l, _ in hs if l == 3)))
    render_html()
    print("HTML 已生成：" + HTML.name)
    print_pdf()
    stamp(hs)


if __name__ == "__main__":
    main()
