# -*- coding: utf-8 -*-
"""pair92sep —— 間隔號混用之待診尺

職守：統計兩冊正文之 U+00B7（·，半形 6.37pt）與 U+30FB（・，全形 10.88pt）
      混用情形，分「圍欄內／圍欄外」，只報不判，恆退 0。

理由：二者語意相同而字寬不同（實測 PDF：6.37pt vs 10.88pt）。
      圍欄內改動會改變行寬、可能影響 ASCII 圖之視覺與折行；
      且凡例舉例處（如「《……》・卷N・犍度」）或刻意用全形。
      故不批量改，列入待裁，俟作者定其正字。

用法：python -X utf8 _work/pair92sep.py
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BOOKS = [
    ROOT / "原稿/起心動念：四分律的心智顯微鏡與唯識解剖.txt",
    ROOT / "原稿/如法推尋：僧伽憲政、法權審理與修復正義.txt",
]


def scan(path: Path):
    L = path.read_bytes().decode("utf-8-sig").split("\r\n")
    inb = False
    stat = {"fence": 0, "body": 0, "lines": 0}
    samples = []
    for i, l in enumerate(L):
        if l.strip().startswith("```"):
            inb = not inb
            continue
        n = l.count("\u30fb")
        if n:
            stat["lines"] += 1
            if inb:
                stat["fence"] += n
                if len(samples) < 4:
                    samples.append((i + 1, "圍欄", l[:56]))
            else:
                stat["body"] += n
    return stat, samples


def main():
    total = 0
    for p in BOOKS:
        s = p.read_bytes().decode("utf-8-sig")
        stat, samples = scan(p)
        print("■ %s" % p.name[:14])
        print("   U+30FB %d 枚（圍欄內 %d／圍欄外 %d，涉 %d 行）｜U+00B7 %d 枚"
              % (stat["fence"] + stat["body"], stat["fence"], stat["body"],
                 stat["lines"], s.count("\u00b7")))
        for ln, tag, t in samples:
            print("     L%-5d %s｜%s" % (ln, tag, t))
        total += stat["fence"] + stat["body"]
    print("—— 合計 U+30FB %d 枚；此尺恆退 0（待裁，不判病）" % total)
    sys.exit(0)


if __name__ == "__main__":
    main()
