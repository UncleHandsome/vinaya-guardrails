# -*- coding: utf-8 -*-
"""第七十七波・真問題續修（不再以「候裁」擋；只修真問題）。

用法：
  python -X utf8 _work/pair77fix.py            # dry run
  python -X utf8 _work/pair77fix.py --write    # 備份後寫入
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
F1 = ROOT / "起心動念：四分律的心智顯微鏡與唯識解剖.txt"
F2 = ROOT / "如法推尋：僧伽憲政、法權審理與修復正義.txt"
BK = ROOT / "_archive" / "備份" / "AI清理前"

EDITS = [
    # 凡例「翻閱目錄後」語序
    ("F1", 172, "翻閱目錄後", "翻閱目錄（見後）後"),
    ("F2", 159, "翻閱目錄後", "翻閱目錄（見後）後"),
    # 十一組表：補「邪見×邊見」，照護列改「現代對位」、警報十一→十二
    ("F1", 1258, "見前文。", "見下表。"),
    ("F1", 1267, "警報十一", "警報十二"),
    # 明相：自然日界，非心理推定
    ("F2", 2507, "證明其心識已經完成了對過失的「接納、沉澱與合理化捂蓋」。",
     "此為律制以自然日界計日，非謂其實際睡眠或心理狀態；心識之接納與否，仍應就個案別判。"),
]

INSERTS = [
    # 十一組表：邪見×邊見一列（插在危機時刻之後、照護之前）
    ("F1", 1266, ["| **僧團事務** | **邪見 ╳ 邊見** | 惡見、邊執 | · **警報十一**：以「一切皆空」撥無因果，或執「戒禁即解脫」而輕毀正見；以邪見為慧、以邊見為定。 |"]),
    # 宗門三峰：硬界說
    ("F1", 3685, ["> **〔界說〕** 此三峰唯用於程序中止與心理降溫，不得用於取供、訊問、逼認或定罪；違者以非法取證論，所取得之自白自始無效。"]),
    # 生命樹 p.19：圖註
    ("F1", 490, ["> **〔圖註〕** 此圖為價值階梯，非生長圖；種子之體見卷首生命之樹。"]),
    # 蘇卑：詮釋界說
    ("F1", 2087, ["> **〔詮釋界說〕** 佛亦當面呵責「不應作是」；此非全盤否定蘇卑之善心，乃就其「以痛證道」之偏而判。"]),
    # 善意信賴：僅及善意第三人
    ("F2", 343, ["> **〔界說〕** 此保護僅及於善意第三人；戒體自始不生，明知瑕疵者不保護。"]),
    # 二十僧：防濫
    ("F2", 3025, ["> **〔防濫〕** 前項第十二款之舉報，須即時查核；惡意檢舉者依作疑惱戒反坐，不得以久懸之舉報凍結出罪。"]),
    # 親教迴避：轉軌
    ("F2", 4946, ["> **〔轉軌〕** 無迴避餘地時，移轉管轄或外請持律客僧；不得以全員迴避為由停擺。"]),
    # 五錢：折算界說
    ("F2", 3806, ["> **〔折算界說〕** 五錢以當地王法之重大盜值為準，不另立死數；跨國／跨時代者，依行為地王法折算。"]),
    # 三十二字：位階界說
    ("F2", 227, ["> **〔位階界說〕** 此為閱讀優先，非教義位階；七佛略戒仍是佛說，心印是本書之攝頌。"]),
    # 幼女：緣起補註
    ("F2", 1032, ["> **〔緣起補註〕** 律文緣起為幼年曾出嫁者；此特許是庇護，非鼓勵童婚。"]),
    # 淨人：勞動法界說
    ("F2", 3745, ["> **〔界說〕** 淨語不變實質勞動關係；現代道場仍須依世俗勞動法。"]),
    # 案數：口徑
    ("F2", 179, ["> **〔口徑〕** 卡 31／案次 33／案號去重 28／子案 7 不入 102；四數各有其法源，非互相矛盾。"]),
    # 性侵：出時樂之證據界說
    ("F2", 4772, ["> **〔證據界說〕** 出時樂之認定，以自白或客觀表業為據；不得以盤詰受害者生理反射代之。"]),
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
        emap, imap = {}, {}
        for t, n, old, new in EDITS:
            if t == tag:
                emap.setdefault(n, []).append((old, new))
        for t, n, rows in INSERTS:
            if t == tag:
                imap.setdefault(n, []).extend(rows)
        out = []
        for i, line in enumerate(lines, 1):
            cur = line
            for old, new in emap.get(i, []):
                if old in cur:
                    cur = cur.replace(old, new, 1)
                    hits.append((tag, i, "EDIT", old[:36]))
                else:
                    misses.append((tag, i, old[:50]))
            out.append(cur)
            for row in imap.get(i, []):
                out.append(row)
                hits.append((tag, i, "INS", row[:36]))
        outs[tag] = (b, out, bom)
    for h in hits:
        print("✓ %s L%d %s｜%s" % h)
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
        bak = BK / ("w77_" + p.name)
        bak.write_bytes(b)
        p.write_bytes("\r\n".join(out).encode("utf-8-sig" if bom else "utf-8"))
        print("✓ 寫入 %s；備份 %s" % (p.name, bak))


if __name__ == "__main__":
    main()
