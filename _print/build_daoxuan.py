# -*- coding: utf-8 -*-
"""《轉譯與爭議：道宣〈南山三大部〉與漢傳律學千年考辯》單冊列印管線。

沿用 _print/build38.py 之同一法源（pandoc → 無頭 Chromium → 點線目錄 → 內嵌大綱），
只替換來源、書訊、封面，並停用 ver38 專屬的前處理（該等函式對本稿一律不作用）。

用法：python -X utf8 _print/build_daoxuan.py [print|screen]
產出：_print/轉譯與爭議_..._影印版.pdf ｜ ..._螢幕版.pdf
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PDFDIR = os.path.join(os.path.dirname(HERE), "PDF")
INTER = os.path.join(HERE, "PDF")
os.makedirs(INTER, exist_ok=True)
os.makedirs(PDFDIR, exist_ok=True)
_ARGS = [a.lower() for a in sys.argv[1:]]
SCREEN = any(w in a for a in _ARGS for w in ("screen", "螢幕", "屏幕"))
# 第437波：交付規格「影印版＝精簡（刪附錄）、螢幕版＝完整」；精簡綁定 print，
# 完整影印版不再出。_TAGL 維持「影印版／螢幕版」，不見「精簡」字樣。
SLIM = not SCREEN

# build38 於匯入時解析 argv，先餽之以本式
sys.argv = ["build38", "full"] + (["screen"] if SCREEN else ["print"])
import build38 as b38                                    # noqa: E402
sys.argv = [os.path.join(HERE, "build_daoxuan.py")] + _ARGS

TAGL = "螢幕版" if SCREEN else "影印版"
TAG = "_screen" if SCREEN else ""
STEM = "轉譯與爭議_道宣南山三大部與漢傳律學千年考辯_" + TAGL
b38.SUFFIX = "_道宣"
b38.TAG = TAG
b38.SRC = os.path.join(HERE, "daoxuan_書稿.txt")
b38.MD = os.path.join(HERE, "daoxuan_列印版%s.md" % TAG)
b38.HTML = os.path.join(HERE, "daoxuan_列印版%s.html" % TAG)
b38.FINAL = os.path.join(HERE, "final_daoxuan%s.html" % TAG)
b38.PDF = os.path.join(INTER, "daoxuan%s.pdf" % TAG)
b38.PDF_OUT = os.path.join(PDFDIR, STEM + ".pdf")

BOOK_TITLE = u"轉譯與爭議：道宣〈南山三大部〉與漢傳律學千年考辯"
SUBTITLE = u"從懷素、義淨、曇一、朗然到蕅益、弘一與現代考據的實證考察"
b38.BOOK_TITLE = BOOK_TITLE
b38.EDITION = u"第一版・" + TAGL
b38.SUBTITLE = SUBTITLE
b38.APPS = u""
b38.COVER = u"""<section id="print-cover" class="cov">
  <p class="cov-eyebrow">道宣《南山三大部》・漢傳律學考辯</p>
  <div class="cov-main">
    <div class="cov-sutra">律學考辯</div>
    <div class="cov-title">轉譯與爭議</div>
    <div class="cov-rule"></div>
    <p class="cov-sub">道宣〈南山三大部〉與漢傳律學千年考辯</p>
    <p class="cov-motto">律學之訛，已非一日　宣公亞聖，為懷素所嫌<br />
       夫律本自然落漠　讀疏遂至終身</p>
    <p class="cov-cap">從懷素、義淨到蕅益、弘一與現代考據</p>
  </div>
  <div class="cov-foot">
    <p class="cov-edition">__EDITION__</p>
    <p class="cov-meta">五部・十四章・四篇附錄</p>
  </div>
