# -*- coding: utf-8 -*-
"""第八十波之尺：鏡卡位置（硬閘）

職守：`〔部派之鏡・X〕` 須落在節界（節首或節末），不得夾在單一案卷卡的
      層題之間（如「一、【現象層】」與「二、【解剖層】」之間）。
      第七十六波親踩：卷一案卷 82A 之現象層與解剖層之間曾橫切一整塊鏡卡，
      而 `pair50audit` 七軸全綠——蓋其審數、名、座次、引文、卷次，不審位置。

判定：鏡卡前後最近之標題，若俱為案卷內部層題（`#{4,5}` 且以「一、」至「五、」
      起首），即為夾在單案內部 → 違規。前為節題、或後為節題／案卷卡題者，合規。

用法：python -X utf8 _work/pair80mirrorpos.py
退碼：0＝無夾切；1＝有夾切。
"""
from __future__ import annotations

import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE = Path(os.environ.get("PAIR50BOOKS", str(ROOT)))
BOOKS = [BASE / "原稿/起心動念：四分律的心智顯微鏡與唯識解剖.txt",
         BASE / "原稿/如法推尋：僧伽憲政、法權審理與修復正義.txt"]

RX_MIRROR = re.compile(r"〔部派之鏡")
RX_HEAD = re.compile(r"^(#{3,5})\s*(.+)$")
RX_LAYER = re.compile(r"^[一二三四五]、\s*【")   # 案卷內部層題之形：「一、【現象層】」


def nearest(lines: list[str], i: int, step: int) -> tuple[int, str, str] | None:
    j = i + step
    while 0 <= j < len(lines):
        m = RX_HEAD.match(lines[j])
        if m:
            return j + 1, m.group(1), m.group(2).strip()
        j += step
    return None


def main() -> int:
    total = bad = 0
    print("■ 鏡卡位置（硬閘）")
    for src in BOOKS:
        lines = src.read_text(encoding="utf-8").replace("\r\n", "\n").split("\n")
        hits = []
        for i, l in enumerate(lines):
            if not RX_MIRROR.search(l):
                continue
            if l.lstrip().startswith("*"):          # 凡例說明行，非卡
                continue
            total += 1
            prev = nearest(lines, i, -1)
            nxt = nearest(lines, i, +1)
            p_ok = bool(prev and len(prev[1]) >= 4 and RX_LAYER.match(prev[2]))
            n_ok = bool(nxt and len(nxt[1]) >= 4 and RX_LAYER.match(nxt[2]))
            if p_ok and n_ok:
                bad += 1
                hits.append((i + 1, l.strip()[:44], prev, nxt))
        print("  %s｜鏡卡 %d 處｜夾切 %d" % (src.name[:6], sum(
            1 for l in lines if RX_MIRROR.search(l) and not l.lstrip().startswith("*")), len(hits)))
        for k, s, p, n in hits:
            print("     ✗ L%d「%s」" % (k, s))
            print("        前 L%d %s %s" % (p[0], p[1], p[2][:30]))
            print("        後 L%d %s %s" % (n[0], n[1], n[2][:30]))

    print("\n鏡卡合計 %d 處｜夾切 %d 處" % (total, bad))
    print("退碼 %d（0＝鏡卡俱落節界）" % (0 if bad == 0 else 1))
    return 0 if bad == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
