# -*- coding: utf-8 -*-
"""頁眉之器（第 78 輪・外路第廿八報之裝幀案）——兩段式之第二段：冊已成，方定頁眉。

無頭 Chromium 不生效於 @top-* 之 running elements（此病歷報俱稱『缺頁眉』，管線兩度擱置），
故頁眉唯於產物層蓋印。蓋印不改版面：字寫入上緣之天頭（Chromium 於此留白，正文自邊距以下起），
頁數・行位・目錄頁碼・圍欄回量一概不動——是故不必再走一輪收斂，亦不觸動任何形制之尺。

口徑（與全冊之制相承）：
  陽頁（奇數頁）靠外界印所屬之章題；陰頁（偶數頁）靠外界印書名短題。
  眉上不印頁碼：頁腳已有全冊絕對頁碼（第 50 輪之口徑），兩處並印即成兩法源。
  不蓋者三：卷首與目錄（章級之題未起）・每一章之起頁（成例：開章之頁不重覆其題）・
            天頭餘白不足之頁（實測首行字之上緣不夠者擲出報數，不硬塞）。
  左右界不由邊距算，取全冊同側頁內文字界之中位數——閾值須自產物推（第 63 輪之誡）。
  字級取 8.6pt，唯取天頭之寬；寫入後以文字層回驗（每一蓋印頁須抽回其眉題，且舊有之文仍在）。

用法（管線內）：hulan_head.stamp(path, pairs, short)　pairs＝[(章題, 起頁)] 依頁升冪
自測（不寫檔）：python -X utf8 _print/hulan_head.py <PDF> --dry
"""
import os
import re
import statistics
import sys

import pymupdf

FS = 8.6                       # 眉字級（pt）：小於正文一號，不與內文奪級
Y = 17.0                       # 眉字基線距頁頂（pt）：10mm 之天頭為 28.35pt，取其中
NEED = 20.0                    # 餘白之門限：眉字之底（基線＋降部約 Y＋2.5）須高於本頁首行之上緣
CJK_SPACE = re.compile(u"\\s+")

# 眉字之字體（第 90 輪改）：嵌 Microsoft JhengHei（與正文同族）。
# 舊法用 PyMuPDF 內建 `china-ts`（base-14 CJK）：實測其字不嵌入檔（印廠代換之險），
# 且 ASCII 走全寬字模——「第十四章 109條…」印作「1 0 9」三個拉開的數字（外路第卅七報所指）。
FONT_FILE = os.path.join(os.environ.get("WINDIR", r"C:\Windows"), "Fonts", "msjh.ttc")
_FONT = [None]


def _font():
    if _FONT[0] is None:
        _FONT[0] = pymupdf.Font(fontfile=FONT_FILE) if os.path.exists(FONT_FILE) else False
    return _FONT[0] or None


def _w(txt):
    f = _font()
    return (f.text_length(txt, fontsize=FS) if f
            else pymupdf.get_text_length(txt, fontname="china-ts", fontsize=FS))


def fold(s):
    return CJK_SPACE.sub(u"", s)


def _bounds(doc, np_):
    """逐頁之〔文字左界・右界・首行上緣〕——自產物量，不假設邊距。"""
    left, right, top = [], [], []
    for i in range(np_):
        xs0, xs1, ys = [], [], []
        for blk in doc[i].get_text("dict")["blocks"]:
            for ln in blk.get("lines", []):
                for s in ln["spans"]:
                    if not s["text"].strip():
                        continue
                    xs0.append(s["bbox"][0])
                    xs1.append(s["bbox"][2])
                    ys.append(s["bbox"][1])
        left.append(min(xs0) if xs0 else 60.0)
        right.append(max(xs1) if xs1 else 535.0)
        top.append(min(ys) if ys else 600.0)
    return left, right, top


def _side(left, right, np_):
    """同側（陽／陰）左右界之中位數：中位數不受近空頁與獨行之干擾。"""
    ev = [left[i] for i in range(np_) if (i + 1) % 2 == 0]
    od = [right[i] for i in range(np_) if (i + 1) % 2 == 1]
    return (statistics.median(od) if od else 535.0,
            statistics.median(ev) if ev else 60.0)