</section>
"""
b38.META = {
    "title": u"%s｜%s" % (BOOK_TITLE, TAGL),
    "author": u"編者",
    "subject": SUBTITLE,
    "keywords": u"道宣；南山三大部；四分律；懷素；義淨；蕅益；弘一；律學考辯",
    "creator": u"build_daoxuan 管線（沿用 build38：pandoc → 無頭 Chromium 列印）",
    "producer": u"build38",
}

# ver38 專屬前處理一律不作用於本稿
def read_source():
    """自序改掛 opening-note 錨：讓 build38 把卷首與目錄同包入 .fm（羅馬頁碼）。

    本稿無【開卷總提撕】標題，若不改掛，前兩頁仍印阿拉伯而目錄印羅馬，
    正是外路所指「分節設定失誤」。
    第437波：影印版（SLIM）自正文『附錄一』起刪至檔尾；目錄由 build38 依標題
    動態生成，刪正文即同步，不另削目錄項。
    """
    lines = open(b38.SRC, encoding="utf-8").read().split("\n")
    if SLIM:
        import re as _re
        ap = next((i for i, l in enumerate(lines)
                   if _re.match(r"^#{1,6}\s*附錄[一二三四五六七八九十]", l)), None)
        if ap is None:
            raise SystemExit(u"精簡本：找不到正文附錄起始——不敢截")
        while ap > 0 and not lines[ap - 1].strip():
            ap -= 1
        print(u"精簡本：削正文附錄 %d 行（自 L%d 起）" % (len(lines) - ap, ap + 1))
        lines = lines[:ap]
    for i, line in enumerate(lines):
        if line.startswith(u"## 【自序】"):
            lines[i] = (u'<h2 id="opening-note">【自序】'
                        + line[len(u"## 【自序】"):] + u'</h2>')
            break
    return lines


b38.read_source = read_source

# 自序／凡例一并入目：build38 预设自第一章起列，本册卷首两题须补回。
_orig_prepare_toc_entries = b38.prepare_toc_entries


def prepare_toc_entries(hs):
    first = u"第一部　轉譯工程的建構：道宣與《南山三大部》"
    front = [
        (2, u"【自序】從「神聖追尊」回到「歷史現場」",
         (2, u"【自序】從「神聖追尊」回到「歷史現場」", 1)),
        (2, u"【凡例】", (2, u"【凡例】", 1)),
        # 第一部正文標題在第一章之前，build38 預設起列點會跳過它，須補回。
        (1, first, (1, first, 1)),
    ]
    return front + _orig_prepare_toc_entries(hs)


b38.prepare_toc_entries = prepare_toc_entries

# 第一部標題亦見於卷首目錄，掃頁 httprobe 可能誤落 iv–viii；限定只取正文頁。
_orig_scan_pages = b38.scan_pages


def scan_pages(entries):
    pages, n = _orig_scan_pages(entries)
    key = (1, u"第一部　轉譯工程的建構：道宣與《南山三大部》", 1)
    if key in pages and pages[key] < 9:
        import pymupdf
        import re as _re
        doc = pymupdf.open(b38.PDF)
        probe = u"第一部轉譯工程的建構"
        hit = next((i + 1 for i in range(8, doc.page_count)
                    if probe in _re.sub(r"\s+", "", doc[i].get_text())), None)
        doc.close()
        if hit:
            pages[key] = hit
    return pages, n


b38.scan_pages = scan_pages
b38.drop_blocks = lambda lines, hs: lines
b38.drop_appendices = lambda lines, hs: lines
b38.strip_ch6_yuandian = lambda lines, hs: lines
b38.apply_slim_markers = lambda lines: lines
b38.apply_slim_cuts = lambda lines, hs: lines

# 目錄長條折行保級（不縮字）——沿用雙子星之同一法則
TOC_BRK = u"：、（，；—|"
TOC_NB = u"（『「《〈〔【"
TOC_TAIL_DOT = 3
TOC_MAX_LINES = 3
_toc_line_orig = b38.toc_line
TOC_SPLIT = []


def toc_line_split(lvl, title, page):
    label = b38.TOC_LABEL.get(lvl, u"　　　　")
    base = b38.TOC_BASE_SIZE.get(lvl, 12.0)
    bold = (lvl == 1)
    size = base * b38.PDF_PT_SCALE
    room = b38.toc_room(lvl)
    dot_w = b38.TOC_DOT_EM * b38.TOC_LINE_SIZE * b38.PDF_PT_SCALE
    pg = str(page) if page else ""
    tail = b38._wpt(pg + " ", b38.TOC_LINE_SIZE * b38.PDF_PT_SCALE) if pg else 0.0
    budget = room - tail - TOC_TAIL_DOT * dot_w

    def w(s):
        return b38._wpt(label + s, size, bold)

    def pack(t, left):
        # 第 146 波：禁單字孤懸——每段至少二字，否則退回原尺（縮字）也不留孤字。
        if len(t) < 2:
            return None
        if w(t) <= budget:
            return [t]
        if left == 1:
            return None
        for i in [k for k, c in enumerate(t)
                  if c in TOC_BRK and c not in TOC_NB and 1 <= k < len(t) - 2][::-1]:
            if w(t[:i + 1]) <= room:
                r = pack(t[i + 1:], left - 1)
                if r:
                    return [t[:i + 1]] + r
        return None

    parts = None
    if pg and w(title) > budget:
        parts = pack(title, TOC_MAX_LINES)
        if parts and len(parts) == 1:
            parts = None
    if not parts:
        return _toc_line_orig(lvl, title, page)
    TOC_SPLIT.append(title)
    cls = "toc-line toc-l%d" % lvl
    out = ['<p class="%s toc-cont"><span class="t">%s</span></p>' % (cls, (label + x).replace("&", "&amp;"))
           for x in parts[:-1]]
    last = parts[-1]
    dots = max(TOC_TAIL_DOT, int((room - w(last) - tail) / dot_w))
    out.append('<p class="%s"><span class="t">%s</span><span class="d">%s </span>'
               '<span class="pg">%s</span></p>'
               % (cls, (label + last).replace("&", "&amp;"), "." * dots, pg))
    return "\n".join(out)


b38.toc_line = toc_line_split

# 續行懸掛縮排：折行後第二行起向內縮，免長題折行後逐行貼左。
b38.PRINT_CSS += (
    "\n/* 第 146 波：目錄續行懸掛縮排 */\n"
    ".toc-cont.toc-l1{padding-left:1.2em;}\n"
    ".toc-cont.toc-l2{padding-left:2.7em;}\n"
    ".toc-cont.toc-l3{padding-left:4.2em;}\n"
    "\n/* 比照雙子星：內文 13.2→14pt，標題階梯同步上移；只在本冊覆寫，"
    "不改 build38 之共用基准。掃頁之字級門檻本冊沿用 build38 舊法（無 HEAD_MIN_PT）。*/\n"
    "html { font-size: 14pt; }\n"
    "h3 { font-size: 16.2pt; }\n"
    "h4 { font-size: 15.4pt; }\n"
    "h5, h6 { font-size: 14.8pt; }\n"
    "h1 + p { font-size: 14pt; }\n"
    "table { font-size: 12.8pt; }\n"
    "pre { font-size: 12.2pt; }\n"
)


def main():
    b38.main()
    print(u"交付：%s" % os.path.basename(b38.PDF_OUT))


if __name__ == "__main__":
    main()
