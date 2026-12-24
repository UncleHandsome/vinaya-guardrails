# -*- coding: utf-8 -*-
"""《無事的法度》五冊唯一產器（第 464 波整合）。

用法：
  python -X utf8 _print/build_books.py print          # 五冊影印版（精簡・刪附錄）
  python -X utf8 _print/build_books.py screen         # 五冊螢幕版（完整）
  python -X utf8 _print/build_books.py print hulan    # 只出卷一
  python -X utf8 _print/build_books.py print pair     # 只出卷二・卷三・卷四
  python -X utf8 _print/build_books.py print pair 3   # 只出卷四
  python -X utf8 _print/build_books.py print daoxuan  # 只出單冊《轉譯與爭議》
  python -X utf8 _print/build_books.py print biece    # 只出別冊《總附錄暨跨冊檢索工具冊》

法源：共用核心 _print/build38.py（pandoc → 無頭 Chromium → 點線目錄 → 內嵌大綱）。
四支適配（卷一／卷二三四／單冊／別冊）逐字收錄於下，由子進程隔離執行，互不污染模組級鉤子。
"""
import os as _os
import subprocess as _sp
import sys as _sys

_HERE = _os.path.dirname(_os.path.abspath(__file__))
_PY = _sys.executable
_BRANCH = _os.environ.get("BOOKS_BRANCH", "")



