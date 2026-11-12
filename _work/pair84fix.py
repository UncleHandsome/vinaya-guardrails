# -*- coding: utf-8 -*-
"""第八十四波：外路三報之收（卷一為主）——硬錯九處

用法：
    python -X utf8 _work/pair84fix.py            # 乾跑
    python -X utf8 _work/pair84fix.py --write    # 備份後寫入
"""
from __future__ import annotations

import hashlib
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
F1 = ROOT / "起心動念：四分律的心智顯微鏡與唯識解剖.txt"
BAK = ROOT / "_archive" / "備份" / "AI清理前"

EDITS: list[tuple[str, str, str]] = [
    ("五十心所→五十一",
     "第三級【查考】 五十心所之名相",
     "第三級【查考】 五十一心所之名相"),

    ("案18三處俱有之不實",
     "3. **重罪阻卻・輕罪另結**（非第三值）：三處俱有「**無犯，不應爾**」——前半句依正理一（心事相應）免責，後半句依正理二（世間信心）宣示預防禁約：**通道即刻關閉**，後人不得以「我無欲心」為由，行折辱之事。",
     "3. **重罪阻卻・輕罪另結**（非第三值）：三處俱有「**無犯**」；唯第一處（酸漿灑女根）作「**不應爾**」，餘二處各結「打女人突吉羅」「以惡言突吉羅」——前半句依正理一（心事相應）免責；第一處之「不應爾」依正理二（世間信心）示警，後二處則另結輕罪，非同一第三值。"),

    ("案18非第三值之前後統一",
     "（本冊【案卷 05】『無犯，不應作！』・【案卷 07】『無犯，而不應與洗！』・【案卷 18】『無犯，不應爾』三處俱其證）。",
     "（本冊【案卷 05】『無犯，不應作！』・【案卷 07】『無犯，而不應與洗！』二處俱其證；至【案卷 18】則為重罪阻卻而輕罪另結，非第三值，見該卡法相層）。"),

    ("十一組場域重複",
     "| **僧團事務** | **邪見 ╳ 邊見** | 惡見、邊執 |",
     "| **僧團事務（知見）** | **邪見 ╳ 邊見** | 惡見、邊執 |"),

    ("勝解不滿（盜）",
     "**偷蘭遮（決意動搖、勝解不滿，法定降階中罪）**",
     "**偷蘭遮（決意動搖、勝解未生——猶豫境勝解全無，法定降階中罪）**"),

    ("勝解不滿（殺）",
     "**偷蘭遮（生疑不免、勝解不滿，法定降階中罪）**",
     "**偷蘭遮（生疑不免、勝解未生——猶豫境勝解全無，法定降階中罪）**"),

    ("捨受三層標題",
     "* **捨受之三層（補）**：①**五識相應之苦受**",
     "* **受之三層（補）：苦受・捨受・聖者之捨**：①**五識相應之苦受**"),

    ("反坐用詞",
     "舉報人本人**反坐結僧伽婆尸沙（僧殘）重罪**；",
     "舉報人本人**依無根謗戒結僧伽婆尸沙（僧殘）重罪**（非波羅夷同罪反坐）；"),

    ("移轉管轄前文自限",
     "  · 宣畢，我的行法天數在法界即刻合法凍結存檔；我在外避險期間\r\n    絕不構成失宿，原寺單方作成之歸零重置自始無效。",
     "  · 宣畢，我的行法天數即刻凍結存檔（**本書所立之避險權宜，非律制之凍結**；\r\n    律制出界即失宿，見段末〔本書之解〕）；我在外避險期間\r\n    不依原寺單方歸零重置計算。"),

    ("附錄四模擬與真案之別",
     "為見六閘於諸罪相之動態過濾，精選六類跨領域案例，分「初環」「次終環」雙表對照：",
     "為見六閘於諸罪相之動態過濾，精選六類跨領域案例，分「初環」「次終環」雙表對照（檢核案一、二為境想公式之**模擬題**；案10 以下為**真案**）："),
]


def main() -> int:
    write = "--write" in sys.argv
    b = F1.read_bytes()
    bom = b.startswith(b"\xef\xbb\xbf")
    s = b.decode("utf-8-sig")

    ok = True
    for label, old, new in EDITS:
        n = s.count(old)
        print("%s %-22s 命中 %d" % ("✓" if n == 1 else "✗", label, n))
        if n != 1:
            ok = False
            continue
        s = s.replace(old, new, 1)

    if not ok:
        print("\n✗ 有條目非唯一命中，中止（未寫入）")
        return 1
    print("\n共 %d 條，全部唯一命中。" % len(EDITS))
    if not write:
        print("（乾跑；加 --write 落盤）")
        return 0

    BAK.mkdir(parents=True, exist_ok=True)
    dst = BAK / ("w84_" + F1.name)
    shutil.copy2(F1, dst)
    F1.write_bytes(s.encode("utf-8-sig" if bom else "utf-8"))
    nb = F1.read_bytes()
    lf, crlf = nb.count(b"\n"), nb.count(b"\r\n")
    print("✓ %s｜行 %d｜B %d｜CRLF %d｜裸 LF %d｜sha %s｜備份 %s"
          % (F1.name[:6], lf + 1, len(nb), crlf, lf - crlf,
             hashlib.sha256(nb).hexdigest()[:12], dst.name))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
