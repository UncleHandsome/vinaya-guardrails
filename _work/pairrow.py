# -*- coding: utf-8 -*-
"""印面行尾之尺：量圍欄圖每一段中「以框線字收尾」諸行之右緣是否同欄。

病根：源檔之格寬模型為「ord>=0x2E80 兩格，其餘一格」，然 `pairprobe` 實測 ★（1.48 格）・
➔（1.82 格）雖 ord<0x2E80 而印面近兩格（Consolas 無其形，退向 Segoe UI Symbol）——
凡含此等字之行其後諸欄一律右漂，右框遂鋸齒。源檔自查（`pairtree` 之 `cols!=[R]`）
只證源檔自洽，證不了印面。故立此尺直量產物：
    柵 ＝ 同頁同縮排・行距相續之等寬行（以 Consolas span 認之，字級不可為憑：
          正文 12.74pt 與圍欄 .pw 寬字 12.96pt 相差無幾）；
    判 ＝ 內以框線字收尾者其右緣必同欄，偏差逾 2.5pt 即點名（一格約 5.9pt，半格肉眼可見）。
用法：python -X utf8 _work/pairrow.py [pdf ...]     # 不給檔名則量今交付六檔
"""
import collections
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BOX_END = u"\u2502\u251c\u2524\u2510\u250c\u2518\u2514\u253c\u252c\u2534\u2500\u2550\u2501"
DEFAULT = ["pair1.pdf", "pair2.pdf", "pair1_merge.pdf",
           "pair2_slim.pdf", "pair1_screen.pdf", "pair2_screen.pdf"]
YGAP = 18.0
TOL = 2.5


def is_mono(line):
    fonts = {sp.get("font", "") for sp in line.get("spans", [])}
    return any(f.startswith("Consolas") or f.startswith("Courier") for f in fonts)


def groups(page):
    """以圍欄之灰底框（pre 之 border box）為柵之界——行距之法則不可用：
    同段之內 .pw 寬字使行距 10.4～20.6pt 俱見，據距分段遂鋸碎全圖（初版實測）。"""
    rects = []
    for dr in page.get_drawings():
        r = dr["rect"]
        if r.width > 200 and 6 < r.height < 700 and r.x0 < 70:
            rects.append(r)
    rows = []
    for bl in page.get_text("dict")["blocks"]:
        if bl["type"] != 0:
            continue
        for ln in bl["lines"]:
            if not is_mono(ln):
                continue
            txt = "".join(sp["text"] for sp in ln["spans"])
            if not txt.strip():
                continue
            y = (ln["bbox"][1] + ln["bbox"][3]) / 2.0
            k = None
            for i, r in enumerate(rects):
                if r.y0 - 1 <= y <= r.y1 + 1:
                    k = i
                    break
            rows.append((k, round(ln["bbox"][1], 1), round(ln["bbox"][0], 1),
                         round(ln["bbox"][2], 1), txt))
    out = collections.defaultdict(list)
    for k, y, x0, x1, txt in rows:
        if k is None:
            continue
        out[k].append((y, x0, x1, txt))
    return [sorted(v) for _, v in sorted(out.items())]


def audit(pdf):
    import pymupdf as pm
    d = pm.open(pdf)
    hits, nbox = 0, 0
    for pno in range(d.page_count):
        for g in groups(d[pno]):
            # 純主幹線（僅空白與│）為樹狀圖之引線，其右緣本不在框邊，不充框收尾
            ends = [r for r in g if r[3].rstrip()[-1:] in BOX_END
                    and r[3].strip(u" \u2502") != u""]
            if len(ends) < 5:
                continue
            nbox += 1
            xs = collections.Counter(r[2] for r in ends)
            mode, cnt = xs.most_common(1)[0]
            if cnt < 0.6 * len(ends):
                continue          # 本非方框之圖（分岔・箭頭），右緣參差乃其形
            off = [r for r in ends if abs(r[2] - mode) > TOL]
            if not off:
                continue
            hits += 1
            print(u"  p%d 柵 %d 行・框收尾 %d 行・主欄 %.1f(%d)・偏 %d 行"
                  % (pno + 1, len(g), len(ends), mode, cnt, len(off)))
            for r in off[:6]:
                print(u"      %+.1fpt  |%s|" % (r[2] - mode, r[3][:56]))
            if len(off) > 6:
                print(u"      ...餘 %d 行同柵" % (len(off) - 6))
    d.close()
    return hits, nbox


def main():
    args = sys.argv[1:]
    files = args or [os.path.join(ROOT, "_print", f) for f in DEFAULT]
    files = [f for f in files if os.path.exists(f)]
    tot = 0
    for f in files:
        print(u"===== %s" % os.path.basename(f))
        h, n = audit(f)
        print(u"  有框之柵 %d・行尾參差之柵 %d" % (n, h))
        tot += h
    print(u"—— 病柵合 %d" % tot)
    return 1 if tot else 0


sys.exit(main())
