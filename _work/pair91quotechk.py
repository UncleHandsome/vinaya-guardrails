# -*- coding: utf-8 -*-
"""pair91quotechk —— 引文分級尺

職守：獨立之『…』（前後無「」包夾）中，若為逐字律文而誤掛雙引號，即報紅。
判準：凡例「」＝逐字、「』」＝撮述。嵌套於「」內者不在此尺（層級正確）。

排除（非逐字，不報）：
  · 名相與制度名（如『與學羯磨』『壞鬼神村』）
  · 撮述、推論（如『推定不得創極刑』）
  · 公案、經論他書（如『道得即救取貓兒』）
  · 附錄二「律意」欄之整段撮述（行首為表格且含「律意：」）

用法：python -X utf8 _work/pair91quotechk.py
      退碼 0＝無誤掛；1＝有誤掛（逐條列出）
"""
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE = Path(os.environ.get("PAIR50BOOKS", str(ROOT)))
BOOKS = [
    BASE / "原稿/起心動念：四分律的心智顯微鏡與唯識解剖.txt",
    BASE / "原稿/如法推尋：僧伽憲政、法權審理與修復正義.txt",
]

# 逐字律文之特徵（出現其一即疑為逐字）
RX_LAW = re.compile(
    r"若比丘|若比丘尼|佛言|白如是|大德僧聽|僧忍默然|波羅夷|僧伽婆尸沙|偷蘭遮|"
    r"波逸提|突吉羅|不應爾|無犯，不應作|不應作如是事|當作是|應作白|自今已去|若教人|不得共"
)
# 明顯非逐字者（名相、撮述、公案）——含此則排除
RX_SKIP = re.compile(
    r"羯磨（|推定|之N|決意未滿|道得即|貓兒|壞鬼神村|壞生草木|五百守園人|畢陵伽村|"
    r"瓶沙王忘期|提婆達伴黨|罪名之審|第五波羅夷|毀呰語|無犯，不應作如是|得突吉羅罪|"
    # 單一罪名術語（如『尼薩耆波逸提』『惡口突吉羅』）：凡例以術語作『』為正格，非逐字律文
    # 帶品第之罪名（『上品偷蘭遮』『中、下品偷蘭遮』）同屬術語；
    # 含「某甲」者為法式模板（說欲詞等），非逐字，亦不在逮
    r"^[上中下品、尼薩耆波羅夷僧伽婆尸沙偷蘭遮波逸提突吉羅惡口提舍尼眾學法]{2,12}$|某甲"
)


def scan(path: Path):
    L = path.read_bytes().decode("utf-8-sig").split("\r\n")
    depth = 0
    out = []
    for i, l in enumerate(L):
        if l.startswith("|") and ("律意：" in l or "〔撮述〕" in l):
            continue                      # 附錄二撮述欄，整段不論（撮述中之引語用『』，層級正確）
        j = 0
        while j < len(l):
            c = l[j]
            if c == "「":
                depth += 1
            elif c == "」":
                depth = max(0, depth - 1)
            elif c == "『":
                k = l.find("』", j + 1)
                if k > 0:
                    inner = l[j + 1:k]
                    if depth == 0 and RX_LAW.search(inner) and not RX_SKIP.search(inner):
                        out.append((i + 1, inner))
                    j = k
            j += 1
    return out


def main():
    total = 0
    for p in BOOKS:
        hits = scan(p)
        print("■ %s：誤掛 %d 處" % (p.name[:12], len(hits)))
        for ln, s in hits:
            print("   L%-5d 『%s』" % (ln, s[:60]))
        total += len(hits)
    print("—— 合計 %d 處%s" % (total, "　✓ 全綠" if total == 0 else "　✗ 有誤掛"))
    sys.exit(0 if total == 0 else 1)


if __name__ == "__main__":
    main()
