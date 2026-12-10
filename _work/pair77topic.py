# -*- coding: utf-8 -*-
"""第七十七波之尺：板塊專題號對合（卷二第十九章四板塊）

職守：板塊標題所宣之「（專題 NN、NN、NN、NN）」須與該板塊下實有之
      「#### 〔專題 NN〕」標題集合一致；並核全書十六專題齊 01–16、無重複。
      既有 `pairrefchk` 只核章／案指針，`pair50audit` 只核鏡卡座次，俱不守此職。

用法：python -X utf8 _work/pair77topic.py
退碼：0＝合；1＝有不合（並印出宣／實之差）。
"""
from __future__ import annotations

import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE = Path(os.environ.get("PAIR50BOOKS", str(ROOT)))
F2 = BASE / "原稿/如法推尋：僧伽憲政、法權審理與修復正義.txt"

RX_BLOCK = re.compile(r"^###\s*第([一二三四])板塊[：:](.*?)（專題\s*([0-9、\s]+)）\s*$")
RX_TOPIC = re.compile(r"^#{3,5}\s*〔專題\s*(\d+)〕")
RX_ANY_BLOCK = re.compile(r"^###\s*第[一二三四]板塊")
RX_CHAP = re.compile(r"^##\s*第[一二三四五六七八九十]+章")


def main() -> int:
    lines = F2.read_text(encoding="utf-8").replace("\r\n", "\n").split("\n")
    blocks = []
    for i, l in enumerate(lines):
        m = RX_BLOCK.match(l)
        if m:
            nums = [int(x) for x in re.findall(r"\d+", m.group(3))]
            blocks.append((i, m.group(1), m.group(2).strip(), nums))

    print("■ 板塊專題號對合｜卷二・行 %d" % len(lines))
    bad = 0
    seen: list[int] = []
    for k, (i, cn, title, claim) in enumerate(blocks):
        end = len(lines)
        for j in range(i + 1, len(lines)):
            if RX_ANY_BLOCK.match(lines[j]) or RX_CHAP.match(lines[j]):
                end = j
                break
        real = []
        for j in range(i + 1, end):
            m = RX_TOPIC.match(lines[j])
            if m:
                real.append(int(m.group(1)))
        seen.extend(real)
        ok = sorted(claim) == sorted(real)
        bad += 0 if ok else 1
        print("  %s 第%s板塊「%s」" % ("✓" if ok else "✗", cn, title[:22]))
        print("      宣 %s｜實 %s%s"
              % ("、".join("%02d" % x for x in claim),
                 "、".join("%02d" % x for x in real) if real else "無",
                 "" if ok else "  ✗ 不合"))

    dup = sorted({x for x in seen if seen.count(x) > 1})
    missing = [x for x in range(1, 17) if x not in seen]
    print("  專題總數 %d｜齊 01–16 %s｜重複 %s｜缺 %s"
          % (len(seen), "✓" if not missing else "✗", dup or "無", missing or "無"))
    if dup or missing:
        bad += 1

    print("\n退碼 %d（0＝板塊宣實相合、十六專題齊而無重）" % (0 if bad == 0 else 1))
    return 0 if bad == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
