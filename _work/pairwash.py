# -*- coding: utf-8 -*-
"""洗瘡雙案兩卡之產生器（卷一・第四章【案卷 54】解剖層）。

病（第卅九波作者目擊、`_work/pairrow.py` 印面逮之）：
    一、上下框僅 40 格而卡身 78 格——框之兩角縮在卡中，右│浮於空處，全卡散架；
    二、┌ 之下又接一 ├┤（其間無字），乃舊版標題行撤出後留下之空隔線；
    三、「——」二枚手排者按全形計格，實測 Consolas 之破折號恰一格（`pairprobe`）
        ➔ 該二行之右│左縮 12.7pt（兩格）。
故改由本器落格：格寬模型與產物同法（ord>=0x2E80 為兩格，其餘一律一格，
即 `pre_wide_span` 加 `.pw` 之判），框・身・尾一律同欄。
用法：python -X utf8 _work/pairwash.py          # 只印新體
      python -X utf8 _work/pairwash.py --write  # 覆寫正本兩段圍欄
"""
import io
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BOOK = os.path.join(ROOT, u"起心動念：四分律的心智顯微鏡與唯識解剖.txt")
WRITE = "--write" in sys.argv
W = 78

CARDS = [
    (u"【洗瘡雙案的心智發動鏈對照】・上卡：第一位比丘尼（救難止痛支）",
     [u"1. 【觸與受】：",
      u"見慘狀，生起純淨的「心憂受」；",
      u"感官被對方的痛苦劇烈刺痛。",
      u"2. 【想的運作】：",
      u"想心所忠實取相：「彼求止痛，",
      u"此藥或能殺菌療瘡」。",
      u"動機純粹對位「救死扶傷」。",
      u"3. 【思的動員】：",
      u"審慮思籌劃如何減輕疼痛；",
      u"動發勝思推動手臂溫柔沖洗。",
      u"—— 心識之中，全無殺意！"]),
    (u"【洗瘡雙案的心智發動鏈對照】・下卡：第二位比丘尼（殺心催死支）",
     [u"1. 【觸與受】：",
      u"見殘軀惡臭，生起強烈的「厭惡受」",
      u"與不耐煩（微細瞋恚萌動）。",
      u"2. 【想的運作（動機性推理）】：",
      u"想心所啟動偽善編碼：",
      u"「四肢俱斷，活著也是受折磨；",
      u"若用烈藥洗瘡，『或令早死』，",
      u"豈非幫他早日解脫苦海？」",
      u"—— 以慈悲之名，行謀殺之實！",
      u"3. 【思的動員】：",
      u"審慮思鎖定酸漿的致命劇痛特性；",
      u"決定思拍板「助其速死」；",
      u"動發勝思借藥殺人，業道全線成辦！"]),
]


def dw(s):
    """印面之格：與 `pre_wide_span` 同判（ord>=0x2E80 出 1.1em＝兩格，其餘一格）。"""
    return sum(2 if ord(c) >= 0x2E80 else 1 for c in s)


def bar(a, b):
    return a + u"\u2500" * (W - 2) + b


def body(t):
    if dw(t) > W - 4:
        raise SystemExit(u"卡身逾寬：%d＞%d｜%s" % (dw(t), W - 4, t))
    return u"\u2502 " + t + u" " * (W - 3 - dw(t)) + u"\u2502"


def card(title, rows):
    out = [title, bar(u"\u250c", u"\u2510")]
    out += [body(t) for t in rows]
    out.append(bar(u"\u2514", u"\u2518"))
    return out


def build():
    blocks = []
    for title, rows in CARDS:
        b = card(title, rows)
        cols = sorted({dw(x) for x in b if x[-1] in u"\u2502\u2510\u2518"})
        if cols != [W]:
            raise SystemExit(u"同卡欄位不齊：%s（應唯 %d）" % (cols, W))
        blocks.append(b)
    return blocks


def main():
    blocks = build()
    for b in blocks:
        print(u"\n".join(b))
        print(u"—— %d 行・欄 %d" % (len(b), dw(b[1])))
    if not WRITE:
        return
    L = io.open(BOOK, "rb").read().decode("utf-8-sig").split("\n")
    L = [x.rstrip("\r") for x in L]
    old = []
    for b in blocks:
        head = b[0]
        s = [i for i, l in enumerate(L) if l.startswith("```text") and L[i + 1] == head]
        if len(s) != 1:
            raise SystemExit(u"標題行非唯一落點：%s（命中 %d）" % (head, len(s)))
        i = s[0] + 1
        while not L[i].startswith("```"):
            i += 1
        old.append((s[0] + 1, i, b))
    for s, e, b in reversed(old):
        L[s:e] = b
    out = "\r\n".join(x.rstrip("\r") for x in L).encode("utf-8")
    if io.open(BOOK, "rb").read().startswith(b"\xef\xbb\xbf"):
        out = b"\xef\xbb\xbf" + out
    assert b"\n" not in out.replace(b"\r\n", b""), "裸 LF 混入"
    io.open(BOOK, "wb").write(out)
    print(u"已覆寫 %d 段：%s" % (len(old), u"・".join(u"L%d–%d" % (s + 1, e) for s, e, _ in old)))


main()
