# -*- coding: utf-8 -*-
"""第八十一波之尺：案卷卡序（待診・只報不紅）

職守：逐節列出案卷卡之出現序，點名三形，供作者裁，不逕判病：
  甲 同節逆序——前卡純號大於後卡（如 13 → 12）。
  乙 子母分離——帶字母之子案（03A／19A／37A／69A／70A／82A／96A）與其母案
     （03／19／37／69／70／82／96）不在同節，或母案反在其後。
  丙 子案孤立——全書並無其母案（真孤立）。

此尺不設退碼（恆 0）：卡序之先後，凡例已明「不以號次推其前後」，
故只作待診之帳；要不要動，屬作者取捨。

用法：python -X utf8 _work/pair81cardorder.py
"""
from __future__ import annotations

import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE = Path(os.environ.get("PAIR50BOOKS", str(ROOT)))
F1 = BASE / "原稿/起心動念：四分律的心智顯微鏡與唯識解剖.txt"

RX_SEC = re.compile(r"^#{2,4}\s*(第[一二三四五六七八九十]+節.*)$")
RX_CARD = re.compile(r"^#{3,5}\s*【案卷\s*([0-9]+)([A-Z]?)】")


def main() -> int:
    lines = F1.read_text(encoding="utf-8").replace("\r\n", "\n").split("\n")
    sec, cards = "", []
    groups: list[tuple[str, list[tuple[int, str, int, str]]]] = []
    allbase: set[int] = set()

    def flush() -> None:
        if cards:
            groups.append((sec, list(cards)))

    for i, l in enumerate(lines):
        m = RX_SEC.match(l)
        if m:
            flush()
            sec, cards = m.group(1).strip(), []
            continue
        m = RX_CARD.match(l)
        if m:
            raw, suf = m.group(1), m.group(2)
            cards.append((i + 1, raw, int(raw), suf))
            if not suf:
                allbase.add(int(raw))
    flush()

    print("■ 案卷卡序（待診・只報不紅）｜卷一・節 %d｜全書母案 %d" % (len(groups), len(allbase)))
    a = b = c = 0
    for sec, cs in groups:
        if len(cs) < 2:
            continue
        flags = []
        nums = [(raw, n, suf) for _, raw, n, suf in cs]
        for k in range(1, len(nums)):
            if nums[k][2] == "" and nums[k - 1][2] == "" and nums[k][1] < nums[k - 1][1]:
                flags.append("甲 逆序 %s→%s" % (nums[k - 1][0], nums[k][0]))
                a += 1
        base_pos = {n: pos for pos, (raw, n, suf) in enumerate(nums) if suf == ""}
        for pos, (raw, n, suf) in enumerate(nums):
            if not suf:
                continue
            if n in base_pos:
                if base_pos[n] > pos:
                    flags.append("乙 子母分離 %s%s 先於母案 %02d（同節）" % (raw, suf, n))
                    b += 1
            elif n in allbase:
                flags.append("乙 子母分離 %s%s 與母案 %02d 不同節" % (raw, suf, n))
                b += 1
            else:
                flags.append("丙 子案孤立 %s%s（全書無母案）" % (raw, suf))
                c += 1
        if flags:
            print("  %s" % sec[:34])
            print("     序 %s" % " → ".join(raw + suf for raw, _, suf in nums))
            for f in dict.fromkeys(flags):
                print("     · %s" % f)

    print("\n合計：甲 逆序 %d｜乙 子母分離 %d｜丙 子案孤立 %d" % (a, b, c))
    print("此尺恆退 0：卡序屬作者取捨，只列待診之帳。")
    return 0


if __name__ == "__main__":
    sys.exit(main())