# ══════════════════════════════════════════════════════════════════════
# 分支：hulan（原 _print/build_hulan.py，逐字收錄）
# ══════════════════════════════════════════════════════════════════════
if _BRANCH == "hulan":
    """《佛陀的護欄》列印管線——沿用 _print/build38.py 之同一法源。

    共用之處（絕不另起第二套口徑，第 173 輪『小樣不同旗標即不同書』之誡）：
      pandoc 旗標、print38.css、PRINT_CSS 全版字級覆寫、封面注入、
      retune_tables／table_keep／quote_keep／nowrap_case_ids／fit_pre_blocks／
      pali_span／scrub_ctrl 之 HTML 後處理、render_pdf 之無頭列印與落盤四防、
      stamp_pdf 之大綱增量蓋入與覆核。

    用法：python _print/build_hulan.py [print|screen]
    來源：環境變數 HULAN_SRC 指向正文檔；未給則取工作資料夾根目錄之《佛陀的護欄》（法源 hulan_path）。
    產出：_print/佛陀的護欄_…_影印版.pdf｜…_螢幕版.pdf
    """
    import os as _hp_os, sys as _hp_sys; _hp_sys.path.insert(0, _hp_os.path.dirname(_hp_os.path.dirname(_hp_os.path.abspath(__file__)))); import hulan_path as HP  # hulan-path
    import io
    import difflib
    import html as html_module                          # 圍欄標籤配對時解實字體（&gt; 之類）
    import json
    import os
    import re
    import shutil
    import sys
    import time

    HERE = os.path.dirname(os.path.abspath(__file__))
    PDFDIR = os.path.join(os.path.dirname(HERE), "PDF")
    INTER = os.path.join(HERE, "PDF")
    os.makedirs(INTER, exist_ok=True)
    os.makedirs(PDFDIR, exist_ok=True)
    _ARGS = [a.lower() for a in sys.argv[1:]]


    def _flag(*ws):
        return any(any(w in a for w in ws) for a in _ARGS)


    SCREEN = _flag("screen", "螢幕", "屏幕")
    # 第437波：交付規格改為「影印版＝精簡（刪附錄）、螢幕版＝完整」。
    # 精簡不再由獨立 slim 旗標控制，而綁定 print 模式；完整影印版不再出。
    SLIM = not SCREEN
    LAYOUT = "screen" if SCREEN else "print"

    SRC = os.environ.get("HULAN_SRC") or HP.SRC

    TAGL = "螢幕版" if SCREEN else "影印版"   # 第437波：檔名固定，精簡與否不見於名；影印＝精簡、螢幕＝完整
    SFX = "%s%s" % ("_screen" if SCREEN else "", "_slim" if SLIM else "")
    # 第 288 波：檔名副題原作「四分律戒律之行為心理學解析」，與封面書名
    # （四分律比丘與比丘尼戒的行為心理學解析）不合，且與另兩冊「主標_副標_式」
    # 之命名法不一。改以封面書名為準。
    STEM = "卷一_防非衛性_律藏的行為防禦與制度治理析論_" + TAGL
    FENCE_BLOCKS = []          # main 內填入：源檔各段圍欄之行，供印面回量
    MD = os.path.join(HERE, "hulan_列印版%s.md" % SFX)
    HTML = os.path.join(HERE, "hulan_列印版%s.html" % SFX)
    FINAL = os.path.join(HERE, "final_hulan%s.html" % SFX)
    PDF = os.path.join(INTER, "hulan%s.pdf" % SFX)
    PDF_OUT = os.path.join(PDFDIR, STEM + ".pdf")

    # ── 取 build38 之全套零件（其 argv 解析於匯入時發生，故先餽之以本式）──
    _ARGV = sys.argv
    sys.argv = ["build38", "full"] + (["screen"] if SCREEN else ["print"])
    import build38 as b38                                    # noqa: E402
    sys.argv = _ARGV

    b38.MD, b38.HTML, b38.FINAL, b38.PDF = MD, HTML, FINAL, PDF
    # 目錄頁碼之暖起點快檔：本冊精簡版須與 ver38 之「精簡本」及各式分開，否則拿錯暖起點、目錄頁碼全亂
    b38.SUFFIX = "_護欄精簡" if SLIM else b38.SUFFIX

    BOOK_TITLE = "防非衛性"
    EDITION = "第一版·" + TAGL


    def _cn(n):
        d = u"零一二三四五六七八九"
        if n >= 100:
            s = d[n // 100] + u"百"
            r = n % 100
            if not r:
                return s
            if r < 10:
                return s + u"零" + d[r]
            s += d[r // 10] + u"十"
            return s + (d[r % 10] if r % 10 else u"")
        if n >= 10:
            return (u"" if n // 10 == 1 else d[n // 10]) + u"十" + (d[n % 10] if n % 10 else u"")
        return d[n]


    # 封面計數自正文取，手打之數必落後於正文
    _SRC_L = io.open(SRC, encoding="utf-8", newline="").read().split("\r\n")
    # 第 223 輪：新稿章題 H1/H2 混用、案例 H3–H5 混用；舊式只認 H1 章／H4 案例，
    # 封面遂誤印「十四章・五十六則」（實為二十一章・一百二十九則）。改認各級。
    N_CHAP = sum(1 for x in _SRC_L if re.match(u"^#{1,2} 第[一二三四五六七八九十]+章", x))
    N_CASE = sum(1 for x in _SRC_L if re.match(u"^#{3,5} 案例[一二三四五六七八九十百]+[：:]", x))
    APPS = u"五大部·%s章·%s則戒相與犍度之現場解剖" % (_cn(N_CHAP), _cn(N_CASE))
    COVER = """<section id="print-cover" class="cov">
      <p class="cov-eyebrow" style="margin:0 0 2.4mm;">《無事的法度》·卷一·遮護卷·要旨『護』</p>
      <p class="cov-eyebrow">大正藏第一四二八號·四分律</p>
      <div class="cov-main">
        <div class="cov-sutra">防非衛性</div>
        <div class="cov-title">律藏的行為防禦與制度治理析論</div>
        <div class="cov-rule"></div>
        <p class="cov-sub">以遮衛性——解碼律藏的行為防禦工程</p>
        <p class="cov-motto">小戒不是鎖鏈　小戒是安全氣囊<br />
           佛陀不與人性賭博　只預先修築護欄</p>
      </div>
      <div class="cov-foot">
        <p class="cov-edition">__EDITION__</p>
        <p class="cov-meta">原典：漢譯《四分律》六十卷</p>
      </div>
    </section>
    """
    b38.COVER, b38.EDITION, b38.APPS = COVER, EDITION, APPS
    # 部題不另佔一頁：舊法 `.part-open{break-after:page}` 使部題獨頁，全冊遂有 5 頁近全空
    # （實測每頁尾白 727pt）。今改令部題與其下首章同頁——部題作部Banner（去底線、不留邊距），
    # 首章之 h1 以 break-before:avoid 提回同頁（選擇器 specificity 勝過通則 h1{break-before:page}）。
    b38.PRINT_CSS = b38.PRINT_CSS + (
        "\n.part-open { break-before: page; break-after: avoid; border-bottom: none; margin-bottom: 0; padding-bottom: 0; }\n"
        ".part-open + h1 { break-before: avoid; }\n"
        # 第 212 輪：print38.css 之 `h1 + p{text-align:center;font-size:12.8pt;color:#444}`
        # 原為附錄扉頁副題而設，新稿無附錄後卻套到每個章題後第一段——自序首段遂成灰細置中，
        # 與同頁其餘正文（13.2pt 黑色兩端對齊）截然二致。全科覆寫為正文式樣；附錄封面
        # `.apxcover p`（0,2,1） specificity 較高，不受影響。
        "\nh1 + p { text-align: justify; font-size: 14pt; color: #111; margin: .1em 0 .9em; }\n"
        # 內文放大至 14pt 後，build38 之 h4（14.0pt）與內文同級，標題定位器無以分，
        # 遂有 256 條 H4 退全頁警告。提至 14.6pt 與內文拉開（仍小於 h3 18.2pt）。
        "\nh4 { font-size: 14.6pt; }\n"
        # 第 212 輪：封面之後的前置內容（題詞、自序、導讀、凡例）一路連續排到目錄前，
        # 不再一題一頁——舊況第 2、3 頁各只三數行，尾白逾 700pt。卷首扉頁仍居 p2 首（封面
        # break-after:page 已保證），故不掛 fm-flow；目錄 H1 仍另起新頁，正文界線不變。
        "\nh1.fm-flow { break-before: avoid; margin-top: .7em; }\n"
        # 凡例之 numbered item 首段只是一個粗體小題，若恰落頁末即成孤行（第 212 輪 p3/p4）。
        "\nli > p:first-child { break-after: avoid; }\n"
        # 439c（外路 C09）：引塊框頭（如【五部多棱鏡・四藥】）與其後一行導言若恰落頁底即跨頁，
        # 框頭孤懸。與 li 首段同型，令框頭與緊隨導言同頁；框頭只一行、導言一二行，綁定極小，
        # 不致推擠成空白頁；長列表仍可自然跨頁（各 li 自有 first-child 保護）。
        "\nblockquote > p:first-child { break-after: avoid; }\n"
        # 第 213 輪：新稿章題 H1/H2 混用，H1 有 `h1{break-before:page}` 而 H2 無，
        # 遂有六章題落前頁尾（第二章在 p30 末）。舊版排版為「部題與該部首章同頁，
        # 其後每章單獨起新頁」，今補 H2 章題之分頁並守部後首章例外。
        "\nh2.chap-page { break-before: page; }\n"
        "\nh1.part-open + h2.chap-page { break-before: avoid; }\n"
        # 圍欄內之東亞寬字放大 10%，使 CJK 步進恰為框線／數字之兩倍（格寬模型見 pre_wide_span）；
        # line-height:1 俾行框仍由窄字決定，圖不因此長高。
        "\npre .pw { font-size: 1.1em; line-height: 1; }\n"
        # 第 326 輪：框線流程圖改 SVG；保留 <pre> 外殼供既有的 pre_tag_map／尺配對，
        # 只把內容換成等比縮放之 SVG。整行 <text>＋textLength 使 PDF 文字層逐行不變。
        "\npre.svgfig { white-space: normal; }\n"
        "\npre.svgfig svg { display: block; width: 100%; height: auto; }\n"
        # 第二病之終（第 57 輪探針 _work/hlpfprobe57.py 實測）：『→↑↓▼』於基準字級下之 natural advance
        # 恰為 0.55em＝一格（與空格・框線同寬），故不需再降字級。舊令 `.pf{.55em}` 出之，字形縮半、
        # advance 亦縮至 0.55 格——圖內凡含此字者其右諸欄左移半格有奇，全冊更因此生細字 89 枚。
        # 是故今不包 span（見 pre_wide_span 之 PF），此條 CSS 亦除。
        # 目錄頁碼（第 56 輪）：條目改列身內 flex 三事——標題可折行、點線填其餘、頁碼靠右界；
        # `.tp` 之級・距・底線一依 print38.css 之 h3，免部題改形後全冊行數無端漂移。
        "\n.tp { font-size: 14.0pt; font-weight: 700; margin: .6em 0 .32em;"
        " padding-bottom: .15em; border-bottom: 1px solid #b9b9b9;"
        " page-break-after: avoid; text-align: left; }\n"
        "\n.ti { display: flex; align-items: baseline; break-inside: avoid; }\n"
        "\n.ti .tx { flex: 0 1 auto; min-width: 4em; }\n"
        "\n.ti .ld { flex: 1 1 .6em; align-self: flex-end; margin: 0 .35em .28em;"
        " border-bottom: 1px dotted #a2a2a2; min-width: .9em; }\n"
        "\n.ti .tn { flex: 0 0 auto; font-weight: 400; color: #333;"
        " font-variant-numeric: tabular-nums; }\n"
        "\n.tp .ti .tx { font-weight: 700; }\n"
        # 附錄扉頁（第 78 輪・外路第廿八報之裝幀案）：附錄之 H1 本即目錄條與書籤之靶，今不再於其下
        # 直排導言長段——把該 H1 升為整頁之封面（大字・居中・去底線・下沉至版心上緣之下一停），
        # 其下副題兩行（號數由產生器自算，非手打），`break-after: page` 令導言另起一頁。
        # 情感之尾聲與工具之歷條遂有緩衝，且頁數唯增一，不動正文之排。
        # 類名不用 build38 之 `appendix-start`：彼只認『附錄』後接拉丁字母之 id（附錄A～H），
        # 此冊之題不中（實測 CSS 全不生效），故由 `mark_appendix()` 自標 `.apx-open`。
        "\nh1.apx-open { font-size: 27.0pt; letter-spacing: .1em; text-indent: .1em;"
        " border-bottom: none; padding-top: 34mm; margin-bottom: .9em; }\n"
        "\n.apxcover { break-after: page; text-align: center; margin: 0; }\n"
        # 319：書末跨章索引自成一扉頁，不接在附錄三正文尾（verify 乙須居頁首）
        "\nh1.apx-open.idx-end { break-before: page; }\n"
        "\nh1.apx-open.colophon-end { break-before: page; }\n"
        "\n.tixing { break-before: page; min-height: 232mm; display: flex; flex-direction: column; justify-content: center; text-align: center; letter-spacing: .1em; }\n"
        "\n.tixing p { text-align: center; margin: .35em 0; }\n"
        "\n.tixing::before, .tixing::after { content: ""; display: block; width: 42mm; border-top: 1px solid #999; margin: 0 auto; }\n"
        "\nthead { break-after: avoid; }\n"
        "\ntbody tr:last-child { break-after: avoid; }\n"
        # 極高小表微縮（第 214 輪・p243 空洞）：四欄長文七列表高 444pt，較版心餘白多 17pt 即整表下推。
        # 縮字 4.8%、行距 3.3%，表高約減 8%，整表留於本頁；不切表，免次頁只剩一列之表孤行。
        "\ntable.keep.compact { font-size: 9.8pt; line-height: 1.18; }\n"
        "\n.apxcover p { margin: 0; text-align: center; }\n"
        "\n.apxcover .arule { width: 16mm; border-top: 1.2px solid #555; margin: 0 auto 7mm; }\n"
        "\n.apxcover .ac2 { font-size: 13.2pt; color: #111; line-height: 1.9; }\n"
        "\n.apxcover .ac3 { font-size: 11.6pt; color: #555; line-height: 1.9; margin-top: 2.2mm; }\n"
        # 書名雙軌（第 89 輪・終審 B1）：卷首扉頁主標題之下加一行細字，明「書名」與「義理主題」之從屬。
        # 選擇器用 p.alias（0,1,1）不用 .alias，蓋 build38 有 `h1 + p{margin:0 0 .9em}`（0,0,2）在後；
        # 唯先於該條者以權重勝之，否則此行之距被拉成 .9em，副題反被推開。
        # 書名細字改用 pandoc 之圍籬 div（原始 <p> 之收尾標籤含半形斜線，`punctchk` 判為散文斜線）；
        # 類名掛 div，樣式落其內之 p。
        "\n.alias { text-align: center; }\n"
        "\n.alias p { font-size: 10.8pt; color: #666; margin: -.1em 0 .3em; letter-spacing: .02em; }\n"
        # 附錄終筆（第 89 輪・終審 A3）：末條之下居中一行小字，收束兩部歷條。字級 10.8pt 不入正文字級鏈。
        "\np.apx-end { text-align: center; color: #6a6a6a; font-size: 10.8pt;"
        " margin: 1.6em 0 .2em; letter-spacing: .08em; }\n"
        # 段距微縮（第 89 輪・終審 A1「前一頁段距微縮 2–3pt」之落地）：正文 13.2pt 下 .2em→.1em
        # ＝每段省 2.64pt，恰在裁決所定之 2–3pt 內。li／blockquote 不動：一動則清單與引塊之距失衡。
        "\np { margin: .1em 0; }\n"
        # 內文字體 14pt（兩式共用）：build38 之根字級 13.2pt 覆寫於此（後勝先）。
        # 凡未自設 font-size 之內文元素（p／li／一般段落）俱承此級；標題、表格、圍欄、
        # 目錄等另有明定字級者不受影響。14pt 較舊 13.2pt 為大，內文放大約 6%。
        "\nhtml { font-size: 14pt; }\n"
    )

    META = {
        "title": "《無事的法度》·%s｜律藏的行為防禦與制度治理析論｜%s" % (BOOK_TITLE, EDITION),
        "author": "編者",
        "subject": "以遮衛性——解碼律藏的行為防禦工程",
        "keywords": "四分律；毘奈耶；波羅夷；僧殘；捨墮；單提；眾學法；七滅諍；"
                    "行為心理學；大正藏 No.1428",
        "creator": "build_hulan 管線（沿用 build38 之法源：pandoc → 無頭 Chromium 列印）",
        "producer": "build_hulan",
    }

    # 目錄頁碼之注入點：舊稿錨在「# 第一章 …」，新稿（第 210 輪）改為
    # 「## 第一章 …」且部題提至 H1，故改為依結構動態定位——先取第一章標題
    # （不問 H1/H2），無則退取第一部部題；仍無方硬退，不靜默。
    TOC_ANCHOR = None


    def find_toc_anchor(lines):
        for pre in ("# 第一章 ", "## 第一章 "):
            hit = next((l for l in lines if l.startswith(pre)), None)
            if hit is not None:
                return hit
        return next((l for l in lines if l.startswith("# 【第一部")), None)
    FENCE = "```"
    PDF_SVG = os.environ.get("PDF_SVG", "0") == "1"   # 第 326 輪 SVG 化已停用：spacingAndGlyphs 逐行拉伸會錯開框線樹狀符號、寬圖被壓到 6.x pt；退回舊 pre（PDF_SVG=1 可強開）

    # ── 目錄頁碼（第 56 輪）────────────────────────────────────────────────────
    # 作者手寫之【全書詳細目錄】字句與層級一動不得，管線唯於**產物層**為每一條注入頁碼
    # （注入在中介 md，正本零改——與 ver38 之點線目錄同一『產物層治目錄』之路，唯此冊之
    # 目錄為手寫，故不改寫其文，只為它配頁）。
    # 頁碼之法源＝印面實測：正文標題逐條在已成之冊上取字級 ≥HEAD_MIN 之 span 定其物理頁
    # （目錄條目本級 12.9pt，進不了此門，故不會自指目錄頁）；目錄條目先與正文標題配對
    # （單調游標＋四級退路），配不著者退而『承上』取其最近上位之頁——無一条以算式臆造。
    # 收斂：注入頁碼會微動行寬而可能改頁數，故以『頁碼＋頁數』同穩為止（暖起點存盤）。
    # `--toc-audit` 印全表（條目↔標題↔頁↔方式）逐條親核；有條目全無落點即硬退，不靜默。
    TOC_TITLE = u"# 【全書詳細目錄】"
    HEAD_MIN = 13.2                  # 印面標題級下限（H5 實測 13.39／目錄條目 12.9）
    # 內文主體字級（14pt 實測 13.99）與 H5（13.39）僅差 0.6pt，純門檻無以分；以精確帶排除之。
    BODY_SIZES = (13.99,)             # 內文主體 span 字級；big_pages 收標題時排除此帶
    BODY_BAND = 0.15
    TOC_CACHE = os.path.join(HERE, "_hulantoc%s.json" % SFX)
    TOC_VER = u"v1"
    CROWN_CUT = u"："


    def norm_txt(s):
        """條目與標題之共用法正規形：去粗體／反引號、削尾部括註、摺去所有空白。"""
        s = re.sub(r"[*`]", u"", s)
        s = re.sub(u"（[^（）]*）$", u"", s)
        return re.sub(r"\s+", u"", s).strip()


    def ckey(lvl, nm, occ):
        return u"%d|%s|%d" % (lvl, nm, occ)


    def toc_bounds(lines):
        """目錄區塊之md行範圍 [起, 迄)：起於『# 【全書詳細目錄】』，迄於其後第一個 H1。"""
        a = next((n for n, l in enumerate(lines) if l.startswith(TOC_TITLE)), None)
        if a is None:
            raise SystemExit(u"目錄定位失敗：中介檔無『%s』" % TOC_TITLE)
        b = next((n for n in range(a + 1, len(lines)) if re.match(r"^# ", lines[n])), None)
        if b is None:
            raise SystemExit(u"目錄迄點定位失敗：『%s』之後俱無 H1" % TOC_TITLE[:8])
        return a, b


    def toc_items(lines):
        """目錄之條目行 → [(md行, 層, 顯示文字, 正規, 同名序)]。
        層 0＝部題（源作 `### **【…】**`）、1＝章、2＝節、3＝目；層由縮排自算，不靠名單。"""
        a, b = toc_bounds(lines)
        out, seen = [], {}
        for n in range(a + 1, b):
            l = lines[n]
            m = re.match(u"^### \\*\\*(.+?)\\*\\*$", l)
            if m:
                lvl, disp = 0, m.group(1)
            else:
                m = re.match(r"^(\s*)([*+-])\s+(.*)$", l)
                if not m:
                    continue
                lvl, disp = 1 + len(m.group(1)) // 2, m.group(3)
            nm = norm_txt(disp)
            if not nm:
                continue
            occ = seen.get((lvl, nm), 0) + 1
            seen[(lvl, nm)] = occ
            out.append((n, lvl, disp, nm, occ))
        return out


    def toc_headings(lines):
        """全冊正文標題（含卷首、目錄之後）→ [(md行, 級, 正規, 複合正規)]。
        卷首四題（題詞／自序／導讀指南／凡例）在目錄之前，舊法只收目錄之後者，
        遂令目錄中這四條永遠配不到靶而硬退；目錄自身之條目為 `*`／`### **…**`，
        非 `# ` 標題，故全冊掃描不會自指。仍先驗目錄界線，缺之即硬退。
        複合形＝H1＋其緊接之 H2（章題與副題分兩級而目錄合作一條，如『第一章 …？——法條主義…』）。"""
        toc_bounds(lines)
        out, inf = [], False
        for n in range(0, len(lines)):
            l = lines[n]
            if l.startswith(FENCE):
                inf = not inf
                continue
            if inf:
                continue
            m = re.match(r"^(#{1,6}) (.+)$", l)
            if m:
                out.append([n, len(m.group(1)), norm_txt(m.group(2)), None])
        for i, rec in enumerate(out):
            if rec[1] == 1 and i + 1 < len(out) and out[i + 1][1] == 2:
                rec[3] = rec[2] + out[i + 1][2]
        return out


    def _crown_in(crown, h):
        """冠（『：』之前）與標題之相含：整冠見於標題，或冠之各件（以『與、及／』切）依序見於標題。"""
        if crown and crown in h:
            return u"前冠含"
        toks = [t for t in re.split(u"與|、|及|／|/", crown) if len(t) >= 2]
        if len(toks) >= 2:
            k = 0
            for t in toks:
                p = h.find(t, k)
                if p < 0:
                    return None
                k = p + len(t)
            return u"冠件序含"
        return None


    def pair_items(items, ths):
        """目錄條目 ↔ 正文標題：單調游標（書序）→ 直中、起首相含、前冠相含、近似；
        四級俱不中則准『全局直中』（目錄末之書首圖譜條目，其靶實在書前）。回 [(序|None, 方式)]。"""
        res, cur = [], 0
        for _, _, _, nm, _occ in items:
            hit = how = None
            for j in range(cur, len(ths)):                     # ① 直中
                if nm == ths[j][2] or (ths[j][3] and nm == ths[j][3]):
                    hit, how = j, u"直中"
                    break
            if hit is None:
                for j in range(cur, len(ths)):                 # ② 起首相含
                    for h in (ths[j][2], ths[j][3] or u""):
                        if h and (h.startswith(nm) or (nm.startswith(h) and len(h) >= 6)):
                            hit, how = j, u"起首含"
                            break
                    if hit is not None:
                        break
            if hit is None:
                crown = nm.split(CROWN_CUT)[0]
                for j in range(cur, len(ths)):                 # ③ 前冠相含
                    for h in (ths[j][2] + (ths[j][3] or u""),):
                        got = _crown_in(crown, h)
                        if got:
                            hit, how = j, got
                            break
                    if hit is not None:
                        break
            if hit is None:
                for j in range(len(ths)):                      # ④ 全局直中（書首之靶）
                    if nm == ths[j][2] or (ths[j][3] and nm == ths[j][3]):
                        hit, how = j, u"全局直中"
                        break
            if hit is None:
                best = (0.42, None)                            # ⑤ 近似（過閾始取）
                for j in range(cur, len(ths)):
                    for h in (ths[j][2], ths[j][3] or u""):
                        if h:
                            r = difflib.SequenceMatcher(None, nm, h).ratio()
                            if r > best[0]:
                                best = (r, j)
                if best[1] is not None:
                    hit, how = best[1], u"近似%.2f" % best[0]
            res.append((hit, how or u"未配"))
            if hit is not None:
                cur = hit + 1
        return res


    def big_pages(doc):
        """逐頁取『標題級』文字（摺空白）與全頁文字：前者定標題之頁，後者為退路。"""
        import pymupdf                                   # noqa: F401  （doc 已開，此處只取 span）
        big, full = [], []
        for p in range(doc.page_count):
            buf = [s["text"] for blk in doc[p].get_text("dict")["blocks"]
                   for ln in blk.get("lines", []) for s in ln["spans"]
                   if s.get("size", 0) >= HEAD_MIN
                   and not any(abs(s.get("size", 0) - bs) < BODY_BAND for bs in BODY_SIZES)]
            big.append(re.sub(r"\s+", u"", u"".join(buf)))
            full.append(re.sub(r"\s+", u"", doc[p].get_text()))
        return big, full


    def locate_headings(ths, big, full):
        """正文標題逐條定物理頁（1 起，單調向前）：先認標題級字，認不得才退全頁文字。"""
        cur, out, via_full = 0, [], 0
        for _n, _lv, nm, comp in ths:
            got, how = None, u"字級"
            for cand in range(cur, len(big)):
                if (nm[:12] and nm[:12] in big[cand]) or (comp and comp[:12] in big[cand]):
                    got = cand
                    break
            if got is None:
                for cand in range(cur, len(full)):
                    if nm[:12] and nm[:12] in full[cand]:
                        got, how = cand, u"全頁"
                        break
            if got is None:
                out.append((None, None))
                continue
            if how == u"全頁":
                via_full += 1
            cur = got
            out.append((got + 1, how))
        return out, via_full


    def toc_scan(doc, items, ths):
        """回 (頁碼 dict, 稽核表, 無落點之名單)。稽核表列〔層, 條目, 頁, 方式, 所配之標題〕。"""
        big, full = big_pages(doc)
        hp, via_full = locate_headings(ths, big, full)
        pairs = pair_items(items, ths)
        pages, rows, lost, last = {}, [], [], None
        for i, (ln, lvl, disp, nm, occ) in enumerate(items):
            j, how = pairs[i]
            pg = hp[j][0] if j is not None else None
            if pg is None and last is not None:
                pg, how = last, u"承上"            # 撮舉之目無自題：取其最近上位之頁
            if pg is None:
                lost.append(u"L%d %s" % (lvl, disp[:34]))
                rows.append((lvl, disp, None, u"無落點", u"－"))
                continue
            pages[ckey(lvl, nm, occ)] = pg
            last = pg
            rows.append((lvl, disp, pg, how, ths[j][2] if j is not None else u"（承上位）"))
        return pages, rows, lost, via_full


    def inject_toc(lines, pages):
        """於產物層把頁碼寫進目錄：清單項前行首掛 `<span class=\"tn\">`（CSS 浮右），
        部題行改 `<p class=\"tp\">`（不再是 H3，故不入大綱、不與書中真標題搶定位）。
        行數不動，唯部題之 <p> 前後補空行（pandoc 須見空行才立為 HTML 塊）。"""
        _a, b = toc_bounds(lines)
        out = list(lines)
        for ln, lvl, disp, nm, occ in toc_items(lines):
            pg = pages.get(ckey(lvl, nm, occ))
            if not pg:
                continue
            if lvl == 0:
                out[ln] = (u'<p class="tp"><span class="ti"><span class="tx">%s</span>'
                           u'<span class="ld"></span><span class="tn">%d</span></span></p>'
                           % (disp, pg))
            else:
                m = re.match(r"^(\s*)([*+-])\s+(.*)$", lines[ln])
                out[ln] = (u'%s%s <span class="ti"><span class="tx">%s</span>'
                           u'<span class="ld"></span><span class="tn">%d</span></span>'
                           % (m.group(1), m.group(2), m.group(3), pg))
        res, added = [], 0
        for i, l in enumerate(out):
            if l.startswith(u'<p class="tp">') and res and res[-1].strip():
                res.append(u"")
                added += 1
            res.append(l)
            if l.startswith(u'<p class="tp">') and i + 1 < len(out) and out[i + 1].strip():
                res.append(u"")
                added += 1
        return res, added


    def write_md(toc_pages=None):
        """源檔 → 中介 md：CRLF 歸一、大綱注入點定位，再過 build38 之 ensure_blank
        （段落直連清單／表格／圍欄而未留空行者，pandoc 會壓成一整段並印出字面星號——
        源檔此形多處，故與 ver38 同一正規化器治之，不另起第二套口徑）。"""
        raw = io.open(SRC, encoding="utf-8-sig").read()
        lines = raw.replace("\r\n", "\n").split("\n")
        if SLIM:                                    # 影印版（精簡）不隨冊之附錄：削正文『附錄一』起至檔尾
            ap = next((i for i, l in enumerate(lines)
                       if re.match(r"^#{1,6}\s*附錄[一二三四五六七八九十]", l)), None)
            if ap is None:
                raise SystemExit("精簡版：找不到正文附錄起始——不敢截")
            while ap > 0 and not lines[ap - 1].strip():
                ap -= 1
            print("精簡版：削正文附錄 %d 行（自 L%d 起）" % (len(lines) - ap, ap + 1))
            lines = lines[:ap]
            # 目錄塊：自『## 【附錄：查考工具】』分組起至目錄末（次一 H1 正文題前）整段削，
            # 與正文所截範圍一致，不留孤立子條目。卷一條目作 `* 附錄一`（無粗體星號）。
            ds = next((i for i, l in enumerate(lines)
                       if l.lstrip().startswith("## 【附錄：查考工具】")), None)
            if ds is not None:
                de = next((i for i in range(ds + 1, len(lines))
                           if re.match(r"^# \S", lines[i])), len(lines))
                print("精簡版：削目錄之附錄／檢索段 %d 行" % (de - ds))
                del lines[ds:de]
        toc_anchor = find_toc_anchor(lines)
        if toc_anchor is None:
            raise SystemExit("中介檔定位失敗：源檔無第一章或第一部標題")
        # 佔位符須前後各留空行：源檔此處為『---』直連『# 第一章』，佔位符插於其間即成
        # 『---／佔位符／---』三段——pandoc 據 simple table 口徑把整區吞成一欄表格，
        # 章題淪為字面文字、副題整行消失（印面 p13 之病，第 244 輪定位）。
        i = lines.index(toc_anchor)
        lines.insert(i, u"<!--TOC-PLACEHOLDER-->\n")
        if lines[i - 1].strip() != u"":
            lines.insert(i, u"")
        n0 = len(lines)
        lines = b38.ensure_blank(lines)
        base = list(lines)                              # 未注入頁碼之形：目錄條目與標題之法源
        ntp = 0
        if toc_pages:
            lines, ntp = inject_toc(lines, toc_pages)
        io.open(MD, "w", encoding="utf-8", newline="\n").write("\n".join(lines))
        n = sum(1 for l in lines if l.startswith("# "))
        print("源：%s｜行=%d→%d（正規化補空行 %d）｜H1=%d｜目錄頁碼注入 %d 條（部題塊 %d）｜中介 md 已出"
              % (os.path.basename(SRC), n0, len(lines), len(lines) - n0, n,
                 len(toc_pages or {}), ntp))
        return lines, base


    def headings(lines):
        """圍欄內的『#』是框線圖不是標題，故先切圍欄再取標題。"""
        out, inf = [], False
        for l in lines:
            if l.startswith(FENCE):
                inf = not inf
                continue
            if inf:
                continue
            m = re.match(r"^(#{1,4}) (.+)$", l)
            if m:
                out.append((len(m.group(1)), clean(m.group(2))))
        return out


    def clean(s):
        s = re.sub(r"[*`]", "", s)
        return re.sub(r"\s+", "", s).strip()


    def build_outline(doc, hs):
        """逐條標題在**已印出之冊**中定物理頁——與目錄頁碼同一把尺（`locate_headings`）：
        先認標題級字（≥HEAD_MIN），認不得才退全頁文字。舊法唯摺全頁文字，故第 56 輪目錄
        帶上頁碼後，『十線地圖』之書籤會被目錄裡同字面之條目搶走（指到 p14 而非 p15）。
        字面須先摺去所有空白——印面折行會插斷整串搜尋（第 223／240 輪之誡）。"""
        ths = [[i, lvl, title, None] for i, (lvl, title) in enumerate(hs)]
        big, full = big_pages(doc)
        got, via_full = locate_headings(ths, big, full)
        out, miss = [], []
        for rec, (pg, _how) in zip(ths, got):
            if pg is None:
                miss.append(rec[2][:16])
                continue
            out.append([min(rec[1], 4), rec[2][:80], pg])
        fixed, prev = [], 0                        # PDF 大綱：自 1 起，每次至多降一級
        for lv, ti, pg in out:
            if not fixed:
                lv = 1
            elif lv > prev + 1:
                lv = prev + 1
            fixed.append([lv, ti, pg])
            prev = lv
        if via_full:
            print("大綱定位：退全頁文字者 %d 條（字級門未認出，須查該題印面字級）" % via_full)
        return fixed, miss


    CHAP_LINE = re.compile(r"^#{1,2} (.+)$")
    # 頁眉之章級：唯真『章』與兩篇工具之題入眉（卷首三題・部題皆 Banner，不入）。
    # 此名單非手抄戶口——它只判形，題與頁俱自正文標題與印面之字級現得。
    # 439c：書末工具題自 r439a 起加【】前綱（【跨章閱讀索引：…】／【編校後記】／【版權頁】），
    # 舊式只認無括號之「跨章閱讀索引」，遂令此三題不入眉、p273 書眉停留在上一單元。
    # 補【】前綱之三題；卷首四題（題詞／自序／導讀／凡例）仍不入眉，不誤收。
    HEAD_H1 = re.compile(u"^(?:第[一二三四五六七八九十百千]+章|十線地圖|附錄|跨章閱讀索引|【跨章閱讀索引|【編校後記|【版權頁)")  # 319/439c：書末工具


    def head_titles():
        """章級標題之**原形題**（題中空白留著——眉上要用它；圍欄內的『#』是框線圖，非標題）。

        第 214 輪：新稿章題 H1/H2 混用，舊法只認 `# `，七枚 H2 章題（第二、八、十三、
        十四、二十、二十一章等）遂不入眉，該段頁眉停在上一章。今認 H1/H2 兩級，
        仍由 HEAD_H1 判形，部題與卷首諸題不會誤入。"""
        inf, out = False, []
        for l in io.open(MD, encoding="utf-8").read().split("\n"):
            if l.startswith(FENCE):
                inf = not inf
                continue
            if inf:
                continue
            m = CHAP_LINE.match(l)
            if m:
                t = re.sub(r"[*`]", "", m.group(1)).strip()
                if HEAD_H1.match(t):
                    out.append(t)
        return out


    def head_pages(doc):
        """章級之題在**已成之冊**上的物理頁——與目錄・大綱同一把尺（`locate_headings`）：
        定位之字面須摺去空白（印面折行會插斷整串搜尋），顯示之題仍留原形。"""
        raw = head_titles()
        ths = [[i, 1, re.sub(r"\s+", "", t), None] for i, t in enumerate(raw)]
        big, full = big_pages(doc)
        got, via = locate_headings(ths, big, full)
        pairs = [(raw[i], got[i][0]) for i in range(len(raw)) if got[i][0]]
        lost = [raw[i][:16] for i in range(len(raw)) if not got[i][0]]
        if lost:
            print(u"頁眉：章級之題定位失敗 %d 條（此段不蓋）：%s" % (len(lost), u"、".join(lost[:6])))
        return pairs, len(raw), via


    def deliver():
        """交付副本之四重護欄（承 build38.main：檔鎖重試、mtime 落後即死、
        大小與頁數須與產物同——第 114／120 輪之戒，勿以 rc 為憑）。"""
        for k in range(6):
            try:
                shutil.copyfile(PDF, PDF_OUT)
                break
            except OSError as e:
                if k == 5:
                    raise SystemExit("交付副本寫入失敗（檔鎖未解）：%s｜%s" % (e, PDF_OUT))
                time.sleep(0.4)
        if os.path.getmtime(PDF_OUT) < os.path.getmtime(PDF):
            raise SystemExit("交付副本滯後於產物（必為舊冊）：%s" % PDF_OUT)
        import pymupdf as pm
        a, b = pm.open(PDF), pm.open(PDF_OUT)
        na, nb = a.page_count, b.page_count
        a.close(); b.close()
        if os.path.getsize(PDF_OUT) != os.path.getsize(PDF) or na != nb:
            raise SystemExit("交付驗證失敗：產物 %d 頁／副本 %d 頁或大小不一" % (na, nb))
        return nb


    def drop_hr_before_h1():
        """篇界之 <hr> 若緊接另起新頁的 H1，紙上會撐出一整頁空白（實測 p2、p10 唯印頁碼）。
        源檔之『---』照留（它是源層的篇界法度），唯於列印層削其重覆之職——
        另起新頁已然畫出篇界，格線於此無所表示。"""
        html = io.open(FINAL, encoding="utf-8").read()
        new, n = re.subn(r"(?s)<hr\s*/?>\s*(?=<h1[\s>])", "", html)
        if n:
            io.open(FINAL, "w", encoding="utf-8").write(new)
        print("篇界格線隨頁界而削：%d 處（否則成空白頁）" % n)


    PART = re.compile(u"【(?:第[一二三四五]部：[^】]*|卷首·扉頁)】")


    def mark_appendix():
        """附錄之 H1 自掛 `.apx-open`——build38 之 `appendix-start` 只認『附錄』後接拉丁字母之 id
        （ver38 之附錄A～H），此冊之題作『附錄　全戒本歷條總表』，其式不中（第 78 輪實測：
        CSS 全不生效，扉頁之題仍帶正文底線・不上移），故於本式自標之。標不中即硬退，不靜默。"""
        html = io.open(FINAL, encoding="utf-8").read()

        def one(m):
            head, body = m.group(1), m.group(2)
            _t = re.sub(r"<[^>]+>", "", body).strip()
            if not (_t.startswith(u"附錄") or _t.startswith(u"跨章閱讀索引") or u"編校後記" in _t):
                return m.group(0)
            _idx = _t.startswith(u"跨章閱讀索引")
            if _idx:
                _cls = "apx-open idx-end"
            elif u"編校後記" in _t:
                _cls = "apx-open colophon-end"
            else:
                _cls = "apx-open"
            if 'class="' in head:
                head = head.replace('class="', 'class="%s ' % _cls, 1)
            else:
                head = head[:-1].rstrip() + ' class="%s">' % _cls
            return head + body + "</h1>"

        new, _ = re.subn(r"(?s)(<h1\b[^>]*>)(.*?)(</h1>)", one, html)
        got = new.count('class="apx-open')
        # 第 210 輪：新稿已移除附錄本文，故「無附錄之 H1」為正常，0 枚不得硬退；
        # 唯源檔確有附錄而標不中，方為真病。
        src_lines = io.open(SRC, encoding="utf-8-sig").read().replace("\r\n", "\n").split("\n")
        # 319：書末工具含附錄與跨章閱讀索引，兩者皆須 .apx-open 方居頁首
        want = sum(1 for l in src_lines if l.startswith(u"# 附錄")
                    or l.startswith(u"# 跨章閱讀索引") or l.startswith(u"# 【編校後記】"))
        if got != want:
            raise SystemExit(u"附錄扉頁標記失敗：H1 掛 .apx-open 得 %d 枚（宜 %d）——CSS 將全不生效" % (got, want))
        io.open(FINAL, "w", encoding="utf-8").write(new)
        print(u"附錄之題掛 .apx-open：%d 枚（宜 %d・全冊 H1 %d 枚）" % (got, want, new.count("<h1")))


    def mark_part_pages():
        """部題（及卷首題）之下緊接章題，兩者俱帶 break-before: page——Chromium 折疊相連之
        強制分頁，章題遂與部題同頁。今於部題掛 .part-open，配 CSS 令其作 Banner 而非獨頁：
        舊法曾以 break-after: page 使部題自成一頁，全冊遂生 5 頁近全空（尾白 727pt），已廢。"""
        html = io.open(FINAL, encoding="utf-8").read()

        def one(m):
            head, body = m.group(1), m.group(2)
            if not PART.search(re.sub(r"<[^>]+>", "", body)):
                return m.group(0)
            if 'class="' in head:
                head = head.replace('class="', 'class="part-open ', 1)
            else:
                head = head[:-1].rstrip() + ' class="part-open">'
            return head + body + "</h1>"

        new, _ = re.subn(r"(?s)(<h1\b[^>]*>)(.*?)(</h1>)", one, html)
        marked = new.count('class="part-open')
        if marked:
            io.open(FINAL, "w", encoding="utf-8").write(new)
        print("部題頁標記：%d 處掛 .part-open（冊內 H1 共 %d 枚）"
              % (marked, new.count("<h1")))


    def mark_chapter_pages():
        """H2 章題補分頁，對齊舊版「每章單獨新頁、部題與首章同頁」之制。

        新稿章題 H1/H2 混用：H1 章題已有通則分頁，H2 章題（第一、二、八、十三、
        十四、二十、二十一章）則無，實測第二章題落在前章末頁尾。此處只標類，
        分頁由 CSS 為之；部題下首章以 `h1.part-open + h2` 保同頁。"""
        html = io.open(FINAL, encoding="utf-8").read()
        # 章題前之 <hr> 隨新頁而削（與 drop_hr_before_h1 同理，源檔『---』仍留）。
        html, n_hr = re.subn(r"(?s)<hr\s*/?>\s*(?=<h2\b[^>]*>\s*第[一二三四五六七八九十]+章)", "", html)

        chap = re.compile(u"^第[一二三四五六七八九十]+章")

        def one(m):
            head, inner = m.group(1), m.group(2)
            if not chap.match(re.sub(r"<[^>]+>", "", inner).strip()):
                return m.group(0)
            if 'class="' in head:
                head = head.replace('class="', 'class="chap-page ', 1)
            else:
                head = head[:-1].rstrip() + ' class="chap-page">'
            return head + inner + "</h2>"

        new, _ = re.subn(r"(?s)(<h2\b[^>]*>)(.*?)(</h2>)", one, html)
        # 2026-12-12：72d0fa9 新稿之章題多改 H2（21 枚），舊硬編碼「宜 7」已失效。
        # 改以 HTML 實數為期望，自適應而不硬編；want 為零仍報錯（防選擇器全失效之靜默）。
        want = len(re.findall(r"(?s)<h2\b[^>]*>\s*第[一二三四五六七八九十]+章", html))
        got = new.count('class="chap-page')
        if got != want or want == 0:
            raise SystemExit(u"H2 章題標記失敗：得 %d 枚（宜 %d）" % (got, want))
        io.open(FINAL, "w", encoding="utf-8").write(new)
        print("H2 章題掛 .chap-page：%d 枚（章前格線隨頁界削 %d 處）" % (got, n_hr))


    def mark_front_flow():
        """封面後的前置內容連續排：題詞、自序、導讀、凡例不另起新頁。

        舊況每一 H1 皆 `break-before:page`，短題各只三數行，遂令第 2、3 頁近全空
        （實測尾白逾 700pt）；自序尾段又被擠到次頁，令該頁亦半空。此處只標類，
        分頁與樣式皆在 CSS，不改書一字。卷首扉頁仍由封面 break-after 居 p2 首。"""
        html = io.open(FINAL, encoding="utf-8").read()
        TARGETS = (u"【題詞與獻辭】", u"【自序】", u"【導讀指南】", u"【凡例】")

        def one(m):
            head, inner = m.group(1), m.group(2)
            txt = re.sub(r"<[^>]+>", "", inner)
            if not any(t in txt for t in TARGETS):
                return m.group(0)
            if 'class="' in head:
                head = head.replace('class="', 'class="fm-flow ', 1)
            else:
                head = head[:-1].rstrip() + ' class="fm-flow">'
            return head + inner + "</h1>"

        new, _ = re.subn(r"(?s)(<h1\b[^>]*>)(.*?)(</h1>)", one, html)
        got = new.count('class="fm-flow')
        if got != len(TARGETS):
            raise SystemExit(u"卷首短題標記失敗：得 %d 枚（宜 %d）" % (got, len(TARGETS)))
        io.open(FINAL, "w", encoding="utf-8").write(new)
        print("卷首短題掛 .fm-flow：%d 枚（與扉頁同頁）" % got)


    def compact_tall_keep():
        """極高之小表微縮字級，令其整表留於本頁：`table_keep()` 只按列數判「小表」，然四欄長文之
        七列可高逾 440pt，較版心餘白多出十餘點即整表下推，成半頁空洞（第 214 輪 p243 實測 423pt）。

        初試「准跨頁」，然分頁後次頁僅餘一列（表孤行），較空洞更劣。故改掛 `.compact`，
        字級 10.3→9.8pt、行距 1.22→1.18，表高約減 8%，整表仍禁跨頁。判準：列 ≥ 6 且正文 ≥ 800 字。
        """
        html = io.open(FINAL, encoding="utf-8").read()
        got = []

        def one(m):
            tb = m.group(0)
            head = tb[:tb.find(">") + 1]
            if "keep" not in head:
                return tb
            rows = len(re.findall(r"<tr>", tb))
            nch = len(re.sub(r"(?s)<[^>]+>", "", tb))
            if rows >= 6 and nch >= 800:
                got.append((rows, nch))
                head2 = re.sub(r'class="([^"]*)"', lambda z: 'class="%s compact"' % z.group(1), head, count=1)
                return head2 + tb[len(head):]
            return tb

        new = re.sub(r"(?s)<table[^>]*>.*?</table>", one, html)
        if got:
            io.open(FINAL, "w", encoding="utf-8").write(new)
        print("極高小表掛 .compact：%d 張（%s）"
              % (len(got), "、".join("%d列/%d字" % g for g in got) or "無"))


    def pre_wide_span():
        """令圍欄內之東亞寬字（ord≥0x2E80）以 1.1em 出字；Consolas 缺字之幾何／箭頭以 .55em 出字。

        印面實測（第 244 輪）：Consolas 之框線／數字／空白步進 0.55em，正黑之 CJK 步進 1.00em，
        比值 1.82；而源檔框線圖一律以「CJK＝兩格、框線＝一格」（即 2:1）排格，
        故欄位必逐格左漂——十三僧殘五道防線圖至第五欄已錯開近一字。將寬字放大 10% 後
        比值恰為 2.00，`_cw` 之格寬模型與印面相符，fit_pre_blocks 之縮字亦隨之準確。

        第二病之終（第 57 輪探針實測，見上方 CSS 之註）：『→』『▼』諸字雖非 Consolas 所有，
        其後備字之 natural advance 恰 0.55em＝一格，與空格・框線同寬，故不須另立 `.pf` 降字級。
        第 55 輪舊法以 0.55em 出之，反使 advance 縮成 0.55 格（印面量得 3.5pt／一格 6.4pt），
        含此字之行其右諸欄左移半格有奇，且生細字 89 枚——今 PF 清空，只留此機制以備後來的真全形字。
        標籤皆純 ASCII（ord<0x2E80），故包 span 不會截斷既有標記或字元實體。
        """
        PF = frozenset()                           # 需降字級始得回填（現無：探針量得四箭與▼俱恰一格）
        html = io.open(FINAL, encoding="utf-8").read()

        def one(m):
            head, inner, tail = m.group(1), m.group(2), m.group(3)
            out, run, cls = [], [], None

            def flush():
                if run:
                    out.append('<span class="%s">' % cls + "".join(run) + "</span>")
                    del run[:]

            for ch in inner:
                c2 = "pw" if ord(ch) >= 0x2E80 else ("pf" if ch in PF else None)
                if c2 != cls:
                    flush()
                    cls = c2
                (run if c2 else out).append(ch)
            flush()
            return head + "".join(out) + tail

        new, n = re.subn(r"(?s)(<pre\b[^>]*>)(.*?)(</pre>)", one, html)
        if n:
            io.open(FINAL, "w", encoding="utf-8").write(new)
        npf = new.count('<span class="pf">')
        print("圍欄寬字加 span：%d 段（CJK 出字 1.1em，合 2:1 格寬）・缺字回一格：%d 處" % (n, npf))


    def svg_fences():
        """第 326 輪：圍欄框線圖改為 SVG。

        每行一個 <text>＋textLength，字形水平壓縮至原格線；如此 PDF 文字層仍逐行
        與正本 fence 同文（尺可照舊比對），而框線對齊不依賴字型對框線字之寬度判斷。
        保留 <pre> 外殼，令 pre_tag_map／pre_audit／pairface 之管轄不變。
        """
        if not PDF_SVG:
            return 0
        import unicodedata
        src = io.open(FINAL, encoding="utf-8").read()
        cs, lh, pad = 7.4, 16.0, 10

        def dw(s):
            return sum(2 if unicodedata.east_asian_width(ch) in ("W", "F") else 1 for ch in s)

        def one(m):
            head, inner, tail = m.group(1), m.group(2), m.group(3)
            inner = re.sub(r"^<code[^>]*>|</code>$", "", inner.strip())
            # pre_wide_span 已先包過 <span class="pw">；SVG 文字層須還原為正本原文
            inner = re.sub(r"</?span\b[^>]*>", "", inner)
            rows = html_module.unescape(inner).split("\n")
            while rows and not rows[0].strip():
                rows.pop(0)
            while rows and not rows[-1].strip():
                rows.pop()
            if not rows:
                return m.group(0)
            w = max(dw(x.rstrip()) for x in rows) * cs + pad * 2
            h = len(rows) * lh + pad * 2
            texts = []
            for i, row in enumerate(rows):
                row = row.rstrip()
                if not row.strip():
                    continue
                y = pad + lh * (i + 0.82)
                texts.append(
                    '<text xml:space="preserve" x="%d" y="%.1f" textLength="%.1f" '
                    'lengthAdjust="spacingAndGlyphs">%s</text>'
                    % (pad, y, dw(row) * cs, html_module.escape(row, quote=False))
                )
            head = (re.sub(r"<pre\b", '<pre class="svgfig"', head, count=1)
                    if "class=" not in head else head.replace("class=\"", "class=\"svgfig ", 1))
            svg = (
                '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %.1f %.1f" '
                'width="100%%" height="auto" role="img">'
                '<g font-family="monospace, \'Microsoft JhengHei\'" font-size="13" fill="#111">'
                % (w, h)
            ) + "".join(texts) + "</g></svg>"
            return head + svg + tail

        new, n = re.subn(r"(?s)(<pre\b[^>]*>)(.*?)(</pre>)", one, src)
        if n:
            io.open(FINAL, "w", encoding="utf-8").write(new)
        print("圍欄 SVG 化：%d 段（保留 <pre> 外殼，文字層逐行不變）" % n)
        return n


    def fence_blocks(lines):
        """取源檔每一段圍欄圖之行（去空行），供印面回量之用。"""
        out, inf, buf = [], False, []
        for l in lines:
            if l.startswith("```"):
                if not inf:
                    inf, buf = True, []
                else:
                    inf = False
                    if buf:
                        out.append([x for x in buf if x.strip()])
                continue
            if inf:
                buf.append(l)
        return out


    def cw_units(s):
        """格數：東亞寬字（ord>0x2E80）算兩格，框線／數字／空白算一格——與印面 2:1 同步。"""
        return sum(2 if ord(c) > 0x2E80 else 1 for c in s)


    def pre_base_sizes():
        """final html 內每個 <pre> 標籤之基準字級（inline style，無則 None）。
        印面回量須以此為基準——PDF span 之最小字級不可用：段內既有 1.1em 之寬字（.pw）、
        又有 0.55em 之缺字（.pf），取其小者必把基準誤認為 0.55 倍，縮字遂連環下墜至下限。"""
        html = io.open(FINAL, encoding="utf-8").read()
        out = []
        for m in re.finditer(r"(?s)<pre\b[^>]*>", html):
            s = re.search(r"font-size:\s*([\d.]+)pt", m.group(0))
            out.append(float(s.group(1)) if s else None)
        return out


    def pre_audit(doc, blocks, bases, mp, pages=None):
        """印面圍欄總稽核（量產物，不套字型模型）：回 {段序: dict(基准・源行・印行・可用・實寬・對鎖)}。
        逐段先定其所在頁（首尾同頁者一頁，跨頁者自首頁量至末頁，舊口徑唯量同頁者——遂令 67 行之
        十六觀心圖印至 10pt 而末二行被換行鋸斷、歷輪無知，第 67 輪 p517 實測）；再取該段灰底框
        （pre 之 border box）為上下左右之界，頁腳頁碼在框外故不汙行數；右界即框之右緣，故任何縮排
        來源（blockquote／列表／邊框／奇偶頁）一律自動吸收。
        實寬由「源檔行↔印面行」逐行對鎖而得：一行印成兩行（被 word-break 鋸斷）者，以其兩行寬之
        和還原其應有之寬。此步要緊——舊唯量印面最長行，則斷點恰落框內者（如源 88 格、實需 512pt
        而斷於 500pt 處）看似合框，實已散架，歷輪不報。
        基準字級取 html 標籤之 inline style（pre_base_sizes）；PDF 內 span 混 1.1em 寬字與 0.55em
        缺字，取其小者必把基準誤認為 0.55 倍，縮字遂連環下墜至 6.2pt 下限（第 67 輪之案）。
        """
        def nn(s):
            return "".join(s.split())

        if pages is None:
            pages = [nn(doc[i].get_text()) for i in range(doc.page_count)]
        out = {}
        for k, b in enumerate(blocks, 1):
            head, tail = nn(b[0])[:12], nn(b[-1])[:12]
            ph = [i for i, t in enumerate(pages) if head in t]
            pt = [i for i, t in enumerate(pages) if tail in t]
            if not ph or not pt:
                continue
            both = sorted(set(ph) & set(pt))
            if not both and max(pt) - min(ph) > 4:
                continue
            pgs = [both[0]] if both else list(range(min(ph), min(max(pt) + 1, min(ph) + 5)))
            base = bases[mp[k]] if k in mp and mp[k] < len(bases) else None
            if not base:
                continue
            rows2, avail = [], None
            for p in pgs:
                rows = []
                for bl in doc[p].get_text("rawdict")["blocks"]:
                    for ln in bl.get("lines", []):
                        txt = "".join(c["c"] for sp in ln.get("spans", []) for c in sp["chars"])
                        if txt.strip():
                            mx = max(sp.get("size", 0) for sp in ln.get("spans", []))
                            rows.append((ln["bbox"][1], ln["bbox"][0], ln["bbox"][2], nn(txt), mx))
                rows.sort()
                # 唯取等寬之行：圍欄內之行其最大 span 為 base 或 1.1em（寬字），正文・頁腳俱大於此，
                # 不滤則同頁之散體文字混入行數，對鎖遂亂（第 67 輪 p516 實測：段內混入章首六行正文）。
                mono = [r for r in rows if r[4] <= 1.1 * base + 0.4]
                if not mono:
                    continue
                ys = [r[0] for r in mono if r[3].startswith(head)]
                ye = [r[0] for r in mono if r[3].startswith(tail)]
                y0 = ys[0] - 1 if (p == pgs[0] and ys) else -1
                y1 = max(ye) + 2 if (p == pgs[-1] and ye) else 1e9
                seg = [r for r in mono if y0 <= r[0] <= y1]
                if not seg:
                    continue
                # 灰底框取「含段首行而面積最大」之矩形，以其上下界裁之——不取諸矩形之交集，
                # 交集會把只覆蓋數行的淺框當成界，一段 41 行遂只量得 1 行（第 67 輪 #76・84-87 之帳）。
                cand = [g["rect"] for g in doc[p].get_drawings()
                        if g.get("fill") and g["rect"].x0 <= seg[0][1] + 1
                        and g["rect"].x1 > seg[0][1] + 100
                        and g["rect"].y0 - 3 <= seg[0][0] <= g["rect"].y1 + 3]
                if cand:
                    g = max(cand, key=lambda z: z.width * z.height)
                    seg = [r for r in seg if g.y0 - 4 <= r[0] <= g.y1 + 4]
                    right = g.x1
                else:
                    right = doc[p].rect.width - 51.0
                if not seg:
                    continue
                x0 = min(r[1] for r in seg)
                a = right - 0.55 * base - 2.0 - x0
                avail = a if avail is None else min(avail, a)
                rows2.extend((x0, r[2], r[3], p) for r in seg)
            if not rows2 or not avail or avail <= 0:
                continue
            src = [nn(x) for x in b if nn(x)]
            w_of, i, j, nmatch = [], 0, 0, 0
            while i < len(src) and j < len(rows2):
                w = rows2[j][1] - rows2[j][0]
                if rows2[j][2] == src[i]:
                    w_of.append(w)
                    nmatch += 1
                    i, j = i + 1, j + 1
                elif (j + 1 < len(rows2) and rows2[j + 1][3] == rows2[j][3]
                      and (rows2[j][2] + rows2[j + 1][2]) == src[i]):
                    w_of.append(w + rows2[j + 1][1] - rows2[j][0])   # 鋸斷者：兩行寬之和還原
                    nmatch += 1
                    i, j = i + 1, j + 2
                else:
                    j += 1                       # 框內雜行（頁碼・標注）：跳過再試
            ink = max(r[1] - r[0] for r in rows2)
            ok = nmatch >= max(2, int(0.6 * len(src)))
            out[k] = dict(base=base, src=len(src), rows=len(rows2), avail=avail,
                          widest=(max(w_of) if w_of else ink) if ok else ink,
                          nmatch=nmatch, sync=ok, ink=ink, pgs=len(pgs), first=b[0].strip()[:20])
        return out


    def pre_overflows(pdf, blocks):
        """須縮者回傳 {段序: 新字級}。兩條病根各立其判：
        一、應有之寬逾可用之寬者，縮幅＝可用 ÷ 應有，留 1% 之裕；變化不足 0.3pt 者不報——
            免每一趟因捨入再縮 1% 而八趟不斂（第 67 輪螢幕版之帳）。
        二、對鎖既合而印面行數反超源行數者（貼邊之行折為兩行，兩行各自短於框，判一遂漏），
            一律必縮，且每回合至少縮 0.35pt。第 57 輪之帳：11 段以判一量得溢 +7.0～+7.9pt，
            而按比例所算之縮幅恰不足 0.3pt，盡被『免擾閘』閘住，歷輪報『俱合版寬・無換行』而印面鋸字。
        """
        import pymupdf

        d = pymupdf.open(pdf)
        mp, _n, _miss = pre_tag_map(blocks)
        bases = pre_base_sizes()
        need = {}
        for k, r in pre_audit(d, blocks, bases, mp).items():
            ratio = r["avail"] / r["widest"] if r["widest"] > r["avail"] else 1.0
            if not r["sync"] and r["rows"] > r["src"] + r["pgs"]:   # 對鎖失靈而行數仍超＝有行被鋸
                ratio = min(ratio, (r["src"] + r["pgs"] + 0.5) / r["rows"])
            target = r["base"] * ratio * 0.99
            folded = r["sync"] and r["rows"] > r["src"] + (r["pgs"] - 1)
            if folded:
                target = min(target, r["base"] - 0.35)
            if target < r["base"] - (0.0 if folded else 0.3):
                need[k] = round(max(6.2, target), 2)
        d.close()
        return need


    def pre_tag_map(blocks):
        """源檔第 k 段圍欄 ↔ FINAL html 內第幾個 <pre>（0 起）——以首尾行內容配對。
        單靠序號必錯位：pandoc 亦會因縮排而生 <pre>（本冊實測 95 標籤 vs 源檔 93 段），
        錯位則縮字縮到別段去，該縮者永不縮、印面遂換行散架。回 ({k: idx}, 標籤數, 未配對段)。"""
        html = io.open(FINAL, encoding="utf-8").read()
        tags = [m for m in re.finditer(r"(?s)<pre\b[^>]*>(.*?)</pre>", html)]

        def nn(s):
            return "".join(html_module.unescape(re.sub(r"(?s)<[^>]+>", "", s)).split())

        body = [nn(m.group(1)) for m in tags]
        mapping, used, cur, miss = {}, set(), 0, []
        for k, b in enumerate(blocks, 1):
            if not b:
                continue
            h, t = nn("\n".join(b[:1]))[:12], nn(b[-1])[:12]
            pick = None
            for j in range(cur, len(tags)):
                if j in used or not body[j].startswith(h):
                    continue
                if not t or t in body[j]:
                    pick = j
                    break
            if pick is None:
                for j in range(len(tags)):
                    if j in used or not body[j].startswith(h):
                        continue
                    if not t or t in body[j]:
                        pick = j
                        break
            if pick is None:
                miss.append(k)
                continue
            mapping[k] = pick
            used.add(pick)
            cur = pick + 1
        return mapping, len(tags), miss


    def apply_pre_sizes(sizes, blocks=None):
        """把第 k 段 pre 之 inline 字級改為量得之值（只改標籤，不動內容）。
        給 blocks 則以內容配對標籤（正法）；不給則沿用序號舊口徑（他冊之 reproduce 不變）。
        一次取全部標籤、由後而前改寫，免位移錯號。"""
        html = io.open(FINAL, encoding="utf-8").read()
        tags = [m for m in re.finditer(r"(?s)<pre\b[^>]*>", html)]
        mp = {}
        if blocks:
            mp, _n, miss = pre_tag_map(blocks)
            if miss:
                print("圍欄配對：未能在印面尋得第 %s 段之標籤（此段不縮）" % "、".join(str(x) for x in miss[:6]))
        done = 0
        for k in sorted(sizes, reverse=True):
            idx = mp.get(k, k - 1) if blocks else k - 1
            if idx >= len(tags):
                break
            m = tags[idx]
            head = m.group(0)
            new = re.sub(r"font-size:\s*[\d.]+pt", "font-size:%gpt" % sizes[k], head)
            if new == head:
                new = head[:-1].rstrip() + ' style="font-size:%gpt;">' % sizes[k]
            html = html[:m.start()] + new + html[m.end():]
            done += 1
        io.open(FINAL, "w", encoding="utf-8").write(html)
        return done


    def refit_pre(loop=6):
        """渲染→量→縮→再渲染，直至無一段圍欄溢出或換行（或達回合上限）。
        稱語須點名管轄（幾段入稽核・哪幾段未入）與殘餘（哪幾段仍須縮）——免『0 段須縮』之綠出於未量。
        """
        import pymupdf

        blocks = FENCE_BLOCKS
        if PDF_SVG:
            # SVG 字級由 viewBox 與 textLength 控管，改 pre 的 inline font-size 無效；
            # 與其六回合空轉並留下「未入稽核／須查」的假警訊，明確點名改由 figure 自管。
            print("圍欄回量：%d 段已 SVG 化，字級與版寬由 viewBox 自管，pre 回量不適用" % len(blocks))
            return
        for rd in range(loop):
            need = pre_overflows(PDF, blocks)
            if not need:
                d = pymupdf.open(PDF)
                mp, _n, _m = pre_tag_map(blocks)
                au = pre_audit(d, blocks, pre_base_sizes(), mp)
                d.close()
                out = sorted(set(range(1, len(blocks) + 1)) - set(au))
                print("圍欄回量：第 %d 回合，%d/%d 段入稽核、俱合版寬且無換行，无须再縮%s"
                      % (rd + 1, len(au), len(blocks),
                         "" if not out else "（未入稽核：%s——須查）" % "、".join("#%d" % z for z in out)))
                return
            n = apply_pre_sizes(need, blocks)
            print("圍欄回量：第 %d 回合縮 %d 段（%s）"
                  % (rd + 1, n, "、".join("#%d→%gpt" % (k, need[k]) for k in sorted(need)[:6])))
            b38.render_pdf()
        print("圍欄回量：達回合上限，末回合仍須縮 %d 段（%s）——須查（見 pre_overflows）"
              % (len(pre_overflows(PDF, blocks)),
                 "、".join("#%d" % k for k in sorted(pre_overflows(PDF, blocks)))))


    def toc_cache_load():
        """暖起點：上次收斂之目錄頁碼（以正字為鍵，改條目即自動落空，不攜舊號）。"""
        if not os.path.isfile(TOC_CACHE):
            return {}
        try:
            d = json.load(io.open(TOC_CACHE, encoding="utf-8"))
            if d.get("ver") != TOC_VER:
                print("目錄頁碼暖起點版號不合（%s），棄之冷起點" % d.get("ver"))
                return {}
            print("  目錄頁碼暖起點：%d 條／上次 %d 頁" % (len(d["pages"]), d.get("npage", -1)))
            return dict(d["pages"])
        except Exception as e:
            print("  目錄頁碼暖起點不可用，仍冷起點：", e)
            return {}


    def toc_cache_save(pages, npage):
        try:
            json.dump({"ver": TOC_VER, "npage": npage, "pages": pages},
                      io.open(TOC_CACHE, "w", encoding="utf-8"), ensure_ascii=False)
        except Exception as e:
            print("  目錄頁碼暖起點寫盤失敗：", e)


    def pass_once(toc_pages, items, ths):
        """一趟完整送排：中介 md（注入目錄頁碼）→ HTML → PDF → 圍欄回量 → 回量各條目之頁。"""
        lines, base = write_md(toc_pages)
        hs = headings(lines)
        global FENCE_BLOCKS
        FENCE_BLOCKS = fence_blocks(lines)
        b38.render_html([])                        # 目錄由書本自有，大綱留待冊內定位
        drop_hr_before_h1()
        mark_part_pages()
        mark_chapter_pages()
        mark_front_flow()
        compact_tall_keep()
        if not SLIM:                               # 精簡版削附錄，無題可標（標不中即硬退，故先讓路）
            mark_appendix()
        pre_wide_span()
        svg_fences()
        b38.render_pdf()
        refit_pre()
        import pymupdf as pm
        d = pm.open(PDF)
        pages, rows, lost, via_full = toc_scan(d, items, ths)
        npage = d.page_count
        d.close()
        return lines, hs, pages, rows, lost, via_full, npage


    def main():
        t0 = time.perf_counter()
        if not os.path.isfile(SRC):
            raise SystemExit("找不到來源檔：%s" % SRC)
        audit = "--toc-audit" in _ARGS
        _l0, base = write_md(None)                 # 形制趟（不注入）：目錄條目與正文標題之法源
        items, ths = toc_items(base), toc_headings(base)
        print("目錄條目 %d（部題 %d・章 %d・節 %d・目 %d）｜正文標題 %d"
              % (len(items), sum(1 for i in items if i[1] == 0), sum(1 for i in items if i[1] == 1),
                 sum(1 for i in items if i[1] == 2), sum(1 for i in items if i[1] == 3), len(ths)))
        pages, toc_pages = toc_cache_load(), None
        for it in range(1, 6):
            lines, hs, toc_pages, rows, lost, via_full, npage = pass_once(pages, items, ths)
            stable = (toc_pages == pages)          # 注入之號＝此冊實測之號，即為不动點
            print("  目錄頁碼第 %d 回合：注入 %d 條・實測 %d 條／冊 %d 頁（標題靠全頁退路 %d）%s"
                  % (it, len(pages), len(toc_pages), npage, via_full,
                     u"　← 收斂" if stable else ""))
            if stable:
                break
            pages = toc_pages
        else:
            raise SystemExit("目錄頁碼五回合未收斂（頁碼與頁數反覆）——須查：目錄注入改了行寬而全冊震盪")
        toc_cache_save(toc_pages, npage)
        ways = {}
        for _l, _d, _p, w, _h in rows:
            ways[w] = ways.get(w, 0) + 1
        print("  目錄配對方式：%s" % u"・".join(u"%s %d" % (k, ways[k]) for k in sorted(ways)))
        if audit:
            io.open(os.path.join(HERE, "_tocaudit%s.txt" % SFX), "w", encoding="utf-8").write(
                "\n".join(u"L%d\t%s\t%s\t%s\t%s" % r for r in rows))
            print("  目錄稽核表：%s（%d 行）" % (os.path.basename(
                os.path.join(HERE, "_tocaudit%s.txt" % SFX)), len(rows)))
        if lost:
            for x in lost[:12]:
                print("    無落點：%s" % x)
            raise SystemExit("目錄有 %d 條求不得頁碼（不造數、不靜默）——先補其正文之題或改條目" % len(lost))
        import pymupdf as pm
        import hulan_head
        d = pm.open(PDF)
        outline, miss = build_outline(d, hs)
        pairs, n_h1, via_h = head_pages(d)
        d.close()
        if not outline:
            print("內嵌大綱：零條——標題盡數定位失敗，須查 build_outline 之口徑")
        else:
            b38.stamp_pdf(PDF, outline, META)
            print("內嵌大綱：%d 條（定位失敗未入者 %d）｜書：%s"
                  % (len(outline), len(miss), META["title"]))
            if miss:
                print("  未入大綱：%s" % "、".join(miss[:6]))
        # 頁眉最後蓋（第 78 輪）：Chromium 無 running elements，眉唯能在成冊之後寫入天頭。
        # 寫入不改版面，故頁數・目錄頁碼・圍欄回量皆不動；交付副本於此之後自產物再複製，
        # 眉・大綱・書訊隨副本同出（舊法先複製再對兩檔各蓋，今一改即兩檔同源）。
        if pairs:
            hr = hulan_head.stamp(PDF, pairs, BOOK_TITLE)
            print(u"  頁眉：章級 %d 條（定位退全頁 %d）・正文起 p%d・蓋 %d 頁・跳 %s"
                  % (n_h1, via_h, hr["起"], hr["待蓋"], u"・".join(
                      u"%s %d" % kv for kv in sorted(hr["跳"].items()))))
        else:
            raise SystemExit(u"頁眉：章級之題定位 0 條——head_pages 之口徑或字級門有變，不靜默放行")
        npage = deliver()
        print("交付：%s｜%d 頁｜%d KB｜本次總用時 %d 秒"
              % (os.path.basename(PDF_OUT), npage, os.path.getsize(PDF_OUT) // 1024,
                 time.perf_counter() - t0))


    if __name__ == "__main__":
        main()


# ══════════════════════════════════════════════════════════════════════
# 分支：pair（原 _print/build_pair.py，逐字收錄）
# ══════════════════════════════════════════════════════════════════════
if _BRANCH == "pair":
    """雙子星兩冊之產器——《起心動念》（心法卷）・《如法推尋》（法制卷）。

    法源不另起（承 列印SOP.md 今制）：pandoc 旗標・print38.css・無頭 Chromium 列印與落盤
    四防・圍欄幾何回量・stamp_pdf 之書籤與書訊，俱借 _print/build38.py 與
    _print/build_hulan.py 之現成件；本檔唯立兩冊之書參數與形制歸一。

    形制歸一在**產物層**（正本一字不動，與護欄冊『目錄頁碼注入在產物層』同一今制）：
      篇 → H1・章 → H2・節 → H3・款 → H4・目 → H5
    （心法卷原以 篇／章 俱作 H1、法制卷原以 章／節 俱作 H3，兩冊皆撞『一章兩 H1』
     『章節同階』之形，印面分頁與書籤層級遂無所依。）

    用法：
      python -X utf8 _print/build_pair.py screen        # 兩冊各一 PDF（螢幕版・對稱邊距）
      python -X utf8 _print/build_pair.py print          # 兩冊各一 PDF（影印版・鏡像邊距）
      python -X utf8 _print/build_pair.py screen 1       # 只出第一冊
      python -X utf8 _print/build_pair.py screen --dry   # 只報形制與封面計數，不出冊
    """
    import io
    import os
    import re
    import sys
    import time

    HERE = os.path.dirname(os.path.abspath(__file__))
    PDFDIR = os.path.join(os.path.dirname(HERE), "PDF")
    INTER = os.path.join(HERE, "PDF")
    os.makedirs(INTER, exist_ok=True)
    os.makedirs(PDFDIR, exist_ok=True)
    ROOT = os.path.dirname(HERE)
    sys.path.insert(0, HERE)
    sys.path.insert(0, ROOT)

    _ARGS = [a.lower() for a in sys.argv[1:]]
    SCREEN = any("screen" in a or "螢幕" in a or "屏幕" in a for a in _ARGS)
    # 第437波：交付規格「影印版＝精簡（刪附錄）、螢幕版＝完整」；精簡綁定 print，
    # 不再由獨立 slim 旗標控制，完整影印版不再出。兩冊各自刪研究所屬附錄。
    SLIM = not SCREEN
    DRY = "--dry" in _ARGS
    ONLY = next((a for a in _ARGS if a in ("1", "2", "3")), None)   # 3＝卷四（共用產器，不再另立 build_juan4）

    # 先餽 build38 以本式之 argv（其 argv 解析於匯入時發生），再取護欄管線之增修（CSS・圍欄件）
    _ARGV = sys.argv
    sys.argv = ["build38", "full"] + (["screen"] if SCREEN else ["print"])
    import build38 as b38            # noqa: E402
    # 單一產器（464 波）：_print/build_hulan.py 已刪；由本檔內嵌 hulan 分支逐字構造 bh
    # 命名空間，完全復現舊 import build_hulan 之副作用（PRINT_CSS 增修與 b38 掛鉤），
    # __name__ 非 __main__，故不觸發 hulan 之 main()。
    import types as _types
    import textwrap as _textwrap
    _me = io.open(os.path.abspath(__file__), encoding="utf-8").read().splitlines()
    _i0 = next(i for i, l in enumerate(_me) if l.startswith('if _BRANCH == "hulan":'))
    _i1 = next(i for i, l in enumerate(_me) if l.startswith('if _BRANCH == "pair":'))
    _body = [l for l in _me[_i0 + 1:_i1] if (not l.strip()) or l.startswith("    ")]
    bh = _types.ModuleType("build_hulan")
    bh.__file__ = os.path.abspath(__file__)
    exec(compile(_textwrap.dedent("\n".join(_body)), "<build_hulan-embedded>", "exec"), bh.__dict__)
    sys.path.insert(0, os.path.join(ROOT, "_work"))
    import paircase_lib as CL        # noqa: E402  （案號三形載體之共器：封面計數與刀・尺同源）
    sys.argv = _ARGV

    TAG = ("_slim" if SLIM else "") + ("_screen" if SCREEN else "")
    TAGL = u"螢幕版" if SCREEN else u"影印版"   # 第437波：檔名固定，精簡與否不見於名
    MERGE = False   # 2026-12-12 令：取消合冊（雙子星大典），兩冊各自成冊；合冊段全部跳過
    MERGED_STEM = u"雙子星合冊_起心動念＋如法推尋_"     # 合冊檔名之唯一法源（產器與覆核尺共此一名）
    COVER_MUST = (chr(0x6B47), chr(0x548C), u"合 冊", u"起心動念", u"如法推尋",
                  u"雙 子 星 大 典")                      # 合冊封面必見之字（產器自證與 pairface 己目同源）
    COVER_EDGE = 45                                      # 封面一字不得越此界（同上，尺不另抄）


    def merged_name(ed):
        return MERGED_STEM + ed + ".pdf"


    def _num_font_path():
        """合冊連續頁碼之字型檔（只需十個數字）：Times → Arial → None。"""
        win = os.environ.get("WINDIR", r"C:\Windows")
        for n in ("times.ttf", "arial.ttf"):
            p = os.path.join(win, "Fonts", n)
            if os.path.isfile(p):
                return p
        return None


    def layout_pad(n1):
        """卷一有 n1 頁時，隔頁之前是否須補一空白頁。
        封面 1＋卷一 n1 → 隔頁之首落 0-based (1+n1)；隔頁須自 recto（1-based 奇）起，
        故 (1+n1) 為奇時先補一白；隔頁占 recto＋verso 兩頁，卷二遂自次一 recto 起。"""
        return 1 if (1 + n1) % 2 == 1 else 0


    def cjk_font(pg, kind="serif", tag="pf"):
        """把系統中文字型檔**嵌入**本頁，回其字型名。
        合冊封面與合璧說明是 pymupdf 直畫之頁，舊用內建 `china-s`／`china-ss`——PyMuPDF 之 CJK
        內建字型**不嵌入**（`get_page_fonts` 之 ext='n/a'），換檢視器即整頁隱形（外路實測：只見
        兩方框與數字，文字層俱在而畫不出）。故一律取字型檔，嵌入後方繪。"""
        win = os.environ.get("WINDIR", r"C:\Windows")
        cands = ("mingliu.ttc", "simsun.ttc") if kind == "serif" else ("msjh.ttc", "msyh.ttc")
        for n in cands:
            p = os.path.join(win, "Fonts", n)
            if os.path.isfile(p):
                nm = tag + ("s" if kind == "serif" else "h")
                pg.insert_font(fontname=nm, fontfile=p)
                return nm
        raise SystemExit(u"找不到可嵌入之中文字型檔（%s）——直畫之封面將成隱形字"
                         % u"／".join(cands))

    cn = bh._cn

    _HAN = "〇一二三四五六七八九十百"
    RE_PIAN = re.compile(r"^#{1,6}\s*(第[%s]+篇[:：].*)$" % _HAN)
    RE_ZHANG = re.compile(r"^#{1,6}\s*(第[%s]+章[　 ].*)$" % _HAN)
    RE_JIE = re.compile(r"^#{1,6}\s*(第[%s]+節[　 ].*)$" % _HAN)
    RE_END = re.compile(r"^#{1,6}\s*(終卷[　 ].*)$")
    RE_CARD = re.compile(r"^#{1,6}\s*#{0,0}[【\[]?(?:制度)?案[卷例]")


    TXT_PIAN = re.compile(r"^[【]?第[%s]+篇[:：]" % _HAN)   # 卷四篇題帶【】前綴，亦可計
    TXT_ZHANG = re.compile(r"^第[%s]+章[　 ]" % _HAN)
    TXT_CARD = re.compile(r"^[【\[](?:制度)?案卷\s*[0-9]{2}")
    TXT_SUBCARD = re.compile(r"^[【\[]子案\s*[0-9]{2}")


    def remap(lines):
        """篇→H1・章→H2・節→H3・款→H4・目→H5；圍欄內之『#』是框線圖，不動。"""
        out, fence, log = [], False, {"篇": 0, "章": 0, "節": 0, "款": 0, "目": 0, "終卷": 0}
        for l in lines:
            if re.match(r"^\s*```", l):
                fence = not fence
                out.append(l)
                continue
            if fence or not l.startswith("#"):
                out.append(l)
                continue
            s = l.strip()
            for rx, lv, key in ((RE_PIAN, 1, "篇"), (RE_ZHANG, 2, "章"), (RE_JIE, 3, "節"),
                               (RE_END, 2, "終卷")):
                m = rx.match(s)
                if m:
                    out.append("#" * lv + " " + m.group(1))
                    log[key] += 1
                    break
            else:
                m = re.match(r"^(#{1,6})\s+(.*)$", s)
                if m and len(m.group(1)) >= 4:
                    lv = len(m.group(1))
                    log["款" if lv == 4 else "目"] += 1
                out.append(l)
        return out, log


    def outline_pairs(lines):
        """歸一後之標題梯（圍欄內不取），供書籤與封面計數。"""
        out, fence = [], False
        for l in lines:
            if re.match(r"^\s*```", l):
                fence = not fence
                continue
            if fence:
                continue
            m = re.match(r"^(#{1,6})\s+(\S.*)$", l.strip())
            if m:
                t = re.sub(r"[*`]", "", m.group(2)).strip()
                if t.startswith(u"【全書標準總目錄"):
                    continue          # 目錄頁自身之題：不入梯、不入書籤（印面另立「目　　錄」）
                out.append((len(m.group(1)), t))
        return out


    def cover_of(cfg, counts):
        """兩冊之專封面：同一骨架，四處相異——①眉標卷次 ②一字心印方印（歇／和，各出本卷終局之字）
        ③框線之制（卷一雙細線／卷二外粗內虛）④分隔帶（double 線／實夾線）。另立『姊妹篇＝卷N』互認一行，
        單頁在手即知為兩冊之哪一冊。純邊框與文字，不恃底色（無頭 Chromium 未開 print-background）。"""
        return """<section id="print-cover" class="cov pcov pcov-%s">
      <div class="pcov-out"><div class="pcov-in">
        <p class="pcov-vol">%s・%s</p>
        <div class="pcov-seal"><span>%s</span></div>
        <p class="pcov-sealtag">本冊要旨印</p>
        <p class="pcov-sutra">大正藏第一四二八號・四分律</p>
        <p class="pcov-title">%s</p>
        <p class="pcov-sub">%s</p>
        <div class="pcov-band"></div>
        <p class="pcov-motto">%s<br />%s</p>
        <p class="pcov-twin">《無事的法度》五正冊：第一冊《防非衛性》『護』・第二冊《起心動念》『歇』・第三冊《如法推尋》『和』</p>
        <p class="pcov-twin">第四冊《隨方應行》『行』・第五冊《轉譯與爭議》　｜　另設總附錄工具別冊一冊</p>
        <p class="pcov-foot">第一版・%s</p>
        <p class="pcov-slim">%s</p>
      </div></div>
    </section>
    """ % (cfg["frame"], cfg["vol"], cfg["vol_cn"], cfg["seal"], cfg["short"], cfg["subtitle"],
           cfg["motto1"], cfg["motto2"], TAGL,
           (u"正文修持節本（不含四篇文獻與檢索附錄）" if SLIM else u""))


    BOOKS = [
        dict(key="1", short=u"起心動念",
             file=u"原稿/卷二_起心動念：四分律的心智顯微鏡與唯識解剖.txt",
             subtitle=u"四分律的心智顯微鏡與唯識解剖", subtitle2=u"心法卷·心智現象學",
             motto1=u"修己之鏡，非量人之尺　平日但持三十二字",
             motto2=u"臨事唯照起心動念　鏡不照人，專照己心",
             out=u"卷二_起心動念_四分律的心智顯微鏡與唯識解剖_",
             sister=u"如法推尋",
             vol=u"第 二 冊", vol_cn=u"心 法 卷", seal=chr(0x6B47),          # 歇
             sister_vol=u"卷 三", sister_cn=u"法 制 卷", sister_seal=chr(0x548C),  # 和
             frame="a",
             part=re.compile(u"第[一二三四五六七八九十]+篇[:：]")),
        dict(key="2", short=u"如法推尋",
             file=u"原稿/卷三_如法推尋：僧伽自治、程序審理與過失修復.txt",
             subtitle=u"僧伽自治、程序審理與過失修復", subtitle2=u"法制卷·制度憲政學",
             motto1=u"權力有界，程序不偏；過失有階，歸復有途",
             motto2=u"案結諍平，法架自捨；正法久住，僧團和合",
             out=u"卷三_如法推尋_僧伽自治程序審理與過失修復_",
             sister=u"起心動念",
             vol=u"第 三 冊", vol_cn=u"法 制 卷", seal=chr(0x548C),          # 和
             sister_vol=u"卷 二", sister_cn=u"心 法 卷", sister_seal=chr(0x6B47),  # 歇
             frame="b",
             part=re.compile(u"第[一二三四五六七八九十]+篇[:：]")),
        # 卷四：第463波起不再另立 build_juan4.py，與兩冊共用本產器。
        # 篇／章／節結構與卷二卷三同（篇 H1・章 H2・節 H3），remap 與目錄生成器直接通用。
        dict(key="3", short=u"隨方應行",
             file=u"原稿/卷四_隨方應行：現代戒律持守與當代道場治理.txt",
             subtitle=u"現代戒律持守與當代道場治理", subtitle2=u"行持卷·當代治理學",
             motto1=u"隨方毘尼，不增不減；開遮持犯，皆有軌則",
             motto2=u"根本不可動，形式可隨方；護法與護生，兩得其宜",
             out=u"卷四_隨方應行_現代戒律持守與當代道場治理_",
             sister=u"如法推尋",
             vol=u"第 四 冊", vol_cn=u"行 持 卷", seal=chr(0x884C),          # 行
             sister_vol=u"卷 三", sister_cn=u"法 制 卷", sister_seal=chr(0x548C),  # 和
             frame="a",
             part=re.compile(u"第[一二三四五六七八九十]+篇[:：]")),
    ]

    b38.PRINT_CSS = b38.PRINT_CSS + (
        "\n/* 雙子星兩冊之形制歸一：章（H2）另起一頁；篇 Banner 不獨佔一頁 */\n"
        "h2 { break-before: page; }\n"
        ".part-open + h2 { break-before: avoid; }\n"
        # 第482波：封面後至目錄前之卷首前置標題（眉標／書名頁／題詞／自序／凡例）
        # 以 .fm-flow 令 break-before:avoid，連續排不逐題起新頁；仿 hulan 分支
        # mark_front_flow()。specificity 勝過通則 h1/h2 之 break-before:page，
        # 目錄與正文界線不變。根治卷二 p2/p3、卷三 p2、卷四 p2/3/4 近空頁。
        "h1.fm-flow, h2.fm-flow { break-before: avoid; margin-top: .7em; }\n"
        ".part-open { break-after: avoid; }\n"
        "/* 內文 13.2→14pt 後，標題階梯須同步上移（h5 13.4・h4 14.0 本與內文同級或更小），"
        "否則款・目反小於正文。只在本冊覆寫，不改護欄共用之 build38 基准。*/\n"
        "h3 { font-size: 16.2pt; }\n"
        "h4 { font-size: 15.4pt; }\n"
        "h5, h6 { font-size: 14.8pt; }\n"
        "h1 + p { font-size: 14pt; }\n"
        "table { font-size: 12.8pt; }\n"
        "pre { font-size: 12.2pt; }\n"
        "/* 框線圖之等寬：外路 qf2 第四報告疑 pre 之字型混用致圖錯位，實測不然——\n"
        "   bh.pre_wide_span 已將圍欄內 CJK 出字定為 1.1em，Consolas 之 ASCII 為 0.55em，\n"
        "   恰成 2:1 之格，正合圖所設。改以 MingLiU／NSimSun 居首反令列印整體縮至 0.818\n"
        "   （實測：179 頁→131 頁、正文 13.74pt→11.24pt），故仍舊制，不遷就報告。*/\n"
        "/* 一字心印（原 TeX display math・產物層化）*/\n"
        ".onechar { text-align: center; font-weight: 700; letter-spacing: .18em;"
        " margin: 1.5em 0 1.1em; }\n"
        "/* 頁碼口徑歸一：兩冊卷首已印絕對阿拉伯頁（五十輪定案之延伸），目錄頁不得中途改羅馬，"
        "故覆寫 print38.css 之 `page: toc`——目錄所報之號須與頁腳所印者同形。*/\n"
        ".toc-lead { page: auto; }\n"
        "/* 目錄長條折行之續行：貼緊前一行、無多餘間隔（折行保字級，不縮字）*/\n"
        ".toc-cont { line-height: 1.12; margin: 0 0 -.18em; }\n"
        "/* 同一條目之折行須同頁，末行不得孤懸一字（149 波：案卷 104／105／109）*/\n"
        ".toc-entry { break-inside: avoid; page-break-inside: avoid; }\n"
        "/* 標題不落頁底：節／卡之題與其下第一塊同頁（外路第十六報告：案卷卡之題與引文孤立\n"
        "   頁底而正文全在次頁）；表圖之題同法，不與其表分家。惟 .part-open 已另有其制。*/\n"
        "h3, h4, h5 { break-after: avoid; }\n"
        ".cap { break-after: avoid; }   /* 表圖之題（產器標記），不與其表分家；引文塊之首段不在此列 */\n"
        ".keep { break-inside: avoid; }\n"
        "/* ── 雙子星專封面：兩冊同一骨架，四處相異（眉標卷次・一字心印方印・框線之制・分隔帶）"
        "＋姊妹互認一行。純邊框與文字，不恃底色。── */\n"
        ".pcov { width: 210mm; height: 296.6mm; padding: 16mm 18mm 18mm; }\n"
        ".pcov-out { box-sizing: border-box; width: 100%; height: 100%;"
        " border: 2.4px solid #000; padding: 2.2mm; }\n"
        ".pcov-in { box-sizing: border-box; width: 100%; height: 100%; border: 1px solid #000;"
        " display: flex; flex-direction: column; align-items: center; justify-content: center;"
        " text-align: center; padding: 6mm 5mm; }\n"
        ".pcov-b .pcov-in { border: 1px dashed #000; }\n"
        ".pcov-series { font-size: 10.5pt; letter-spacing: .52em; text-indent: .52em;"
        " color: #333; margin: 0; }\n"
        ".pcov-vol { font-family: \"MingLiU\", \"PMingLiU\", serif; font-weight: 700; font-size: 15pt;"
        " letter-spacing: .3em; text-indent: .3em; color: #000; margin: 3.4mm 0 7mm; }\n"
        ".pcov-seal { box-sizing: border-box; width: 27mm; height: 27mm; border: 2.4px solid #000;"
        " display: flex; align-items: center; justify-content: center; margin: 0 0 2.6mm; }\n"
        ".pcov-seal span { font-family: \"MingLiU\", \"PMingLiU\", serif; font-size: 46pt;"
        " line-height: 1; font-weight: 600; color: #000; }\n"
        ".pcov-sealtag { font-size: 9.5pt; letter-spacing: .26em; text-indent: .26em;"
        " color: #555; margin: 0 0 8mm; }\n"
        ".pcov-sutra { font-size: 10.5pt; letter-spacing: .3em; text-indent: .3em;"
        " color: #444; margin: 0; }\n"
        ".pcov-title { font-family: \"MingLiU\", \"PMingLiU\", serif; font-size: 33pt;"
        " font-weight: 600; letter-spacing: .22em; text-indent: .22em; line-height: 1.25;"
        " color: #000; margin: 4.5mm 0 0; }\n"
        ".pcov-sub { font-size: 12.5pt; letter-spacing: .1em; color: #222; margin: 3.2mm 0 0;"
        " line-height: 1.7; }\n"
        ".pcov-band { width: 58mm; height: 0; border-top: 3px double #000; margin: 8mm auto; }\n"
        ".pcov-b .pcov-band { height: 2.6mm; border-top: 2px solid #000;"
        " border-bottom: 1px solid #000; }\n"
        ".pcov-motto { font-family: \"MingLiU\", \"PMingLiU\", serif; font-size: 13pt;"
        " line-height: 2; letter-spacing: .12em; text-indent: .12em; color: #000;"
        " font-weight: 600; margin: 0; }\n"
        ".pcov-count { font-size: 10.5pt; letter-spacing: .18em; text-indent: 0;"
        " text-align: center; color: #444; margin: 5mm 0 0; }\n"
        ".pcov-twin { font-size: 10.5pt; letter-spacing: .08em; color: #111; margin: 9mm 0 0;"
        " text-align: center; border-top: 1px solid #999; padding-top: 3.4mm; }"
        " .pcov-twin + .pcov-twin { border-top: none; margin-top: 2.4mm; padding-top: 0; }\n"
        ".pcov-foot { font-size: 10pt; letter-spacing: .16em; text-indent: 0;"
        " text-align: center; color: #555; margin: 6mm 0 0; }\n"
    )


    def demath(lines):
        """兩冊卷末之『一字心印』以 TeX display math 出之（$$\\Huge \\text{「 歇 」}$$）——
        無頭列印不載 MathJax，紙上會見原式。印面不需公式，故於產物層化為置中大字之 HTML 塊。"""
        out, done, dollar, fence = [], 0, [], False
        for k, l in enumerate(lines, 1):
            if re.match(r"^\s*```", l):
                fence = not fence
                out.append(l)
                continue
            if fence:
                out.append(l)
                continue
            m = re.match(r"^\s*\$\$(.+?)\$\$\s*$", l)
            if m:
                body = m.group(1)
                inner = "".join(re.findall(r"\\text\{([^}]*)\}", body)) or \
                    re.sub(r"\\[a-zA-Z]+|[{}$\\]", "", body).strip()
                size = "34pt" if "huge" in body.lower() else "24pt"
                out.append(u'<p class="onechar" style="font-size:%s">%s</p>' % (size, inner))
                done += 1
                continue
            if "$" in l:
                dollar.append((k, l.strip()[:44]))
            out.append(l)
        return out, done, dollar


    def audit_headings(md_path, html_path):
        """同 build38 之產物自證，唯加一事：pandoc 之 smart 擴將直撇號『'』排成曲撇『’』，
        舊比對不折此異體，遂以『DON'Ts』對『DON’Ts』報假漏失（本冊第十四章兩題親踩）。
        折異體而不放寬其餘——題文仍須同級、仍須在冊。"""
        from html import unescape

        def norm(s):
            s = unescape(re.sub(r"<[^>]+>", "", s))
            s = re.sub(u"[\\u2018\\u2019\\u02bc']", "'", s)
            s = re.sub(u"[\\u201c\\u201d]", '"', s)
            s = s.replace(u"\ufe0e", "").replace(u"\ufe0f", "")  # pandoc 為箭號補之文字變體選擇符
            return re.sub(r"\s+", "", s).replace("*", "").replace("`", "")

        pool = {}
        for m in re.finditer(r"<h([1-6])(\s[^>]*)?>(.*?)</h\1>",
                             open(html_path, encoding="utf-8").read(), re.S | re.I):
            pool.setdefault(int(m.group(1)), []).append(norm(m.group(3)))
        fence, bad, nmd = False, [], 0
        lines = open(md_path, encoding="utf-8").read().replace("\r\n", "\n").split("\n")
        for i, l in enumerate(lines):
            if re.match(r"^\s*(```|~~~)", l):
                fence = not fence
                continue
            if fence:
                continue
            m = re.match(r"^(#{1,6})\s+(\S.*)$", l.strip())
            if not m:
                continue
            nmd += 1
            lv, t = len(m.group(1)), norm(m.group(2))
            if not any(t in x for x in pool.get(lv, [])):
                bad.append(u"L%d(h%d)%s" % (i + 1, lv, t[:22]))
        if bad:
            raise SystemExit(u"HTML 標題漏失 %d 處：%s｜疑為 pandoc 表格吞區" % (len(bad), u"；".join(bad[:6])))
        print(u"  標題覆核：源 %d 行俱化為同級元素（撇號異體已折）・册內 h1..h6 = %s"
              % (nmd, [len(pool.get(k, [])) for k in range(1, 7)]))


    b38.audit_headings = audit_headings        # 兩冊之標題覆核取折異體之口徑（不改 build38 在役件）

    # ── 目錄頁碼：法源一本（正文標題），頁碼在產物層反查印面後注入 ──────────────
    TOC_HEAD = re.compile(u"^#{1,2}\\s*【全書(?:標準總|詳細)目錄")   # 卷四「全書詳細目錄（二十章定本）」亦入此錨
    b38.skip_in_toc = lambda lvl, title: str(title).startswith(
        (u"【全書五篇二十章結構全貌圖", u"【全書四篇十二章結構全貌圖", u"【全書標準總目錄", u"【全書詳細目錄", u"目　　錄",
         # 卷二新稿之卷首提撕與篇導航：作者目錄不入帳（章末指針仍入）
         u"【章首提撕", u"【第四篇導航", u"【第五篇開卷導語", u"【檢索對照指針",
         # 卷四每章末尾重複之『本章實踐檢核表』（18 處同名）不入全書目錄，免去重後虛號
         u"一、本章實踐檢核表", u"二、本章實踐檢核表", u"三、本章實踐檢核表",
         u"四、本章實踐檢核表", u"五、本章實踐檢核表", u"六、本章實踐檢核表",
         u"七、本章實踐檢核表", u"八、本章實踐檢核表", u"九、本章實踐檢核表"))
    CARD_T = re.compile(u"[【\\[](?:制度)?(?:案卷|子案)")

    # ── 目錄行覆寫：長條**折行**，不縮字 ────────────────────────────────────────
    # build38.toc_line 遇超長條目即按比例縮字，本冊三條案卷卡遂排成 9.3／10.0／10.4pt，
    # 破其自報之下限 10.5（第十四波實測）。目錄之細字仍是印面之細字，往册已結之
    # 『細字一案』同一病根，故治在產生器（折行保級），不治在閾值（把下限放低即自欺）。
    TOC_BRK = u"：、（，；—|"          # 折點候選：語意界，切後各自成讀
    TOC_NB = u"（『「《〈〔【"           # 行末禁則：開括號、開引號不作行末（折於其後即成孤懸）
    TOC_TAIL_DOT = 3                  # 末行至少三點，否則頁碼貼死標題
    TOC_MAX_LINES = 3                 # 一條最多三行；仍不合者如實交舊路縮字並報警
    _toc_line_orig = b38.toc_line
    TOC_SPLIT = []                            # 折行之條目（管轄自印，不靜默）


    def toc_line_split(lvl, title, page):
        label = b38.TOC_LABEL.get(lvl, u"　　　　")
        base = b38.TOC_BASE_SIZE.get(lvl, 12.0)
        bold = (lvl == 1)
        size = base * b38.PDF_PT_SCALE
        room = b38.toc_room(lvl)
        dot_w = b38.TOC_DOT_EM * b38.TOC_LINE_SIZE * b38.PDF_PT_SCALE
        pg = str(page) if page else ""
        tail = b38._wpt(pg + " ", b38.TOC_LINE_SIZE * b38.PDF_PT_SCALE) if pg else 0.0
        budget = room - tail - TOC_TAIL_DOT * dot_w        # 末行『標題』可排之寬

        def w(s):
            return b38._wpt(label + s, size, bold)

        def pack(t, left):
            if w(t) <= budget:
                return [t]
            if left == 1:
                return None
            for i in [k for k, c in enumerate(t)
                      if c in TOC_BRK and c not in TOC_NB and k < len(t) - 2][::-1]:
                if w(t[:i + 1]) <= room:
                    r = pack(t[i + 1:], left - 1)
                    if r:
                        return [t[:i + 1]] + r
            return None

        parts = None
        if pg and w(title) > budget:
            parts = pack(title, TOC_MAX_LINES)
            if parts and len(parts) == 1:
                parts = None                             # 舊路已足，不必折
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
        return '<div class="toc-entry">\n' + "\n".join(out) + '\n</div>'


    b38.toc_line = toc_line_split


    def toc_entries(hds):
        """條目＝篇(H1)・章(H2)・節(H3)＋案卷卡（H3/H4，卡名含【案卷】者）；款目一律歸三級。
        目錄頁自身之題（【全書標準總目錄】）不入帳——否則印成無頁碼之孤兒行。"""
        hs = [(min(lv, 3), t, 0) for lv, t in hds
              if (lv <= 3 or (lv == 4 and CARD_T.search(t)))
              and not t.strip().startswith((u"【全書標準總目錄", u"【全書詳細目錄"))
              # 卷四每章末重複之『本章實踐檢核表』（18 處同名）：入目錄必被去重加（之N），
              # 而 entry_map 以帶後綴之顯示名求不带後綴之頁池 → 必生虛號。此等小節本非全書目錄所收，源頭濾除。
              # 唯第十九章「第四節　本章實踐檢核表」名稱唯一（他章皆作「一、～九、」），放行以補目錄第三節→第五節之斷號。
              and not ('本章實踐檢核表' in t and not t.strip().startswith(u"第四節　本章實踐檢核表"))]
        return b38.prepare_toc_entries(hs)



    def fold(s):
        """標題在冊上之可比形：去粗體／反引號、摺平所有空白、撇號與引號之曲直折為一形
        （pandoc 之 smart 擴將 DON'Ts 排成 DON’Ts，不折即生假失指）。"""
        s = re.sub(r"[*`]", "", s)
        s = re.sub(u"[\\u2018\\u2019\\u02bc]", "'", s)
        s = re.sub(u"[\\u201c\\u201d]", '"', s)
        return re.sub(r"\s+", "", s)


    DOT_ROW = re.compile(r"\.{3,}\s*[0-9]{1,4}\s*$")


    def toc_pages_of(doc):
        """目錄所在頁：帶點線頁碼之行密集者（目錄頁含全書標題，不得充當標題之實頁）。"""
        out = set()
        for p in range(doc.page_count):
            lines = [l.strip() for l in doc[p].get_text().split("\n") if l.strip()]
            if sum(1 for l in lines if DOT_ROW.search(l)) >= 5:
                out.add(p + 1)
        return out


    HEAD_MIN_PT = 14.2          # 內文改 14pt 後實測正文約 13.79pt；H5 約 14.58・H4 15.17・H3 15.96・H2 17.86・篇題 23


    def locate(doc, heads, skip=()):
        """標題在**已印出之冊**中定物理頁：單調游標＋**逐行**立尺（行首＋字級下限）。
        舊法以全頁摺平字串求『包含』——正文之預告句『【第三章 衡平動機…】。』與真標題同形，
        遂先於真標題被逮（外路實測：目錄第三章印 26・H2 實在 27）。今以行為單位：行首須為
        標題（摺平後之前綴）且該行字級 ≥ 14.2pt，正文之提稱句（約 13.79pt）自不入；五級以下
        （款・目）字級近正文，仍用舊法之全頁比對，免書籤漏收。
        `skip` 為目錄頁集——目錄行內含全書標題，不擯之則『自序』等卷首之題會誤指目錄自己那頁。"""
        txt, rows = [], []
        for i in range(doc.page_count):
            txt.append(fold(doc[i].get_text()))
            if (i + 1) in skip:
                rows.append(None)
                continue
            ls = []
            for b in doc[i].get_text("dict")["blocks"]:
                for ln in b.get("lines", []):
                    s = "".join(sp["text"] for sp in ln["spans"])
                    if s.strip():
                        ls.append((fold(s), max(sp["size"] for sp in ln["spans"])))
            rows.append(ls)
        got, cur, miss, pm = [], 0, [], {}
        for lv, t in heads:
            f = fold(t)
            hit = None
            for p in list(range(cur, len(rows))) + list(range(0, cur)):   # 先游標之後，再回頭
                if rows[p] is None or not f:
                    continue
                if lv <= 4:
                    # 行首之判須『往返』：整題見於一行，或該行是題之首段（標題折行）。
                    # 只取前 14 字作前綴則『…（篇·上）』與『…（篇·下）』相搶（實測：二籤同指 147）。
                    hit_ok = any(sz >= HEAD_MIN_PT and
                                 (lt.startswith(f) or (f.startswith(lt) and len(lt) >= 12))
                                 for lt, sz in rows[p])
                else:
                    hit_ok = f in txt[p]
                if hit_ok:
                    hit = p + 1
                    break
            if hit is None:
                miss.append(t[:22])
                continue
            cur = hit - 1
            got.append((lv, t, hit))
            pm.setdefault(f, []).append(hit)
        fixed, prev = [], 0
        for lv, t, pg in got:
            lv = min(lv, 4)
            if not fixed:
                lv = 1
            elif lv > prev + 1:
                lv = prev + 1
            fixed.append([lv, t[:80], pg])
            prev = lv
        return fixed, miss, pm


    def entry_map(entries, pm):
        """目錄條目 → 印面實頁：按文取號，同名者依出現之序 consumption（不重複指同一頁）。"""
        use, out, lost = {}, {}, []
        for lv, disp, key in entries:
            k = fold(disp)
            i = use.get(k, 0)
            seq = pm.get(k) or []
            if i < len(seq):
                out[key] = seq[i]
                use[k] = i + 1
            else:
                lost.append(disp)
        return out, lost



    def pair_tighten():
        """印前兩事（本冊之制）：
        ①篇扉頁不獨佔一頁——`.part-open + h2{break-before:avoid}` 原被 H1 與 H2 之間的一枚
          `<hr/>` 隔斷（選擇器要求相鄰兄弟），遂使每篇之首頁只印一行篇名；今去其 hr。
        ②表圖之題——只給「緊接 <table> 之題」掛 .cap；舊法以 `blockquote > p:first-child`
          一概而論，凡引文塊之首段近頁底即整塊推次頁，是為大段空白之源（實測 p53 空 352pt）。
        """
        h = io.open(bh.FINAL, encoding="utf-8").read()
        n0 = h
        n1 = h.count("</h1>" + chr(10) + "<hr />")
        h = h.replace("</h1>" + chr(10) + "<hr />", "</h1>")
        ls = h.split(chr(10))
        ncap = 0
        for i in range(1, len(ls)):
            if (ls[i].lstrip().startswith("<table") and ls[i - 1].startswith("<p><strong>【")
                    and ls[i - 1].rstrip().endswith("</strong></p>")):
                ls[i - 1] = '<p class="cap">' + ls[i - 1][3:]
                ncap += 1
        h = chr(10).join(ls)
        if h != n0:
            io.open(bh.FINAL, "w", encoding="utf-8").write(h)
        print("  印前收緊：去篇後 hr %d 處・表圖之題掛 .cap %d 枚" % (n1, ncap))


    def mark_pair_front_flow():
        """封面後、目錄前之卷首 H1/H2 掛 .fm-flow，令連續排不逐題起新頁。
        仿 hulan 分支 mark_front_flow()，正本一字不動；僅於 HTML 產物層標類。
        封面 break-after:page 仍保證卷首居 p2 首，目錄 H1 仍另起新頁。"""
        html = io.open(b38.FINAL, encoding="utf-8").read()
        a = html.find(u"</section>")          # 專封面終
        b = html.find(u"<!--TOC-A-->")        # 目錄起始
        assert a >= 0 and b > a, u"卷首定位失敗：封面／目錄錨不見"
        def tag(m):
            head = m.group(1)
            if 'class="' in head:
                head = head.replace('class="', 'class="fm-flow ', 1)
            else:
                head = head[:-1].rstrip() + ' class="fm-flow">'
            return head + m.group(3) + m.group(4)
        seg, n = re.subn(r"(?s)(<h([12])\b[^>]*>)(.*?)(</h\2>)", tag, html[a:b])
        io.open(b38.FINAL, "w", encoding="utf-8").write(html[:a] + seg + html[b:])
        print("卷首前置標題掛 .fm-flow：%d 枚（與扉頁同頁連續排）" % n)


    def build(cfg):
        src = os.path.join(ROOT, cfg["file"])
        if not os.path.isfile(src):
            raise SystemExit("找不到來源檔：%s" % src)
        raw = io.open(src, encoding="utf-8-sig").read()
        lines = raw.replace("\r\n", "\n").split("\n")
        # ── 目錄塊先行摘除（2026-12-12）：源檔之 markdown 目錄塊不入 remap／標題梯。
        # 卷二新稿之目錄條目作 `### 第一篇：…`，若先經 remap，RE_PIAN（#{1,6}）會把它誤升
        # 為 H1：目錄塊遂只削至該行（21 行而非 217 行），篇題在梯中重複，目錄生成虛號
        # 「（之2）」而印面求之不得。故摘除須在 remap 之前；佔位與條目數仍由下方原邏輯處理。
        # 第399波：此步並須先於精簡本削附錄——目錄內之 `### 附錄一…` 曾先被削附錄 regex
        # 命中（L169），致 4,000 餘行正文一併截去而精簡本只剩 6 頁。
        toc_block = None
        _itoc = next((k for k, l in enumerate(lines) if TOC_HEAD.match(l)), None)
        if _itoc is not None:
            _jtoc = next((k for k in range(_itoc + 1, len(lines))
                          if re.match(r"^#\s+\S", lines[k])), len(lines))
            toc_block = lines[_itoc:_jtoc]
            lines = lines[:_itoc] + lines[_jtoc:]
        if SLIM:
            # 第437波：兩冊各自刪附錄（自『附錄一』起至檔尾）。目錄由正文標題動態生成，
            # 刪正文即同步，不另削目錄項。舊制「卷二用完整影印版、只削卷三」已廢。
            k = next((i for i, l in enumerate(lines)
                      if re.match(u"^#{1,6}\\s*附錄[一二三四五六七八九十]", l)), None)
            if k is None:
                raise SystemExit(u"精簡本：找不到附錄起始——不敢截")
            print(u"  精簡本：削附錄 %d 行（自 L%d 起）" % (len(lines) - k, k + 1))
            lines = lines[:k]
        n_src = len(lines)
        lines, log = remap(lines)
        # ── 導言／提撕入目（2026-12-10 裁定）：正本引框升 H3，正本一字不動。
        # 僅卷一為之；卷二章首提撕另有 skip_in_toc 之制，不與此混。
        def _promote_lead(lines):
            if cfg.get("key") != "1":
                return lines, 0
            out, n = [], 0
            # 兩形：引框 `> **【…導言／提撕…】**`（15 處）與章八之裸行（1 處）；
            # 正本一字不動，只在產物層升 H3，使目錄與書籤收錄。
            rx = re.compile(r"^> \*\*【([^】]*?(?:導言|提撕)[^】]*?)】\*\*\s*$")
            rx_bare = re.compile(r"^【([^】]*?(?:導言|提撕)[^】]*?)】\s*$")
            for l in lines:
                m = rx.match(l) or rx_bare.match(l)
                if m:
                    out.append(u"### 【%s】" % m.group(1))
                    n += 1
                else:
                    out.append(l)
            return out, n
        lines, n_promote = _promote_lead(lines)
        if cfg.get("key") == "1":
            # 第479波：附錄三末尾兩元件在正本為引用框／H4 非案卷卡，原不入動態目錄；
            # 產物層升 H3 使目錄（p.15）與書籤收錄，正本一字不動。
            _app3 = {
                u"> **〔單冊速查：本冊提及之程序三組要目〕**  ": u"### 〔單冊速查：本冊提及之程序三組要目〕",
                u"#### 【易混同詞辨義簡表】": u"### 【易混同詞辨義簡表】",
            }
            lines = [_app3.get(l, l) for l in lines]
        if n_promote:
            print(u"  導言／提撕入目：產物層升 %d 處為 H3（正本未動）" % n_promote)
        lines, n_math, dollar = demath(lines)
        heads = outline_pairs(lines)
        # 案之戶口一以共器 paircase_lib 定義（刀・尺・產生器三處同取，名單勿兩抄）：
        #   『卡』=【案卷 NN】之標題數（雙聯合一卡）；『案』=其案號（雙聯各計）＋子案（帶字母者各計一）
        card_titles = [t for lv, t in heads if lv >= 3 and TXT_CARD.match(t.strip())]
        sub_titles = [t for lv, t in heads if lv >= 3 and TXT_SUBCARD.match(t.strip())]

        def _sub(t):
            return bool(CL.SUB.search(t))

        nums = {int(x) for t in card_titles if not _sub(t)
                for x in re.findall(r"\d{2,3}", t.split("】")[0])}
        # 子案二形：卷一之【子案 NN】；卷二之【制度案卷 81A】（附於雙聯案後）。
        nsub = len(sub_titles) + sum(1 for t in card_titles if _sub(t))
        n_case = len(nums)                  # 案卷卡所涵之案號（雙聯各計）
        # 專題之數取 H4 之實目（〔專題 NN〕，含 12B 之字母號）——舊法數【專題 NN：】之列舉行，
        # 該列舉無 12B，故封面恆作『十五 則』而章題作『十六則』，兩處打架（外路第三十二報告）。
        topics = {t for lv, t in heads
                  if lv == 4 and re.match(u"〔專題\\s*[0-9]{2}[A-Z]?〕", t.strip())}
        modern = {int(x) for x in re.findall(r"〔案例\s*現(\d{2})〕", raw)}
        pian = sum(1 for lv, t in heads if lv == 1 and TXT_PIAN.match(t))
        zhang = sum(1 for lv, t in heads if lv == 2 and TXT_ZHANG.match(t))
        counts = dict(pian=pian, zhang=zhang, cases=n_case, ncard=len(card_titles),
                      nsub=nsub, topics=len(topics), modern=len(modern))
        capbits = []
        if counts["ncard"]:
            capbits.append(u"案卷 %s 卡・%s 案" % (cn(counts["ncard"]), cn(counts["cases"])))
        if counts.get("nsub"):
            capbits.append(u"子案 %s 張" % cn(counts["nsub"]))
        if counts["topics"]:
            capbits.append(u"調部專題 %s 則" % cn(counts["topics"]))
        if counts["modern"]:
            capbits.append(u"現代五境 %s 則" % cn(counts["modern"]))
        counts["cap"] = u"・".join(capbits) or u"案卷俱在章中"
        counts["pian_c"] = u"%s篇" % cn(pian)
        counts["zhang_c"] = u"%s章" % cn(zhang)
        print("\n" + "=" * 72)
        print("■ %s｜%s" % (cfg["short"], cfg["file"]))
        print("  形制歸一：篇 %d・章 %d・節 %d・款 %d・目 %d・終卷 %d（源 %d 行）"
              % (log["篇"], log["章"], log["節"], log["款"], log["目"], log["終卷"], n_src))
        print("  封面計數（自正文取）：%s・%s・%s" % (counts["pian_c"], counts["zhang_c"], counts["cap"]))
        print("  標題梯共 %d 枚（H1 %d・H2 %d・H3 %d・H4 %d・H5 %d）"
              % (len(heads), *[sum(1 for lv, _ in heads if lv == k) for k in (1, 2, 3, 4, 5)]))
        print("  公式化印：display math %d 塊轉置中大字・殘留 $ 之行 %d" % (n_math, len(dollar)))
        for k, s in dollar[:4]:
            print("       · L%d「%s」" % (k, s))
        if DRY:
            print("  （--dry：不出冊）")
            return
        stem = cfg["out"] + TAGL
        md = os.path.join(HERE, "pair_%s%s.md" % (cfg["key"], TAG))
        html = os.path.join(HERE, "pair_%s%s.html" % (cfg["key"], TAG))
        final = os.path.join(HERE, "final_pair%s%s.html" % (cfg["key"], TAG))
        pdf = os.path.join(INTER, "pair%s%s.pdf" % (cfg["key"], TAG))
        pdf_out = os.path.join(PDFDIR, stem + ".pdf")

        # 目錄：正本之 markdown 目錄塊不再入印（頁碼須自印面反查，唯產物層能給），
        # 今改由 build38 之點線目錄生成器接手——法源仍是正文標題，不另抄名單。
        entries = toc_entries(heads)
        if toc_block is not None:
            i = min(_itoc, len(lines))
            lines.insert(i, u"<!--TOC-PLACEHOLDER-->\n")
            if i > 0 and lines[i - 1].strip():
                lines.insert(i, u"")
            print("  產物層換目錄：削 markdown 目錄塊 %d 行，佔位立於 L%d・目錄條目 %d 條"
                  % (len(toc_block), i + 1, len(entries)))
        else:
            i = next((k for k, l in enumerate(lines)
                      if re.match(u"^#\\s*第[一二三四五六七八九十]+篇", l)), None)
            if i is None:
                i = next((k for k, l in enumerate(lines) if l.startswith("## ")), None)
            if i is None:
                raise SystemExit("產物層定位失敗：無篇題亦無 H2 可放目錄佔位")
            lines.insert(i, u"<!--TOC-PLACEHOLDER-->\n")
            if lines[i - 1].strip():
                lines.insert(i, u"")
            print("  目錄佔位居於**正文之前、卷首之後**（源檔無目錄塊）・條目 %d 條" % len(entries))
        n0 = len(lines)
        lines = b38.ensure_blank(lines)
        io.open(md, "w", encoding="utf-8", newline="\n").write("\n".join(lines))
        print("  中介 md：%d 行→%d 行（ensure_blank 補空行 %d）" % (n0, len(lines), len(lines) - n0))

        b38.MD, b38.HTML, b38.FINAL, b38.PDF = md, html, final, pdf
        b38.COVER, b38.EDITION, b38.APPS = cover_of(cfg, counts), u"第一版·" + TAGL, counts["cap"]
        bh.MD, bh.HTML, bh.FINAL, bh.PDF, bh.PDF_OUT = md, html, final, pdf, pdf_out
        bh.PART = cfg["part"]
        meta = {"title": u"%s｜%s｜%s｜%s" % (cfg["short"], cfg["subtitle"], cfg["subtitle2"], TAGL),
                "author": u"編者", "subject": cfg["subtitle2"],
                "keywords": u"四分律；毘奈耶；%s；大正藏 No.1428" % cfg["short"],
                "creator": u"build_pair 管線（沿用 build38 之法源：pandoc → 無頭 Chromium 列印）",
                "producer": u"build_pair"}

        t0 = time.perf_counter()

        def render(rows):
            b38.render_html(rows)
            bh.drop_hr_before_h1()
            bh.mark_part_pages()
            mark_pair_front_flow()
            pair_tighten()
            bh.pre_wide_span()
            bh.svg_fences()
            b38.render_pdf()

        import pymupdf
        MARK = u"<!--TOC-A--><!--TOC-B-->"
        render([MARK])                                       # 佔位先印：此後只改 FINAL 之目錄段，不再生 md
        bh.FENCE_BLOCKS = bh.fence_blocks(lines)
        print("  圍欄段：%d 段入回量" % len(bh.FENCE_BLOCKS))
        bh.refit_pre()                                       # 圍欄字級先定（否則回填後之縮字會挪頁）
        with pymupdf.open(pdf) as d0:
            pages, lost = entry_map(entries, locate(d0, heads)[2])
        for rd in range(6):
            rows = u"\n".join(b38.build_toc_html(entries, {k: str(v) for k, v in pages.items()}))
            html = io.open(bh.FINAL, encoding="utf-8").read()
            html = re.sub(u"(?s)<!--TOC-A-->.*?<!--TOC-B-->",
                          lambda m: u"<!--TOC-A-->" + rows + u"<!--TOC-B-->", html, count=1)
            io.open(bh.FINAL, "w", encoding="utf-8").write(html)
            b38.render_pdf()
            with pymupdf.open(pdf) as d1:
                newp, newlost = entry_map(entries, locate(d1, heads, skip=toc_pages_of(d1))[2])
                np0 = d1.page_count
            if newp == pages:
                lost = newlost
                print("  目錄頁碼：第 %d 回合收斂・入號 %d 條・冊 %d 頁" % (rd + 1, len(pages), np0))
                break
            pages = newp
            lost = newlost
        else:
            print("  ★目錄頁碼達回合上限，末回仍有位移——須查（免『未收斂之綠』）")
        if lost:
            print("  ★目錄未入號 %d 條：%s" % (len(lost), u"、".join(t[:26] for t in lost[:8])))
            raise SystemExit("目錄有虛號，不交付（標題在冊上求不得）")
        if TOC_SPLIT:
            uniq = sorted(set(TOC_SPLIT))          # 收斂各回合皆重排目錄，計數須去重（不然倍報）
            print("  目錄折行：%d 條（保級不縮字）：%s"
                  % (len(uniq), u"、".join(t[:22] for t in uniq[:4])))
            del TOC_SPLIT[:]

        import pymupdf as pm
        d = pm.open(pdf)
        npage = d.page_count
        outline, miss, _pm = locate(d, heads, skip=toc_pages_of(d))
        d.close()
        b38.stamp_pdf(pdf, outline, meta)
        n = bh.deliver()
        b38.stamp_pdf(pdf_out, outline, meta)
        print("  交付：%s｜%d 頁｜%d KB｜大綱 %d 條（定位失敗 %d）｜用時 %d 秒"
              % (os.path.basename(pdf_out), n, os.path.getsize(pdf_out) // 1024,
                 len(outline), len(miss), time.perf_counter() - t0))
        if miss:
            print("    未入大綱：%s" % u"、".join(miss[:8]))
        spine = [t for lv, t in heads if TXT_PIAN.match(t) or TXT_ZHANG.match(t)]
        lost_spine = [t for t in spine if any(t[:10] in m or m in t for m in miss)]
        print("  書籤骨幹（篇＋章）%d 條・未定位 %d 條・全梯命中 %d/%d"
              % (len(spine), len(lost_spine), len(outline), len(heads)))
        if lost_spine:
            raise SystemExit("篇・章之書籤求不得頁（不造數、不靜默）：%s"
                             % u"、".join(x[:16] for x in lost_spine[:6]))
        merge_pdf = pdf_out
        if MERGE and not SCREEN and cfg["key"] == "1":
            # 合冊之封面占一頁，卷一遂落於**偶數**物理頁；而單行本之版心（內 18mm／外 10mm）
            # 是照「頁 1 為 recto」排定的——直接接排，卷一整卷之版心便翻到外側，
            # 跨隔頁時寬邊由左跳到右（卷一末寬左、卷二首寬右），裝訂後接縫對不上。
            # 故另印一份「左右版心互換」者供合冊用：文字與頁數全同，唯版心翻面。
            # 封面頁須補回零邊距——`@page :left/:right` 之特異性高於 `@page cover`，
            # 不補則 210mm 之封面溢出版心，瀏覽器縮印全冊（實測 116 頁➔96 頁）。
            flip_html = os.path.join(HERE, "final_pair1_flip.html")
            merge_pdf = os.path.join(INTER, "pair1_merge.pdf")
            h = io.open(final, encoding="utf-8").read()
            flip = ("<style>\n/* 合冊用：版心互換；封面頁仍零邊距 */\n"
                    "@page :left { margin-left: 10mm; margin-right: 18mm; }\n"
                    "@page :right { margin-left: 18mm; margin-right: 10mm; }\n"
                    "@page cover { margin: 0; }\n</style>")
            io.open(flip_html, "w", encoding="utf-8").write(h.replace("</head>", flip + "</head>", 1))
            keep = (b38.FINAL, b38.PDF)
            b38.FINAL, b38.PDF = flip_html, merge_pdf
            try:
                b38.render_pdf()
            finally:
                b38.FINAL, b38.PDF = keep
            b38.stamp_pdf(merge_pdf, outline, meta)
            df = pm.open(merge_pdf)
            nf = df.page_count
            df.close()
            if nf != npage:
                raise SystemExit(u"合冊用卷一頁數不合（%d／%d）——版心互換不得動排" % (nf, npage))
            print("  合冊用卷一：%s（版心互換・%d 頁・與單行本同文）"
                  % (os.path.basename(merge_pdf), nf))
        return pdf_out, n, len(outline), len(miss), merge_pdf


    def _volname(c):
        return c["vol_cn"].replace(" ", "")


    def divider_lines(a, b):
        """合璧說明之文（兩卷頁數自算）——**分作兩頁**：recto 立卷次與頁數，verso 陳讀法四則。
        兩頁之制使「卷二自 recto 起」不必再補空白頁——舊法一頁隔頁＋一頁補白，
        合冊遂恆有一整頁無字（螢幕閱讀極刺眼）。"""
        p1 = [u"", u"", u"", u"雙 子 星 合 冊", u"", u"姊妹卷合璧說明", u"", u"──────", u"",
              u"%s《%s：%s》　%d 頁" % (_volname(BOOKS[0]), BOOKS[0]["short"], BOOKS[0]["subtitle"], a),
              u"%s《%s：%s》　%d 頁" % (_volname(BOOKS[1]), BOOKS[1]["short"], BOOKS[1]["subtitle"], b), u"",
              u"本冊係兩卷接排，兩卷頁碼各自為起訖：前卷 %d 至 %d，後卷 %d 至 %d。" % (1, a, 1, b)]
        p2 = [u"", u"", u"", u"讀 法 四 則", u"", u"──────", u"",
              u"一、兩冊之【全書標準總目錄】今由本管線之點線目錄生成器印出，條條載頁碼（頁碼自印成之冊反查回填，至收斂為止）；",
              u"二、頁碼為各冊自身之絕對頁，故合冊之中兩冊頁碼各自起訖——跨冊檢索仍以書籤之層級與章節之號為準；",
              u"三、跨卷之引（『《如法推尋》〔案例 NN〕』、『《起心動念》【案卷 NN】』之屬），依兩冊卷首凡例第七律『跨冊案號之索』——以號索於彼冊即可，勿以頁碼尋之；",
              u"四、兩卷各自之獨立檔（螢幕版・影印版）俱在，便於分卷誦讀與單卷印製。"]
        return p1, p2


    def draw_pair_cover(pg, sizes, edition):
        """合冊之專封面（一頁看盡兩卷）：雙框＋兩方心印（歇／和）＋兩卷書名與自算頁數。
        居中一律交 `insert_textbox(align=1)`——手算字寬必偏（舊法右移且長行出框，實測現形）；
        每行取回之剩餘高度 <0 即擲（溢出不可靜默）。純黑白，影印分明。"""
        import pymupdf as pm
        w, h = pg.rect.width, pg.rect.height
        fs, fh = cjk_font(pg, "serif", "pcv"), cjk_font(pg, "sans", "pcv")
        for m, sw in ((34, 1.6), (41, 0.5)):
            pg.draw_rect(pm.Rect(m, m, w - m, h - m), color=(0, 0, 0), width=sw)
        IN = 52                                          # 內文距框之留白

        def cen(y, s, txt, font=None, lh=1.5):
            font = font or fs
            rc = pg.insert_textbox(pm.Rect(IN, y, w - IN, y + s * lh * 4), txt, fontname=font,
                                   fontsize=s, lineheight=lh, color=(0, 0, 0), align=1)
            if rc < 0:
                raise SystemExit(u"合冊封面之文溢出框外（%s…）" % txt[:18])
            return rc

        cen(h * 0.20, 12.5, u"雙 子 星 大 典", font=fh)
        cen(h * 0.245, 19, u"合 冊　・　卷 一 ＋ 卷 二", font=fs)
        box, gap = 58.0, 46.0
        x_l = (w - 2 * box - gap) / 2
        for i, (ch, cap) in enumerate(((chr(0x6B47), u"心法卷終局心印"), (chr(0x548C), u"法制卷終局心印"))):
            x0 = x_l + i * (box + gap)
            top = h * 0.315
            pg.draw_rect(pm.Rect(x0, top, x0 + box, top + box), color=(0, 0, 0), width=1.5)
            rc = pg.insert_textbox(pm.Rect(x0 + 3, top + 3, x0 + box - 3, top + box - 3), ch,
                                   fontname=fs, fontsize=30, lineheight=1.0,
                                   color=(0, 0, 0), align=1)
            if rc < 0:
                raise SystemExit(u"印中之字放不下（box=%dpt・字 30pt）➔%s" % (box, ch))
            pg.insert_textbox(pm.Rect(x0 - 14, top + box + 5, x0 + box + 14, top + box + 24), cap,
                              fontname=fs, fontsize=9.0, color=(0.2, 0.2, 0.2), align=1)
        y = h * 0.475
        for i, (nm, sub) in enumerate([(b["short"], b["subtitle"]) for b in BOOKS]):
            cen(y, 16, u"《%s》　%d 頁" % (nm, sizes[i]), font=fs)
            cen(y + 21, 10.5, sub, font=fh)
            y += 56
        pg.draw_line(pm.Point(w / 2 - 62, y - 12), pm.Point(w / 2 + 62, y - 12),
                     color=(0, 0, 0), width=1.1)
        cen(y + 14, 11, u"%s為修己之鏡　%s為立憲之柱　一體兩翼，名同位異"
            % (_volname(BOOKS[0]), _volname(BOOKS[1])), font=fh)
        for k, line in enumerate((
                u"本冊係兩卷接排：卷一 %d 頁在前，卷二 %d 頁在後。" % (sizes[0], sizes[1]),
                u"兩卷頁碼各自為起訖（見卷間『合璧說明』），跨冊之引依凡例第七律以號索之。",
                u"分卷之獨立檔（卷一・卷二，螢幕版與影印版）俱在，便於分卷誦讀與單卷印製。")):
            cen(y + 42 + k * 20, 10, line, font=fh)
        cen(h * 0.845, 11.5, u"第一版・%s" % edition, font=fh)
        if u"精簡" in edition:
            cen(h * 0.878, 10, u"正文修持節本（不含四篇文獻與檢索附錄）", font=fh)
        # 產物層自證①：該上之字須真在冊上（`insert_textbox` 放不下時**靜默不畫**，
        # 橫界之檢查看不到『沒有字』——舊框 19.7pt 容 33pt 之印字遂成空框，今雙檢）。
        gone = [ch for ch in COVER_MUST if ch not in pg.get_text()]
        if gone:
            raise SystemExit(u"合冊封面缺字（畫了卻不見）：%s" % u"、".join(gone))
        # 產物層自證②：任何一字越內框半步即擲（`insert_textbox` 於無空格之中文不折行，
        # 橫向溢出非其回值所能報——故自量詞之邊界，不靠眼過）。
        bad = []
        for x0, y0, x1, y1, word, *_ in pg.get_text("words"):
            if x1 > w - COVER_EDGE or x0 < COVER_EDGE or y1 > h - COVER_EDGE or y0 < COVER_EDGE:
                bad.append(u"%s[%.0f,%.0f]" % (word[:8], x1, y1))
        if bad:
            raise SystemExit(u"合冊封面有字出框：%d 處 ➔ %s" % (len(bad), u"、".join(bad[:6])))


    def merge(parts, meta):
        """兩冊合為一檔（合冊專封面・書籤接排・頁碼平移・卷間立『合璧說明』隔頁）。
        個別交付檔仍留存，合冊另出名，兩者同源同版。頁碼故不强行通編：兩卷各自之頁碼即其身分。"""
        import pymupdf as pm
        out_name = meta.pop("_out", merged_name(TAGL))
        d = pm.open()
        toc, cur = [], 0
        sizes = []
        for p0 in parts:
            t0 = pm.open(p0)
            sizes.append(t0.page_count)
            t0.close()
        div = divider_lines(sizes[0], sizes[1]) if len(sizes) > 1 else None
        if sizes:
            s0 = pm.open(parts[0])
            cov = d.new_page(pno=0, width=s0[0].rect.width, height=s0[0].rect.height)
            draw_pair_cover(cov, sizes, TAGL)
            s0.close()
            cur = 1                                      # 合冊封面占一頁：書籤一律右移一頁
        pad_i = div_i = vol2_i = None
        for i, p0 in enumerate(parts):
            s = pm.open(p0)
            extra = 0
            if i and div:
                w, h = s[0].rect.width, s[0].rect.height
                # 落版自適應：隔頁之後，卷二須自 recto（0-based 偶）起。
                # 落點若為 recto → 隔頁用兩頁（recto＋verso，第二頁讀法四則）；
                # 落點若為 verso → 隔頁用一頁（含讀法四則）。兩途皆使卷二自 recto 起，且毋須補白。
                land = d.page_count
                div_i = land
                blocks = [div[0] + div[1]] if land % 2 == 1 else [div[0], div[1]]
                # 合冊連續絕對頁碼之對照（D4）：頁數自算，附於隔頁之末塊
                _v2 = land + len(blocks) + 1
                blocks[-1] = blocks[-1] + [
                    u"", u"──────",
                    u"本合冊之連續頁碼（切口外側上方所印）：封面 1；卷一 2–%d；"
                    u"合璧說明 %d–%d；卷二 %d–%d。"
                    % (land, land + 1, land + len(blocks), _v2, _v2 + sizes[1] - 1),
                    u"兩軌之辨：切口上方者合冊之次，地心所印者各卷之本數；"
                    u"引頁・查書籤一以地心為準，唯翻檢尋紙乃看切口。"
                    u"封面與隔頁亦計頁，故亦印其號，非誤也。兩卷之分流：卷一首重「一般原則」（自言治為常態），卷二第五章第三節立「極限宣告」（唯性罪既遂・鐵證排他・三度反詰・全僧一致四鎖俱足，方得沉默中宣告），是為一原則一例外，非兩法相爭。"]
                for blk in blocks:
                    n = d.page_count
                    pg = d.new_page(pno=n, width=w, height=h)
                    pg.insert_textbox(pm.Rect(58, 92, w - 58, h - 74), chr(10).join(blk),
                                      fontname=cjk_font(pg, "serif", "div"), fontsize=11.5,
                                      lineheight=1.62)
                    extra += 1
                toc.append([1, u"合璧說明", div_i + 1])
            if i:
                vol2_i = d.page_count
            d.insert_pdf(s)
            for lvl, t, pg2 in s.get_toc():
                toc.append([lvl, t, pg2 + cur + extra])
            cur += s.page_count + extra
            s.close()
        d.set_metadata(meta)
        d.set_toc(toc)
        if vol2_i is not None:                            # 落版之自證：卷二必自 recto 起
            if vol2_i % 2 != 0:
                raise SystemExit(u"落版不合（卷二 0-based %s；應為偶＝recto）" % vol2_i)
        # 邏輯頁碼標籤：兩卷各自起訖（合冊通編則檢視器之『第 50 頁』無從索，二卷之 50 頁相撞）。
        # 範圍：封面 1 頁・卷一・合璧說明 1–2 頁・卷二；號與頁腳所印者同形。
        labels = [{"startpage": 0, "prefix": u"封面", "style": "D", "firstpagenum": 1},
                  {"startpage": 1, "prefix": u"卷一·", "style": "D", "firstpagenum": 1}]
        if vol2_i is not None:
            labels.append({"startpage": pad_i if pad_i is not None else div_i,
                           "prefix": u"合璧", "style": "D", "firstpagenum": 1})
            labels.append({"startpage": vol2_i, "prefix": u"卷二·", "style": "D", "firstpagenum": 1})
        d.set_page_labels(labels)
        # 合冊連續絕對頁碼（D4）：切口外側上方，9pt（不下細字門檻）；封面（p1）不印
        _fp = _num_font_path()
        for i in range(1, d.page_count):
            pg = d[i]
            if (i + 1) % 2 == 1:                       # 奇數頁＝recto，外側在右
                rc, al = pm.Rect(pg.rect.width - 70, 8, pg.rect.width - 26, 26), 2
            else:
                rc, al = pm.Rect(26, 8, 70, 26), 0
            kw = dict(fontfile=_fp) if _fp else {}
            pg.insert_textbox(rc, str(i + 1), fontname="pgnum", fontsize=9,
                              color=(0.32, 0.32, 0.32), align=al, **kw)
        # 子集化：封面／隔頁所嵌之明體・黑體本是整檔（一檔數十 MB），不縮則合冊由 6.7 MB 漲至 34 MB。
        # 只收本檔用到的字形（Chromium 之嵌入本已子集，重跑無損）；落檔後另以 pairface 辛目覆核。
        d.subset_fonts()
        out = os.path.join(PDFDIR, out_name)
        d.save(out, garbage=3, deflate=True)
        n = d.page_count
        d.close()
        chk = pm.open(out)
        nl = len(chk.get_page_labels())
        chk.close()
        if nl != len(labels):
            raise SystemExit(u"邏輯頁碼標籤未落（寫 %d 段・讀回 %d 段）" % (len(labels), nl))
        print("\n合冊：%s｜%d 頁｜%d KB｜書籤 %d 條｜邏輯頁碼 %d 段"
              % (os.path.basename(out), n, os.path.getsize(out) // 1024, len(toc), nl))
        return out, n, len(toc)

    def main():
        print("產器：build_pair｜版式：%s｜pandoc=%s｜瀏覽器=%s"
              % (TAGL, os.path.basename(b38.PANDOC), os.path.basename(b38.find_browser())))
        got = []
        for cfg in BOOKS:
            if ONLY and cfg["key"] != ONLY:
                continue
            # 第437波：兩冊各自 build 精簡影印版（各刪所含附錄），不再有「卷二沿用完整影印版」之舊制。
            r = build(cfg)
            if r:
                got.append(r)
        if DRY:
            return
        print("\n" + "=" * 72)
        for p, n, o, m, _mp in got:
            print("✓ %s｜%d 頁｜書籤 %d 條｜未定位 %d" % (os.path.basename(p), n, o, m))
        if MERGE and len(got) == len(BOOKS):
            meta = {"title": u"雙子星合冊｜起心動念（心法卷）＋如法推尋（法制卷）｜%s" % TAGL,
                    "author": u"編者", "subject": u"四分律之心智現象學與僧伽憲政學",
                    "keywords": u"四分律；毘奈耶；心所；羯磨；大正藏 No.1428",
                    "creator": u"build_pair 管線（沿用 build38 之法源）", "producer": u"build_pair",
                    "_out": merged_name(TAGL)}
            merged, mn, mtoc = merge([g[4] for g in got], meta)
            print("✓ %s｜%d 頁・書籤接排 %d 條" % (os.path.basename(merged), mn, mtoc))


    if __name__ == "__main__":
        main()


# ══════════════════════════════════════════════════════════════════════
# 分支：daoxuan（原 _print/build_daoxuan.py，逐字收錄）
# ══════════════════════════════════════════════════════════════════════
if _BRANCH == "daoxuan":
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
        <p class="cov-sub">道宣《南山三大部》與漢傳律學千年考辯</p>
        <p class="cov-motto">律學之訛，已非一日　宣公亞聖，為懷素所嫌<br />
           律本自然落漠　讀疏遂至終身</p>
        <p class="cov-cap">從懷素、義淨到蕅益、弘一與現代考據</p>
      </div>
      <div class="cov-foot">
        <p class="cov-edition">__EDITION__</p>
        <p class="cov-meta">導論・五部・十五章・六篇附錄</p>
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
            # 導論與第一部正文標題在第一章之前，build38 預設起列點會跳過，須補回。
            (1, u"導論　千年爭議的起點", (1, u"導論　千年爭議的起點", 1)),
            (1, first, (1, first, 1)),
        ]
        return front + _orig_prepare_toc_entries(hs)


    b38.prepare_toc_entries = prepare_toc_entries

    # 第一部標題亦見於卷首目錄，掃頁 httprobe 可能誤落 iv–viii；限定只取正文頁。
    _orig_scan_pages = b38.scan_pages


    def scan_pages(entries):
        pages, n = _orig_scan_pages(entries)
        import pymupdf
        import re as _re
        for key, probe in [
            ((1, u"導論　千年爭議的起點", 1), u"導論千年爭議的起點"),
            ((1, u"第一部　轉譯工程的建構：道宣與《南山三大部》", 1), u"第一部轉譯工程的建構"),
        ]:
            if key in pages and pages[key] < 9:
                doc = pymupdf.open(b38.PDF)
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



# ══════════════════════════════════════════════════════════════════════════
# 分支：biece（總附錄暨跨冊檢索工具冊，別冊）
# ══════════════════════════════════════════════════════════════════════════
if _BRANCH == "biece":
    """《無事的法度・總附錄暨跨冊檢索工具冊》別冊列印管線。

    沿用 _print/build38.py 之同一法源（pandoc → 無頭 Chromium → 點線目錄 →
    內嵌大綱），只替換來源、書訊、封面；正本一字不動，僅於產物層以
    build38 自動生成的點線目錄取代源檔卷首之純文字詳細目錄。

    用法：BOOKS_BRANCH=biece python -X utf8 _print/build_books.py [print|screen]
    產出：PDF/別冊_總附錄暨跨冊檢索工具冊_影印版.pdf ｜ ..._螢幕版.pdf
    """
    import os
    import sys

    HERE = os.path.dirname(os.path.abspath(__file__))
    ROOT_B = os.path.dirname(HERE)
    PDFDIR = os.path.join(ROOT_B, "PDF")
    INTER = os.path.join(HERE, "PDF")
    os.makedirs(INTER, exist_ok=True)
    os.makedirs(PDFDIR, exist_ok=True)
    _ARGS = [a.lower() for a in sys.argv[1:]]
    SCREEN = any(w in a for a in _ARGS for w in ("screen", "螢幕", "屏幕"))

    sys.argv = ["build38", "full"] + (["screen"] if SCREEN else ["print"])
    import build38 as b38                                    # noqa: E402
    sys.argv = [os.path.join(HERE, "build_books.py")] + _ARGS

    TAGL = "螢幕版" if SCREEN else "影印版"
    TAG = "_screen" if SCREEN else ""
    STEM = "別冊_總附錄暨跨冊檢索工具冊_" + TAGL
    b38.SUFFIX = "_別冊"
    b38.TAG = TAG
    b38.SRC = os.path.join(ROOT_B, "原稿", "別冊_總附錄暨跨冊檢索工具冊.txt")
    b38.MD = os.path.join(HERE, "別冊_列印版%s.md" % TAG)
    b38.HTML = os.path.join(HERE, "別冊_列印版%s.html" % TAG)
    b38.FINAL = os.path.join(HERE, "final_別冊%s.html" % TAG)
    b38.PDF = os.path.join(INTER, "別冊%s.pdf" % TAG)
    b38.PDF_OUT = os.path.join(PDFDIR, STEM + ".pdf")

    BOOK_TITLE = u"無事的法度・總附錄暨跨冊檢索工具冊"
    SUBTITLE = u"五正冊共用檢索中樞｜凡例公約・跨冊映射・名相人物・五部對譯・統一總書目"
    b38.BOOK_TITLE = BOOK_TITLE
    b38.EDITION = u"第一版・" + TAGL
    b38.SUBTITLE = SUBTITLE
    b38.APPS = u"單元一至十　十篇共用檢索工具"
    b38.COVER = u"""<section id="print-cover" class="cov">
      <p class="cov-eyebrow">無事的法度・五正冊＋一別冊</p>
      <div class="cov-main">
        <div class="cov-sutra">總附錄</div>
        <div class="cov-title">跨冊檢索工具冊</div>
        <div class="cov-rule"></div>
        <p class="cov-sub">凡例公約・跨冊映射・名相人物・五部對譯・統一總書目</p>
        <p class="cov-motto">查一條戒，五冊全開　案主一帳，逐字回查<br />
           名相有歸，人物辨同　一幹四鏡，貫通全書</p>
        <p class="cov-cap">《四分律》598 條戒・102 案主帳・十單元檢索中樞</p>
      </div>
      <div class="cov-foot">
        <p class="cov-edition">__EDITION__</p>
        <p class="cov-meta">__APPS__</p>
      </div>
    </section>
    """
    b38.META = {
        "title": u"%s｜%s" % (BOOK_TITLE, TAGL),
        "author": u"編者",
        "subject": SUBTITLE,
        "keywords": u"四分律；無事的法度；跨冊檢索；598 條戒；102 案；名相總辭典；五部律對照；總書目",
        "creator": u"build_books.py（biece 分支，沿用 build38：pandoc → 無頭 Chromium 列印）",
        "producer": u"build38",
    }

    # ver38 專屬前處理一律不作用於本稿
    b38.drop_blocks = lambda lines, hs: lines
    b38.drop_appendices = lambda lines, hs: lines
    b38.strip_ch6_yuandian = lambda lines, hs: lines
    b38.apply_slim_markers = lambda lines: lines
    b38.apply_slim_cuts = lambda lines, hs: lines

    def read_source():
        """正本一字不動，僅作三項產物層歸一：

        一、CRLF 歸一為 LF；二、卷首純文字詳細目錄以點線目錄佔位取代
        （與其餘五冊同制，頁碼由 build38 回填）；三、書名 H1 掛起 .fm-flow，
        與副題同入卷首，不另佔一頁扉頁。
        """
        raw = open(b38.SRC, encoding="utf-8").read().replace("\r\n", "\n")
        lines = raw.split("\n")
        assert lines[0].startswith("# "), lines[0][:40]
        lines[0] = u'<h1 class="fm-flow">' + lines[0][2:] + u'</h1>'
        s = next((i for i, l in enumerate(lines)
                  if l.startswith("# 【全書詳細目錄】")), None)
        if s is None:
            raise SystemExit(u"別冊：找不到卷首詳細目錄，不敢妄動")
        e = next((i for i in range(s + 1, len(lines))
                  if lines[i].startswith("# 單元一")), None)
        if e is None:
            raise SystemExit(u"別冊：找不到單元一起點，不敢截")
        head = lines[:s]
        while head and head[-1].strip() in ("", "---"):
            head.pop()
        lines = head + ["", "<!--TOC-PLACEHOLDER-->", "",
                        b38.BODY_ANCHOR, ""] + lines[e:]
        assert "<!--TOC-PLACEHOLDER-->" in lines
        return lines

    b38.read_source = read_source

    # 卷首書名與副題同留前景，不入目錄；目錄自「單元一」起列。
    b38.TOC_SKIP_UNTIL_CHAPTER = False
    _orig_prepare_toc_entries = b38.prepare_toc_entries


    def prepare_toc_entries(hs):
        start = next((k for k, (lv, t, _) in enumerate(hs)
                      if t.startswith("單元一")), 0)
        counts, out = {}, []
        for lvl, title, _ in hs[start:]:
            base = b38.strip_md(title).replace("|", "｜")
            n = counts.get((lvl, base), 0) + 1
            counts[(lvl, base)] = n
            disp = base if n == 1 else "%s（之%d）" % (base, n)
            out.append((lvl, disp, (lvl, base, n)))
        return out

    b38.prepare_toc_entries = prepare_toc_entries

    # 本冊多組長題共享前綴（如「第五組：僧伽治事……・上／下」），
    # build38 預設之「前 8 字」探針會令兩題同落首見頁；改以全題為主錨，
    # 依正文次序遞進搜尋，並令書籤直取已收斂之目錄頁碼，杜絕目錄／書籤分歧。
    import pymupdf as _pm_b
    import re as _re


    def scan_pages_biece(entries):
        norm = lambda s: _re.sub(r"\s+", "", s)
        doc = _pm_b.open(b38.PDF)
        big, full = [], []
        for p in range(doc.page_count):
            buf = []
            for b in doc[p].get_text("dict").get("blocks", []):
                for l in b.get("lines", []):
                    for s in l.get("spans", []):
                        if s.get("size", 0) >= 14.5:
                            buf.append(s.get("text", ""))
            big.append(norm("".join(buf)))
            full.append(norm(doc[p].get_text()))
        pages, last = {}, 1
        for lvl, disp, key in entries:
            if disp == u"目錄" or b38.skip_in_toc(lvl, disp):
                continue
            if key in pages:
                continue
            n = norm(disp)
            probes = [n, n[-16:], n[:12]]
            hit = None
            for probe in probes:
                if not probe:
                    continue
                hit = next((p for p in range(last - 1, doc.page_count)
                            if probe in big[p]), None)
                if hit is None:
                    hit = next((p for p in range(last - 1, doc.page_count)
                                if probe in full[p]), None)
                if hit is not None:
                    break
            if hit is not None:
                pages[key] = hit + 1
                last = hit + 1
        npages = doc.page_count
        doc.close()
        return pages, npages

    b38.scan_pages = scan_pages_biece


    def build_outline_biece(doc, entries, pages):
        out, seen = [], set()
        for lvl, disp, key in entries:
            if disp == u"目錄" or disp in seen or b38.skip_in_toc(lvl, disp):
                continue
            seen.add(disp)
            pg = pages.get(key)
            if not pg:
                continue
            out.append([1 if lvl <= 1 else (2 if lvl == 2 else 3), disp[:70], int(pg)])
        fixed, prev = [], 0
        for lv, ti, pg in out:
            if not fixed:
                lv = 1
            elif lv > prev + 1:
                lv = prev + 1
            fixed.append([lv, ti, pg])
            prev = lv
        return fixed, []

    b38.build_outline = build_outline_biece

    # 目錄長條折行保級（不縮字）——沿用道宣分支之同一法則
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

    b38.PRINT_CSS += (
        "\n/* 別冊：卷首書名與副題不另起頁；目錄續行懸掛縮排 */\n"
        "h1.fm-flow, h1.fm-flow + blockquote { break-before: avoid; break-after: avoid; }\n"
        ".toc-cont.toc-l1{padding-left:1.2em;}\n"
        ".toc-cont.toc-l2{padding-left:2.7em;}\n"
        ".toc-cont.toc-l3{padding-left:4.2em;}\n"
        ".toc-cont { line-height: 1.12; margin: 0 0 -.18em; }\n"
        ".toc-lead { page: auto; break-before: avoid; }\n"
        "h2, h3, h4 { break-after: avoid; }\n"
        "tr { break-inside: avoid; page-break-inside: avoid; }\n"
    )


    def main():
        b38.main()
        print(u"交付：%s" % os.path.basename(b38.PDF_OUT))


    if __name__ == "__main__":
        main()



# ══════════════════════════════════════════════════════════════════════════
# 頂層分派器：未指定 BOOKS_BRANCH 時，以子進程逐支執行（乾淨 import build38）
# ══════════════════════════════════════════════════════════════════════════
if not _BRANCH:
    _args = [a.lower() for a in _sys.argv[1:]]
    _mode = "screen" if any("screen" in a or "螢幕" in a or "屏幕" in a for a in _args) else "print"
    _all = ("hulan", "pair", "daoxuan", "biece")
    _want = [a for a in _args if a in _all]
    _targets = _want if _want else list(_all)
    # pair 之冊別 key（1=卷二 2=卷三 3=卷四）透傳
    _keys = [a for a in _args if a in ("1", "2", "3")]
    for _t in _targets:
        _cmd = [_PY, "-X", "utf8", _os.path.abspath(__file__), _mode] + (
            _keys if _t == "pair" else [])
        _env = _os.environ.copy()
        _env["BOOKS_BRANCH"] = _t
        print("=== 產器分支：%s（%s）===" % (_t, _mode), flush=True)
        _p = _sp.run(_cmd, env=_env, cwd=_os.path.dirname(_HERE))
        if _p.returncode != 0:
            _sys.exit(_p.returncode)
    print("ALL BOOKS BUILT", flush=True)
