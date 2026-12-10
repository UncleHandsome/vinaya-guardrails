# -*- coding: utf-8 -*-
"""第七十六波之尺：跨段重出（散文長句）

職守：同一冊內，散文之長句（≥18 字，去空白計）出現兩次以上者，報之。
      既有 `pairclose` 甲軸只逮**相鄰**重出；隔 `***`、留白標題、章節者即漏。
      第七十六波親踩：卷二 p.44／p.69 之整段重出，隔分隔線與留白標題，甲軸未逮。

管轄：圍欄外、非標題、非表格、非引文（`>` 與「」『』）、非目錄（含……）、
      非列點（`*`／`-`／縮進）。只問散文正文之整句重出。

用法：python -X utf8 _work/pair76dup.py
退碼：0＝無重出；1＝有重出。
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

RX_SENT = re.compile(r"[^。！？；]+[。！？；]")
MIN = 18
# 律典套語與固定結語：跨案重複屬正常，不入管轄
WHITE = (
    "僧忍默然故", "是事如是持", "願樂欲聞", "一時佛在", "佛言", "諸比丘",
    "爾時", "時有", "白佛言", "佛告", "不得", "不應", "若比丘", "若比丘尼",
    "波羅夷", "僧伽婆尸沙", "波逸提", "突吉羅", "偷蘭遮", "懺悔",
)


def fence_mask(lines: list[str]) -> list[bool]:
    m, f = [], False
    for l in lines:
        if re.match(r"^\s*```", l):
            f = not f
            m.append(True)
            continue
        m.append(f)
    return m


def prose(l: str) -> bool:
    s = l.strip()
    if not s:
        return False
    if s.startswith(">"):                       # 留白引文：納入，但律文引文（帶「」）仍排除
        body = s.lstrip(">").strip()
        if not body:
            return False
        return not any(ch in body for ch in "「」『』")
    if s[0] in "#|*`-─═" or l.startswith("  "):
        return False
    if "……" in s or "…" in s:
        return False
    return True


def main() -> int:
    total = 0
    print("■ 跨段重出（散文長句 ≥%d 字）" % MIN)
    for src in BOOKS:
        lines = src.read_text(encoding="utf-8").replace("\r\n", "\n").split("\n")
        mask = fence_mask(lines)
        bag: dict[str, list[int]] = {}
        for i, l in enumerate(lines):
            if mask[i] or not prose(l):
                continue
            for m in RX_SENT.finditer(l):
                s = re.sub(r"\s+", "", m.group(0))
                if len(s) < MIN:
                    continue
                if any(w in s for w in WHITE):
                    continue
                bag.setdefault(s, []).append(i + 1)
        dups = {s: v for s, v in bag.items() if len(v) >= 2}
        print("  %s｜散文長句 %d 型｜重出 %d 型"
              % (src.name[:6], len(bag), len(dups)))
        for s, v in sorted(dups.items(), key=lambda x: (-len(x[0]), x[1][0])):
            print("     · %d 次｜行 %s｜「%s」" % (len(v), v, s[:52]))
        total += len(dups)

    print("\n重出合計 %d 型" % total)
    print("退碼 %d（0＝無跨段重出）" % (0 if total == 0 else 1))
    return 0 if total == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
