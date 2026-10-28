# -*- coding: utf-8 -*-
"""作者交付稿（三批九案）之引文與出處取證——只讀不改。

公約（`_tk.py` 之查核公約・今依雙子星兩冊之器）：
  一、逐字之宣稱須以語料覆核：引文以『……』斷為數段，每段取 ≥8 字之連續窗口對《四分律》原文；
      命中者印其檔名（檔名即卷段，如 `50-60 原文.txt`），未中者即非逐字，須歸真或降式樣。
  二、出處之卷次與篇聚須本地實有：稿標『卷第五十二・雜揵度之一』者，先核『雜揵度』之本地篇聚名
      （本冊成例作『犍度』不作『揵度』），再核該段文字確在稿稱之卷段內。
用法：python -X utf8 _work/pair9probe.py
"""
import glob
import io
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ATT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(
    ROOT, "_work", "_attach9.txt")
sys.path.insert(0, ROOT)
import _tk as T  # noqa: E402   （norm 之去空白・全形標點歸一，與諸尺同源）

FILES = sorted(glob.glob(os.path.join(ROOT, "原文", "*.txt")))
CORPUS = [(os.path.basename(f), T.norm(T.read(f))) for f in FILES]
MINWIN = 8


def frags(q):
    """引文斷段：去引號嵌套，以省略號與句末讀點斷，取 ≥MINWIN 字之窗口。"""
    parts = re.split(u"…+|\\.{3,}", q)
    out = []
    for p in parts:
        for seg in re.split(u"[，。；：！？、]", p):
            s = T.norm(seg)
            if len(s) >= MINWIN:
                out.append(s)
    return out


def main():
    raw = io.open(ATT, encoding="utf-8").read()
    # 每案：【案卷 NN】標題 … 引文「…」 … ——《四分律》卷X・篇聚（檔）
    cards = re.split(u"\n#### \\*\\*案例", raw)
    n = 0
    for c in cards[1:]:
        mt = re.search(u"【\\*\\*?(案卷|制度案卷)\\s*([0-9]+[A-Z]?)", c)
        head = re.search(u"【\\*\\*?(?:案卷|制度案卷)[^】]*】\\*{0,2}\\s*([^\\n]+)", c)
        cite = re.search(u"——《四分律》([^\\n]+)", c)
        quotes = re.findall(u"「(.+?)」", c, re.S)
        big = max(quotes, key=len) if quotes else u""
        n += 1
        print("=" * 74)
        print(u"■ 第 %d 案｜%s" % (n, (head.group(1) if head else "?")[:44]))
        print(u"  稿號：%s %s｜稿標出處：%s"
              % (mt.group(1) if mt else "?", mt.group(2) if mt else "?",
                 cite.group(1).strip()[:44] if cite else "（無）"))
        if not big:
            print(u"  ✗ 無引文")
            continue
        fs = frags(big)
        hit = 0
        for f in fs:
            where = [nm for nm, txt in CORPUS if f in txt]
            if where:
                hit += 1
                print(u"  ✓ %s…  見 %s" % (f[:16], u"・".join(where)))
            else:
                print(u"  ✗ 未中：%s（%d 字）" % (f[:24], len(f)))
        print(u"  小結：窗口 %d・命中 %d・未中 %d" % (len(fs), hit, len(fs) - hit))
    print("=" * 74)
    print(u"—— 共 %d 案" % n)


main()
