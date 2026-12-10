# -*- coding: utf-8 -*-
"""第八波・收官之整驗（只量不改）：立四軸，俱他尺不守之職。

  甲 相鄰重出之行——字面刀・插形之刀重跑或併行之敗必現此形（pairfix9 親踩：護一去失即三條變五條）。
  乙 截斷之徵——去殼後句意不接者，其形為『行末讀點（；／，）而下已是新標題／閉柵／卷盡』。
     口徑須緊（初版親踩反向之病：條件寫反，40 處俱為列點續行之正常形）：
     以『：』收尾者乃領起之式，全冊 196 處，非病；列點・表行・引文・圍欄之續以讀點收尾者，
     其下另有同塊之接文，亦非病。唯『一句未竟而下即另起一塊』方是脫文之形（第四章原則三即此）。
  丙 案列之跨行——同塊兩續行（句讀錯置之形）。
  丁 案卷卡數之宣稱對合（第卅九波外路第八報告逮得：卡增一而三處宣稱未隨改）——
     法源＝F1 正文之【案卷】卡（卡數・案號去重・案次三數自算），宣稱＝兩冊「N張案卷／今N卡」之句。
     此乃『數不可自證即不報』之卡數版：歷波補卡只改卡身，從無人回頭數宣稱。

餘軸不重複立：簡形歸 `pairtrim_check`・案號失指歸 `pairrefchk`（跨冊第七律由其認）・
骨架與書籤歸 `pairface`（量的是產物，非源檔）。用法：python -X utf8 _work/pairclose.py
"""
import io
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "_work"))
import pairsimp as PS  # noqa: E402

BOOKS = [ROOT / "原稿/起心動念：四分律的心智顯微鏡與唯識解剖.txt",
         ROOT / "原稿/如法推尋：僧伽憲政、法權審理與修復正義.txt"]
RX_STOP = re.compile(r"[\u4e00-\u9fff\)\]」』][；，][\s　]*$")
MARK = ("#", "```", "|", ">", "*", "-", "─", "═")     # 接文之形：列點・表行・引文・標題
HEAD = ("#", "```")                                    # 截斷之徵：下接標題或圍欄閉柵而句猶未竟


def fence_mask(lines):
    m, f = [], False
    for l in lines:
        if re.match(r"^\s*```", l):
            f = not f
            m.append(True)
            continue
        m.append(f)
    return m


tot = 0
for src in BOOKS:
    lines = src.read_text(encoding="utf-8").replace("\r\n", "\n").split("\n")
    mask = fence_mask(lines)
    print("=" * 72)
    print("■", src.name[:12], "・行 %d（圍欄內 %d 行不入管轄）" % (len(lines), sum(mask)))

    dup = [(i + 1, lines[i][:44]) for i in range(1, len(lines))
           if lines[i].strip() and lines[i] == lines[i - 1] and not mask[i]
           and not re.match(r"^\s*[-—─═|｜*═]+\s*$", lines[i])]
    print("  甲 相鄰重出之行：%d" % len(dup))
    for k, s in dup:
        print("     · L%d「%s」" % (k, s))

    dang = []
    for i, l in enumerate(lines):
        if mask[i] or RX_STOP.search(l.rstrip()) is None:
            continue
        if l.lstrip().startswith(MARK):                 # 列點・表行之領起行本以讀點收尾，非病
            continue
        j = i + 1
        while j < len(lines) and not lines[j].strip():
            j += 1
        nxt = lines[j].strip() if j < len(lines) else ""
        if nxt.startswith(HEAD) or j >= len(lines):      # 一句未竟而下已是新塊／卷盡＝截斷之徵
            dang.append((i + 1, l.strip()[-52:], nxt[:30]))
    print("  乙 截斷之徵（句末讀點而下接標題／閉柵／卷盡・管轄＝圍欄外之散文行）：%d" % len(dang))
    for k, s, x in dang[:14]:
        print("     · L%d「…%s」→ 下「%s」" % (k, s, x))

    # 丙 案列之跨行：同一列點之續行被折成兩行（其間句讀必錯置——前行之『。』落在系列之中）
    #    此軸不問句讀、只問形，故乙軸漏得之形（前事以『。』收者）由是現形（F2 附錄一親逮四處）。
    split = []
    for i in range(1, len(lines)):
        if mask[i] or mask[i - 1]:
            continue
        a, b = lines[i - 1], lines[i]
        if re.match(r"^\s{2,}〔案例", a) and re.match(r"^\s{2,}〔案例", b):
            split.append((i + 1, a.strip()[-24:], b.strip()[:26]))
    print("  丙 案列之跨行（同塊兩續行，句讀錯置之形）：%d" % len(split))
    for k, s, x in split[:12]:
        print("     · L%d 前行「…%s」→ 續「%s…」" % (k, s, x))
    tot += len(dup) + len(dang) + len(split)

# 丁 案卷卡數之宣稱對合（第卅九波外路第八報告：卡增一而三處宣稱未隨改）
#    法源＝F1 正文之【案卷】卡；宣稱＝兩冊凡說「N 張案卷／N 卡」之句。
D = {u"零": 0, u"一": 1, u"二": 2, u"三": 3, u"四": 4, u"五": 5,
     u"六": 6, u"七": 7, u"八": 8, u"九": 9}


def cn2i(t):
    if u"十" not in t:
        return D.get(t, -1)
    a, _, b = t.partition(u"十")
    return (D.get(a, 1) if a else 1) * 10 + (D[b[0]] if b else 0)


cards, nums = 0, []
for l in io.open(BOOKS[0], encoding="utf-8").read().replace("\r\n", "\n").split("\n"):
    if re.match(u"^#{1,6}.*【案卷", l):
        cards += 1
        nums.append(set(int(x) for x in re.findall(r"\d+", l.split(u"】")[0])))
uni = len(set().union(*nums)) if nums else 0
print("=" * 72)
print(u"■ 丁 案卷卡數｜法源：F1 卡 %d・案號去重 %d・案次 %d"
      % (cards, uni, sum(len(x) for x in nums)))
RX_CARD = re.compile(u"[這的共今（]([一二三四五六七八九十]{1,3})(?:張案卷|卡)")
mis = 0
for src in BOOKS:
    for i, l in enumerate(io.open(src, encoding="utf-8").read().replace("\r\n", "\n").split("\n")):
        for m in RX_CARD.finditer(l):
            n = cn2i(m.group(1))
            if n <= 0:
                continue
            ok = (n == cards)
            mis += 0 if ok else 1
            print(u"  %s L%d「…%s…」➔ 宣 %d%s"
                  % (src.name[:4], i + 1, l[max(0, m.start() - 8):m.end() + 6], n,
                     u"" if ok else u"  ✗ 非法源之 %d" % cards))
print(u"  宣稱不合者 %d 處" % mis)
tot += mis

print("\n四軸合點名 %d 處——只點名，不落一刀；逐條目驗後方定是否為病。" % tot)
