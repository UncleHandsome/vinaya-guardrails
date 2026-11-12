# -*- coding: utf-8 -*-
"""第七十六波之三：回退「給孤獨食」之誤改，並補 p.24 孤行、p.80 無記身受。

量得：《四分律》原文明作「給孤獨食」（40 見），係律典原生名，非錯字；
前批改「給孤獨長者」是自犯，今回退。另 p.80 把受害者的自主神經反射
稱「無記身受」，改「無記之生理反射，非受」。

用法：
  python -X utf8 _work/pair76fix3.py
  python -X utf8 _work/pair76fix3.py --write
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
F1 = ROOT / "起心動念：四分律的心智顯微鏡與唯識解剖.txt"
F2 = ROOT / "如法推尋：僧伽憲政、法權審理與修復正義.txt"
BK = ROOT / "_archive" / "備份" / "AI清理前"

EDITS = [
    ("F1", 681, "去受持度量一切起心動念的八把天平尺，理順五大裁量階梯，讓慈悲與智慧在天平兩端，巍然平準。",
     "度量起心動念的八把天平尺，理順五階裁量，讓慈悲與智慧在天平兩端，巍然平準。"),
    ("F1", 2783, "【無記身受 vs 犯罪受樂】", "【無記反射 vs 犯罪受樂】"),
    ("F1", 2785, "嚴格定性為「無記身受」；", "嚴格定性為「無記之生理反射」，非「受」；"),
    ("F2", 208, "**給孤獨長者**（通行名給孤獨長者、須達多）",
     "**給孤獨食**（通行名給孤獨長者、須達多）"),
    ("F2", 5526, "| **給孤獨長者** | 須達多、給孤獨長者 |",
     "| **給孤獨食** | 須達多、給孤獨長者 |"),
]


def load(p):
    b = p.read_bytes()
    return b, b.decode("utf-8-sig").split("\r\n"), b.startswith(b"\xef\xbb\xbf")


def main():
    write = "--write" in sys.argv
    data = {t: load(p) for t, p in (("F1", F1), ("F2", F2))}
    outs, hits, misses = {}, [], []
    for tag in ("F1", "F2"):
        b, lines, bom = data[tag]
        emap = {}
        for t, n, old, new in EDITS:
            if t == tag:
                emap.setdefault(n, []).append((old, new))
        out = []
        for i, line in enumerate(lines, 1):
            cur = line
            for old, new in emap.get(i, []):
                if old in cur:
                    cur = cur.replace(old, new, 1)
                    hits.append((tag, i, old[:40]))
                else:
                    misses.append((tag, i, old[:50]))
            out.append(cur)
        outs[tag] = (b, out, bom)
    for h in hits:
        print("✓ %s L%d｜%s" % h)
    for m in misses:
        print("✗ %s L%d｜%s" % m)
    print("命中 %d｜失配 %d" % (len(hits), len(misses)))
    if misses:
        sys.exit(1)
    if not write:
        print("（dry run；加 --write 才落盤）")
        return
    BK.mkdir(parents=True, exist_ok=True)
    for tag, p in (("F1", F1), ("F2", F2)):
        b, out, bom = outs[tag]
        bak = BK / ("w76d_" + p.name)
        bak.write_bytes(b)
        p.write_bytes("\r\n".join(out).encode("utf-8-sig" if bom else "utf-8"))
        print("✓ 寫入 %s；備份 %s" % (p.name, bak))


if __name__ == "__main__":
    main()
