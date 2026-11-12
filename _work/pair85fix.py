# -*- coding: utf-8 -*-
"""第八十五波：外路兩報之收（末四硬傷）——文字四條

用法：
    python -X utf8 _work/pair85fix.py            # 乾跑
    python -X utf8 _work/pair85fix.py --write    # 備份後寫入
"""
from __future__ import annotations

import hashlib
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
F1 = ROOT / "起心動念：四分律的心智顯微鏡與唯識解剖.txt"
F2 = ROOT / "如法推尋：僧伽憲政、法權審理與修復正義.txt"
BAK = ROOT / "_archive" / "備份" / "AI清理前"

EDITS: list[tuple[Path, str, str, str]] = [
    (F2, "專題出處概括",
     "其中〔專題 03〕（卷四十四至四十五・呵責犍度）與〔專題 08〕（卷三十八・皮革犍度）出自二十犍度，取其在代理越權與制度賦能之法理；餘十四則俱出調部。故仍以『調部專題』為名，而實兼採犍度，讀者幸察。",
     "其中〔專題 03〕（卷四十四至四十五・呵責犍度）與〔專題 08〕（卷三十八・皮革犍度）出自二十犍度，取其在代理越權與制度賦能之法理；〔專題 13〕出初分單提法（卷十一至二十一・波逸提法第十二條），取其在言語抗拒程序之獨立罪名；**餘十三則俱出調部**。故仍以『調部專題』為名，而實兼採犍度與單提，讀者幸察。"),

    (F2, "修合別住重開白四",
     "**不重開白四、不撤原羯磨**（同屬一僧殘治法之續行），亦不併加為 40 日。",
     "**依律另召白四羯磨，改與三十日修合別住**；前已服之 3 日准予折抵，續服 27 日，亦不併加為 40 日。"),

    (F1, "第三值之界",
     "* **第三值之界**：第三值唯向**行為人**之手段而發，**絕不得援以限制被害人或潛在被害人之行動自由**——以「汝不應獨行」卸保護之責者，非第三值，乃倒置。",
     "* **第三值之界**：第三值原則上唯向**行為人**之手段而發；**不得以「汝不應獨行」云云，將防護之責轉嫁被害人**——如此即非第三值，乃倒置。至若**常住為護念潛在被害人所設之避險戒**（如「比丘尼不應獨至如是經行處」），其本質屬**人身安全庇護職責**，非對行為人之禁制，亦不得演化為對受害者的道德譴責。"),

    (F1, "避險禁令定性",
     "3. **安全避險禁令（第三值）**：宣告無犯之後，下達預防禁令：*「比丘尼不應獨至如是經行處！」* 敕令女眾不得獨行險僻，常住負有人身安全庇護之責。",
     "3. **安全避險禁令（庇護職責，非第三值）**：宣告無犯之後，下達預防禁令：*「比丘尼不應獨至如是經行處！」* 此屬常住之人身安全庇護職責，非對行為人之第三值禁制；亦不得據此謂受害者有過。"),

    (F1, "生活場域承上",
     "| **僧團事務（知見）** | **邪見 ╳ 邊見** | 惡見、邊執 |",
     "| **—（承上）** | **邪見 ╳ 邊見** | 惡見、邊執 |"),
]


def main() -> int:
    write = "--write" in sys.argv
    files: dict[Path, tuple[bytes, bool, str]] = {}
    for p in (F1, F2):
        b = p.read_bytes()
        files[p] = (b, b.startswith(b"\xef\xbb\xbf"), b.decode("utf-8-sig"))

    ok = True
    for p, label, old, new in EDITS:
        _, _, s = files[p]
        n = s.count(old)
        print("%s %-18s 命中 %d" % ("✓" if n == 1 else "✗", label, n))
        if n != 1:
            ok = False
            continue
        files[p] = (files[p][0], files[p][1], s.replace(old, new, 1))

    if not ok:
        print("\n✗ 有條目非唯一命中，中止（未寫入）")
        return 1
    print("\n共 %d 條，全部唯一命中。" % len(EDITS))
    if not write:
        print("（乾跑；加 --write 落盤）")
        return 0

    BAK.mkdir(parents=True, exist_ok=True)
    for p in (F1, F2):
        b, bom, s = files[p]
        dst = BAK / ("w85_" + p.name)
        shutil.copy2(p, dst)
        p.write_bytes(s.encode("utf-8-sig" if bom else "utf-8"))
        nb = p.read_bytes()
        lf, crlf = nb.count(b"\n"), nb.count(b"\r\n")
        print("✓ %s｜行 %d｜B %d｜CRLF %d｜裸 LF %d｜sha %s"
              % (p.name[:6], lf + 1, len(nb), crlf, lf - crlf,
                 hashlib.sha256(nb).hexdigest()[:12]))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
