# -*- coding: utf-8 -*-
"""第卅四・卅五波之外路第八報告・落刀（只改字句與欄位，不動骨架）。

刀目（俱先量後刀，錨點唯一）：
  甲 F1 捨受三層之自相矛盾：『所取者為身受與染污心受之捨』——②已自宣『第六意識之捨受
     通善・不善・無記』，則『染污心受之捨』非無記，不得為『遭暴無樂』之據 ➔ 收歸身受。
  乙 F1 章末卡數之債：實 27 卡而宣稱 26 卡／28 案 ➔ 如實改宣（去重案號亦自算）。
  丙 F2 凡例第七律之跨冊卡數 ➔ 同上。
  丁 F2 第十六章導言引錯卡號（畢陵伽婆蹉乃 103，104 是亡僧遺物）。
  戊 F2 案卷 105 之『給付與義務的對稱』引錯卡號（瞻病得衣鉢乃 104）。
  己 F2 性罪自壞宣告之標題括號內塞填充空白 ➔ 空白移出括號，兩欄落點不動。
  庚 F1 位階一『審理當場終止』之絕對 ➔ 補第三值但書（本冊三處『無犯，不應作』俱在）。
用法：python -X utf8 _work/pair44fix.py          # 試跑（只印命中）
      python -X utf8 _work/pair44fix.py --write  # 落盤
"""
import io
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F1 = os.path.join(ROOT, u"起心動念：四分律的心智顯微鏡與唯識解剖.txt")
F2 = os.path.join(ROOT, u"如法推尋：僧伽憲政、法權審理與修復正義.txt")
WRITE = "--write" in sys.argv
BAK = os.path.join(ROOT, "_archive", u"備份", u"AI清理前")


def dw(s):
    return sum(2 if ord(c) >= 0x2E80 else 1 for c in s)