def plan(doc, pairs, short, np_):
    """逐頁之眉：回 (決定清單, 統計)。決定＝(頁, 文字, x, 對齊, 理由)。"""
    left, right, top = _bounds(doc, np_)
    r_right, v_left = _side(left, right, np_)
    first = min(pg for _t, pg in pairs)
    opens = {pg for _t, pg in pairs}
    out, skip = [], {"前置": 0, "章起頁": 0, "餘白不足": 0}
    k = -1
    for i in range(np_):
        pg = i + 1
        while k + 1 < len(pairs) and pairs[k + 1][1] <= pg:
            k += 1
        if pg < first:
            skip["前置"] += 1
            continue
        if pg in opens:
            skip["章起頁"] += 1
            continue
        if top[i] < NEED:
            skip["餘白不足"] += 1
            out.append(None)
            continue
        verso = pg % 2 == 0
        txt = short if verso else pairs[k][0]
        span = r_right - v_left                   # 鏡像邊距互為對稱，兩側可用之寬同
        w = _w(txt)
        why = u""
        if w > span:                              # 界不足：截短至可容，如實報數
            txt = txt[:max(1, int(len(txt) * span / w))]
            w = _w(txt)
            why = u"截短"
        x = v_left if verso else r_right - w
        out.append((pg, txt, x, u"陰" if verso else u"陽", why))
    return [o for o in out if o], skip, (v_left, r_right, first)


def stamp(path, pairs, short, dry=False):
    """蓋印＋覆核：寫入者必回讀——印得出・抽得回・頁數不動，三者缺一即擲。"""
    doc = pymupdf.open(path)
    np_ = doc.page_count
    todo, skip, (v_left, r_right, first) = plan(doc, pairs, short, np_)
    if dry:
        doc.close()
        return {"頁數": np_, "待蓋": len(todo), "跳": skip, "界": (v_left, r_right),
                "起": first, "樣": todo[:4] + todo[-2:], "乾跑": True}
    f = _font()
    fname = "MSJH" if f else "china-ts"
    for pg, txt, x, _side_, _why in todo:
        page = doc[pg - 1]
        if f:
            page.insert_font(fontname=fname, fontbuffer=f.buffer)
        page.insert_text(pymupdf.Point(x, Y), txt, fontname=fname,
                         fontsize=FS, color=(0.20, 0.20, 0.20),
                         overlay=False)     # 第 92 輪：前置入內容流。預設之 overlay=True 把眉標
        # 追加於頁內容之末端——印面無涉（眉字自落天頭 y=7.8pt，實測不與正文・頁碼相涉），
        # 然文字層抽取・複製貼上・螢幕閱讀器 reflow 皆按流序讀之，遂令眉標現於「正文末行與
        # 頁碼之間」（外路第卅九報即此）。前置則抽得之序與目見之序同。
    tmp = path + u".head.tmp"
    # 眉字所嵌之 msjh 逐頁各存一份（全冊 20MB）；收斂至所用字形後回 6.4MB（第 90 輪實測）。
    try:
        doc.subset_fonts()
    except Exception as e:
        print(u"字型收斂未成（印面不受影響）：%s" % e)
    doc.save(tmp, garbage=4, deflate=True)
    doc.close()
    os.replace(tmp, path)
    bad = verify(path, todo, np_)
    if bad:
        raise SystemExit(u"頁眉覆核失敗：%s" % u"、".join(bad[:6]))
    return {"頁數": np_, "待蓋": len(todo), "跳": skip, "界": (v_left, r_right),
            "起": first, "樣": todo[:4] + todo[-2:]}


def verify(path, todo, np_expect):
    """量產物：重開冊，逐蓋印頁抽回其眉題；頁數與舊有之文須不動。"""
    bad = []
    doc = pymupdf.open(path)
    if doc.page_count != np_expect:
        bad.append(u"頁數由 %d 變 %d" % (np_expect, doc.page_count))
    miss = []
    for pg, txt, _x, side, _why in todo:
        t = fold(doc[pg - 1].get_text())
        if fold(txt) not in t:
            miss.append(u"p%d%s『%s』" % (pg, side, txt[:10]))
    if miss:
        bad.append(u"文字層抽不回 %d 頁：%s" % (len(miss), u"、".join(miss[:6])))
    doc.close()
    return bad


def _main():
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    path = sys.argv[1]
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import build_hulan as BH                       # noqa: E402  章級 H1 之題與頁（同一把尺）
    d = pymupdf.open(path)
    pairs, raw, via = BH.head_pages(d)
    d.close()
    r = stamp(path, pairs, BH.BOOK_TITLE, dry="--dry" in sys.argv)
    print(u"%s｜冊 %d 頁｜章級之題 %d 條（定位退全頁 %d）"
          % (os.path.basename(path), r["頁數"], len(pairs), via))
    print(u"  界｜陰左 %.1f・陽右 %.1f｜正文起頁 p%d" % (r["界"][0], r["界"][1], r["起"]))
    print(u"  蓋 %d 頁｜跳 %s" % (r["待蓋"], r["跳"]))
    for row in r["樣"]:
        print(u"    p%-4d %s｜%s%s" % (row[0], row[3], row[1][:34],
                                       u"　← %s" % row[4] if row[4] else u""))


if __name__ == "__main__":
    _main()
