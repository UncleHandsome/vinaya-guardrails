# -*- coding: utf-8 -*-
"""第七十六波之二：把兩處註記移出 text 圍欄，恢復塊寬（pairface 6.11pt 之因）。

用法：
  python -X utf8 _work/pair76fix2.py
  python -X utf8 _work/pair76fix2.py --write
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
F1 = ROOT / "起心動念：四分律的心智顯微鏡與唯識解剖.txt"
BK = ROOT / "_archive" / "備份" / "AI清理前"

PAIRS = [
    # 五階圖：註記本在 ```text 內，移出至收柵之後
    ("  （狂性自歇，歇即菩提；本來無事，天下太平）\r\n> 註：前 3 階為 32 字之字面去枝；4 字「斷除有漏」與 1 字「歇」為義攝，非字面子串。\r\n```",
     "  （狂性自歇，歇即菩提；本來無事，天下太平）\r\n```\r\n\r\n> 註：前 3 階為 32 字之字面去枝；4 字「斷除有漏」與 1 字「歇」為義攝，非字面子串。"),
    # 口宣避險：長註記本在 ```text 內，恢復原行；註記移至收柵之後
    ("  · 此為本書之避險權宜，非律制失宿之例外；實務仍以不出界為原則，出界須經僧團白二羯磨許可。宣畢，我的行法天數",
     "  · 宣畢，我的行法天數"),
    ("為我出罪，其復權效力遍及十方僧伽。\r\n```",
     "為我出罪，其復權效力遍及十方僧伽。\r\n```\r\n\r\n> **〔本書之解〕** 此三步為避險權宜，非律制失宿之例外；實務仍以不出界為原則，出界須經僧團白二羯磨許可。"),
]


def main():
    write = "--write" in sys.argv
    b = F1.read_bytes()
    bom = b.startswith(b"\xef\xbb\xbf")
    s = b.decode("utf-8-sig")
    for old, new in PAIRS:
        n = s.count(old)
        print("命中 %d｜%s" % (n, old[:40].replace("\r\n", "⏎")))
        if n != 1:
            print("✗ 非唯一命中，停止。")
            sys.exit(1)
        s = s.replace(old, new, 1)
    print("行數 %d → %d" % (b.count(b"\n") + 1, s.count("\n") + 1))
    if not write:
        print("（dry run；加 --write 才落盤）")
        return
    BK.mkdir(parents=True, exist_ok=True)
    bak = BK / ("w76c_" + F1.name)
    bak.write_bytes(b)
    F1.write_bytes(s.encode("utf-8-sig" if bom else "utf-8"))
    print("✓ 已寫入；備份：%s" % bak)


if __name__ == "__main__":
    main()
