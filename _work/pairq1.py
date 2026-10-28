# -*- coding: utf-8 -*-
"""A1 之刀：全書『「」』之逐字宣稱而語料與他典俱無其形者——重掃・列名・降為『』。

判定（依凡例第二律「『「』專留逐字」）：
  逐字之宣稱＝**「…」** 之式（粗體裹單層角引號；引言塊 `> **「…」**` 同）。凡此式者，
  其文須於本地《四分律》語料或所收他典見形；不見者即為「自稱逐字而無其形」，降為雙層角引號『』
  （書中之制：『』＝義撮或名相，非逐字）。
  非粗體之「…」＝敘述語、人物對話、名相（如「小婢！且住流」「以遮衛性」），不在管轄。
換形之法：外層「」→『』，內層『』→「」（引中之引，兩不相犯）。
用法：python -X utf8 _work/pairq1.py            # 列名
      python -X utf8 _work/pairq1.py --write    # 落盤
"""
import io
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
import _tk as T  # noqa: E402

BOOKS = [(u"卷一", os.path.join(ROOT, u"起心動念：四分律的心智顯微鏡與唯識解剖.txt")),
         (u"卷二", os.path.join(ROOT, u"如法推尋：僧伽憲政、法權審理與修復正義.txt"))]
WRITE = "--write" in sys.argv
NL = chr(13) + chr(10)
RX = re.compile(u"\\*\\*\u300c(.+?)\u300d\\*\\*", re.S)
MIN = 6                     # 短於此者多為名相（二字～四字），不判


def found(q):
    """於本地語料或所收他典求其形：取全句與 12 字窗口，二者皆不中即判無形。"""
    n = T.norm(q)
    if len(n) < MIN:
        return True, u"（過短・不判）"
    if n in T.VINAYA:
        return True, u"本律"
    for k, txt in T.OTHER.items():
        if n in txt:
            return True, k
    w = min(12, len(n))
    for i in range(0, len(n) - w + 1):
        if n[i:i + w] in T.VINAYA:
            return True, u"本律（%d 字窗口）" % w
    return False, u""


def swap(s):
    inner = s.replace(u"\u300c", u"\u300e").replace(u"\u300d", u"\u300f")
    inner = inner.replace(u"\u300e", u"\u300c", 0)
    # 內層『』→「」：先把原『』換成占位，再把「」→『』，最後占位→「」
    s2 = s.replace(u"\u300e", u"\x01").replace(u"\u300f", u"\x02")
    s2 = s2.replace(u"\u300c", u"\u300e").replace(u"\u300d", u"\u300f")
    return s2.replace(u"\x01", u"\u300c").replace(u"\x02", u"\u300d")


def main():
    tot = []
    for tag, path in BOOKS:
        raw = io.open(path, "rb").read().decode("utf-8-sig")
        lines = raw.replace(NL, chr(10)).split(chr(10))
        hits = []
        for i, l in enumerate(lines):
            for m in RX.finditer(l):
                q = m.group(1)
                ok, where = found(q)
                if not ok:
                    hits.append((i + 1, q))
        print(u"■ %s：偽逐字 %d 條" % (tag, len(hits)))
        for ln, q in hits:
            print(u"  L%-5d %s" % (ln, q[:78]))
        tot.append((tag, path, lines, hits))
    n = sum(len(h[3]) for h in tot)
    print(u"—— 合 %d 條" % n)

    # 互校：此等句是否亦見於他冊（若他冊有而出處可稽，則非偽）
    print(u"\n■ 互校：未中者是否別有出處之可能（僅列，不判）")
    for tag, path, lines, hits in tot:
        for ln, q in hits:
            print(u"  %s L%d 首 14 字：%s" % (tag, ln, T.norm(q)[:14]))

    if not WRITE:
        print(u"\n（試跑：未落盤）")
        return
    for tag, path, lines, hits in tot:
        st = set(h[0] for h in hits)
        out = []
        for i, l in enumerate(lines):
            if i + 1 in st:
                l = RX.sub(lambda m: u"**\u300e" + swap(m.group(1)) + u"\u300f**", l)
            out.append(l)
        data = NL.join(out).encode("utf-8")
        assert data.count(b"\n") == data.count(b"\r\n"), u"裸 LF"
        bak = os.path.join(ROOT, "_archive", u"備份", u"AI清理前",
                           os.path.basename(path) + u".a49q1")
        if not os.path.exists(bak):
            io.open(bak, "wb").write(io.open(path, "rb").read())
        io.open(path, "wb").write(data)
        print(u"已落盤：%s・改 %d 條" % (tag, len(hits)))


main()
