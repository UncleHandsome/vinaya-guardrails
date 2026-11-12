# -*- coding: utf-8 -*-
"""第七十六波・卷二 p.76 鏡卡橫切之移位（卷一）。

原文：〔部派之鏡・顧影自憐〕三行，夾在【案卷 82A】的「一、現象層」與
「二、解剖層」之間。本器將其移至第三節節首（節題之後、第一案之前），
使其成為節首鏡，與全書其他節首鏡同式。

用法：
  python -X utf8 _work/pair76move.py            # dry run
  python -X utf8 _work/pair76move.py --write    # 備份後寫入
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
F1 = ROOT / "起心動念：四分律的心智顯微鏡與唯識解剖.txt"
BK = ROOT / "_archive" / "備份" / "AI清理前"
HEAD = "### 第三節　靈性自戀與成就焦慮：炫示證量與經行流血"
MARK = "> **〔部派之鏡・顧影自憐〕**"


def main():
    write = "--write" in sys.argv
    b = F1.read_bytes()
    bom = b.startswith(b"\xef\xbb\xbf")
    lines = b.decode("utf-8-sig").split("\r\n")

    hi = next(i for i, l in enumerate(lines) if l.strip() == HEAD)
    si = next(i for i, l in enumerate(lines) if l.startswith(MARK))
    block = lines[si:si + 3]
    assert block[1].strip() == ">", "第二行非空引文行"
    assert block[2].startswith("> 二戒所刺者"), "第三行非鏡文"

    print("節題 L%d｜%s" % (hi + 1, lines[hi]))
    print("鏡卡 L%d-%d｜%s" % (si + 1, si + 3, block[0][:60]))
    print("前一行 L%d｜%s" % (si, lines[si - 1][:60]))
    print("後一行 L%d｜%s" % (si + 4, lines[si + 3][:60]))

    # 移除
    rest = lines[:si] + lines[si + 3:]
    # 重新定位節題（移除若在節題前，索引會移；此處鏡在節題後，故 hi 不變）
    hi2 = next(i for i, l in enumerate(rest) if l.strip() == HEAD)
    # 插在節題後的第一個空行之後
    j = hi2 + 1
    while j < len(rest) and rest[j].strip() == "":
        j += 1
    new = rest[:j] + [""] + block + [""] + rest[j:]
    # 收斂連三空行
    out = []
    for l in new:
        if l.strip() == "" and out and out[-1].strip() == "" and len(out) >= 2 and out[-2].strip() == "":
            continue
        out.append(l)

    print("改前 %d 行 → 改後 %d 行" % (len(lines), len(out)))
    print("插入位置：節題 L%d 之後、下一案 L%d 之前" % (hi2 + 1, j + 1))
    if not write:
        print("（dry run；加 --write 才落盤）")
        return
    BK.mkdir(parents=True, exist_ok=True)
    bak = BK / ("w76b_" + F1.name)
    bak.write_bytes(b)
    F1.write_bytes("\r\n".join(out).encode("utf-8-sig" if bom else "utf-8"))
    print("✓ 已寫入；備份：%s" % bak)


if __name__ == "__main__":
    main()
