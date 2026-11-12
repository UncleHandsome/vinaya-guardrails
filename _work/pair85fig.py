# -*- coding: utf-8 -*-
"""第八十五波之二：圖表重排

  甲 板塊四圖：三欄（08、12、15）→ 四欄（補 13 言語抗拒）。
  乙 出罪二十人圖：B 組 5→4（狂癡移出）、C 組 7→8（狂癡入 C，法權暫停非戒體毀損）；
     編號重排 A 1–3、B 4–7、C 8–15；〔防濫〕移出圍欄，改「第十一款」。

用法：
    python -X utf8 _work/pair85fig.py            # 乾跑
    python -X utf8 _work/pair85fig.py --write    # 備份後寫入
"""
from __future__ import annotations

import hashlib
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
F2 = ROOT / "如法推尋：僧伽憲政、法權審理與修復正義.txt"
BAK = ROOT / "_archive" / "備份" / "AI清理前"

FIG_BLOCK4 = """```text
                  【板塊四：程序法益與賦能治理法相】
                                   │
   ┌──────────────┬──────────────┴──────────────┬──────────────┐
   ▼              ▼                             ▼              ▼
【專題 08：賦能】【專題 12：程序】【專題 13：言語】【專題 15：調解】
 泥水褰衣發明鉤紐，便宜行事破壞程序，妄作異語惱他單提，穿梭傳話令彼懺悔，
 以工具代替懲戒    大眾全結突吉羅    依法申辯不在此限  實質阻卻兩舌
```"""

FIG_EXCLUDE = """```text
                  【出罪二十人·非法足數十五類排除清單】
                                   │
   ┌───────────────────────────────┼───────────────────────────────┐
   ▼                               ▼                               ▼
【A組：身分非大僧（3類）】         【B組：戒體具大障（4類）】       【C組：法權受限/不清淨（8類）】
 1. 被出罪者本人                    4. 波羅夷自壞者                  8. 行別住人
 2. 未受大戒人（沙彌/沙彌尼/式叉）  5. 五逆難法之屬                  9. 行摩那埵人
 3. 與學比丘                        6. 身心報障之屬                 10. 滿摩那埵位未出罪者
                                    7. 體制破法之屬                 11. 身懷僧殘經人舉報在案者
                                                                    12. 三舉羯磨未解者（停止共住）
                                                                    13. 受調羯磨未解者（呵/擯/依/下）
                                                                    14. 持異見之別部僧
                                                                    15. 狂癡羯磨期間者（法權暫停，戒體未損）
```

> **〔防濫〕** 前項第十一款之舉報，須即時查核；惡意檢舉者依作疑惱戒反坐，不得以久懸之舉報凍結出罪。"""


def block_of(lines: list[str], title: str) -> tuple[int, int] | None:
    i = next((k for k, l in enumerate(lines) if title in l), -1)
    if i < 0:
        return None
    a = i
    while a >= 0 and not lines[a].strip().startswith("```"):
        a -= 1
    b = i
    while b < len(lines) and not (lines[b].strip() == "```" and b > i):
        b += 1
    if a < 0 or b >= len(lines):
        return None
    return a, b


def main() -> int:
    write = "--write" in sys.argv
    b = F2.read_bytes()
    bom = b.startswith(b"\xef\xbb\xbf")
    s = b.decode("utf-8-sig")
    lines = s.split("\r\n")

    jobs = [
        ("板塊四圖", "【板塊四：程序法益與賦能治理法相】", FIG_BLOCK4, 1),
        ("出罪名冊", "【出罪二十人·非法足數十五類排除清單】", FIG_EXCLUDE, 1),
    ]
    ok = True
    # 由後往前替換，免行號位移
    for label, title, new, want in jobs:
        r = block_of(lines, title)
        if not r:
            print("✗ %s：找不到圍欄" % label)
            ok = False
            continue
        a, bb = r
        old = "\r\n".join(lines[a:bb + 1])
        # 出罪圖需連同其後空行與〔防濫〕一併吞掉（防濫原在圍欄內）
        print("%s %-10s L%d-%d｜%d 行" % ("✓" if old else "✗", label, a + 1, bb + 1, bb - a + 1))
        lines[a:bb + 1] = new.split("\n")
        # 若原圖後緊接空行與殘留〔防濫〕（舊圖含之），清理
        k = a + len(new.split("\n"))
        while k < len(lines) and lines[k].strip() == "":
            k += 1
        if k < len(lines) and "〔防濫〕" in lines[k]:
            del lines[k]

    if not ok:
        print("\n✗ 中止（未寫入）")
        return 1

    out = "\r\n".join(lines)
    print("\n新行數 %d" % (out.count("\r\n") + 1))
    if not write:
        print("（乾跑；加 --write 落盤）")
        return 0

    BAK.mkdir(parents=True, exist_ok=True)
    dst = BAK / ("w85b_" + F2.name)
    shutil.copy2(F2, dst)
    F2.write_bytes(out.encode("utf-8-sig" if bom else "utf-8"))
    nb = F2.read_bytes()
    lf, crlf = nb.count(b"\n"), nb.count(b"\r\n")
    print("✓ %s｜行 %d｜B %d｜CRLF %d｜裸 LF %d｜sha %s"
          % (F2.name[:6], lf + 1, len(nb), crlf, lf - crlf,
             hashlib.sha256(nb).hexdigest()[:12]))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