def i2cn(n):
    """全書數詞之漢字形（27 ➔ 二十七）——十位以上唯卡數之量，不作百位。"""
    D = u"零一二三四五六七八九"
    if n < 10:
        return D[n]
    if n < 20:
        return u"十" + (D[n % 10] if n % 10 else u"")
    return D[n // 10] + u"十" + (D[n % 10] if n % 10 else u"")


def cn2int(t):
    if u"十" not in t:
        return sum(CN[c] for c in t) if t else 0
    a, _, b = t.partition(u"十")
    return (CN.get(a, 1) if a else 1) * 10 + (CN.get(b, 0) if b else 0)


def card_census():
    """F1 之【案卷】卡：卡數・案號去重・案次（標題內出現之號數）。"""
    lines = rd(F1)
    nums, cards = [], 0
    for l in lines:
        if re.match(u"^#{1,6}.*【案卷", l):
            cards += 1
            nums.append(set(int(x) for x in re.findall(r"\d+", l.split(u"】")[0])))
    union = set().union(*nums)
    return cards, len(union), sum(len(x) for x in nums)


def rd(p):
    return io.open(p, "rb").read().decode("utf-8-sig").replace("\r\n", "\n").split("\n")


def apply(path, edits, tag):
    lines = rd(path)
    for e in edits:
        hits = [i for i, l in enumerate(lines) if e["pat"].search(l)]
        if len(hits) != 1:
            raise SystemExit(u"【%s】錨非唯一：%s（命中 %d）" % (tag, e["name"], len(hits)))
        i = hits[0]
        new = e["fn"](lines[i])
        if new == lines[i]:
            raise SystemExit(u"【%s】改了個寂寞：%s" % (tag, e["name"]))
        print(u"  %s L%d" % (e["name"], i + 1))
        print(u"    舊 %s" % lines[i][:118])
        print(u"    新 %s" % new[:118])
        if e.get("mono") and dw(new) != dw(lines[i]):
            raise SystemExit(u"【%s】柵寬變動：%d≠%d" % (tag, dw(new), dw(lines[i])))
        lines[i] = new
    if not WRITE:
        print(u"  （試跑，未落盤）")
        return
    src = os.path.basename(path)
    dst = os.path.join(BAK, src + "." + tag)
    if not os.path.exists(dst):
        io.open(dst, "wb").write(io.open(path, "rb").read())
    out = "\r\n".join(lines).encode("utf-8")
    assert b"\n" not in out.replace(b"\r\n", b""), u"裸 LF 混入"
    io.open(path, "wb").write(out)
    print(u"  已落盤：%s（備份 %s）" % (os.path.basename(path), os.path.basename(dst)))


cards, union, slots = card_census()
print(u"■ 今量：F1 案卷卡 %d・案號去重 %d・案次 %d" % (cards, union, slots))

E1 = [
    dict(name=u"甲 捨受之據收歸身受",
         pat=re.compile(u"所取者為身受與染污心受之捨"),
         fn=lambda l: l.replace(
             u"本書論「遭暴無樂」，所取者為身受與染污心受之捨；第六意識之捨受，須與行捨別觀，不得逕以「無記」概之。",
             u"本書論「遭暴無樂」，所取者唯①五識相應之無記身受；②第六意識之捨受既通三性，"
             u"便不得逕以「無記」概之，亦不得引為「遭暴無樂」之據——染污之捨是病相，不是免罪符。")),
    dict(name=u"乙1 章末卡數（首句）",
         pat=re.compile(u"的二十六張案卷（涵蓋二十八案）"),
         fn=lambda l: l.replace(u"的二十六張案卷（涵蓋二十八案）",
                                u"的%s張案卷（去重共涵蓋%s個案號）" % (i2cn(cards), i2cn(union)))),
    dict(name=u"乙2 章末卡數（結語）",
         pat=re.compile(u"^這二十六張案卷"),
         fn=lambda l: l.replace(u"這二十六張案卷", u"這%s張案卷" % i2cn(cards))),
    dict(name=u"庚 位階一之但書",
         pat=re.compile(r"^\* \*\*前置審查之效力\*\*"),
         fn=lambda l: l.rstrip(u"。") +
         u"——然所終者唯『罪名之審』，不礙正理二第三值預防禁約之仍得下達"
         u"（本冊【案卷 05】『無犯，不應作！』・【案卷 07】『無犯，而不應與洗！』・"
         u"【案卷 18】『無犯，不應爾』三處俱其證）；無辜者不必走完全程，後人卻不可不防。"),
]

E2 = [
    dict(name=u"丙 凡例跨冊卡數",
         pat=re.compile(u"之【案卷】卡（今二十六卡）"),
         fn=lambda l: l.replace(u"之【案卷】卡（今二十六卡）",
                                u"之【案卷】卡（今%s卡）" % i2cn(cards))),
    dict(name=u"丁 導言卡號 104→103",
         pat=re.compile(u"本節以【制度案卷 104】畢陵伽婆蹉"),
         fn=lambda l: l.replace(u"本節以【制度案卷 104】畢陵伽婆蹉",
                                u"本節以【制度案卷 103】畢陵伽婆蹉")),
    dict(name=u"戊 對稱條卡號 103→104",
         pat=re.compile(u"：103 案使瞻病者得衣鉢"),
         fn=lambda l: l.replace(u"：103 案使瞻病者得衣鉢", u"：104 案使瞻病者得衣鉢")),
]


def fix_head(l):
    """己：括號內之填充空白移出括號，兩欄落點一絲不動。"""
    i = l.index(u"\u3011")
    j = l.index(u"\u3010", i)
    rc = dw(l[:j])                          # 右欄起點之格（原樣保留）
    left = l[:i].rstrip() + u"\u3011"
    return left + u" " * (rc - dw(left)) + l[j:]


E2.append(dict(name=u"己 標題填充空白出括號",
               pat=re.compile(u"^\u3010性罪自壞宣告 +\u3011"),
               mono=True,
               fn=fix_head))

apply(F1, E1, "a44f1")
apply(F2, E2, "a44f2")
