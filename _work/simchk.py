# -*- coding: utf-8 -*-
"""第 28 尺：喻體歸屬之核（simchk）——掛在典據上的比喻，須該部語料實有其喻；本書自設之喻，須自稱是喻。

緣起（第 132 輪記債、第 134 輪了債）：書中『譬如／猶如／如同』之類比，有三種身價完全不同——
  ①款①式樣（粗體＋引號）＝自稱出自漢譯《四分律》之逐字；②非粗體之引號而上下有歸屬語
  （律中／宣讀／宣告／原話／譏嫌…）＝把比喻掛在某部典或某人身上；③散文修辭＝本書之喻，不必有據。
  舊尺只判①之中『律文句法』者（hlchk 辛軸 LITSTYLE 之閘），故『草木頭點酒入口』之類僞逐字得過；
  ②全無尺（negchk 只管『無／不記』之否定宣稱，不管『有此喻』之肯定宣稱）。
今立兩軸：
  甲：凡款①式樣而含喻詞者，一律入閘（不問律文句法），逐字核《四分律》語料（連寫・以……分段・去括注）。
  乙：凡引號內含喻詞（非款①）而 ±3 行見歸屬語者，須六典之一實見此喻，或同窗內有自限之稱
      （本書／今譯／設喻／律中但立／不記其辭／非逐字／取其意／大意／括旨）——兩無其一即紅。
口徑三則（豁免亦是宣稱）：①圍欄（```）內不判（圖文之喻屬設計，非典據）；②過短者不判（<6 字，
  『如水』『似王』之屬多為詞組，且無從定位）；③引號之判取整段，整段不中則以句（。！？）分段，
  段中六典俱無方算無據——一句喻語之各分句未必同見一部，故以『有分句見於同部』為有據。
管轄自印：甲之入閘・紅枚，乙之入閘・有據・自限・紅枚，六典字數，俱當場印出（殭尺之綠非綠）。
  第 134 輪量得：乙之窗（歸屬語可借之實文行數）放至 1・2・3 行，入閘各 3・3・4 段——本尺取 1 行，
  窗口之寬不瞞：全書『掛典據之喻』本就此數，散文之喻（無歸屬語）不判，因其為修辭而非宣稱。
用法：python -X utf8 _work/simchk.py [-v]
"""
import io
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
import hulan_path as HP
import _tk
import lane
import wufen, shisong, sengqi, genyou, pali

SIM = re.compile(u"譬如|比如|譬猶|猶如|宛如|如同|好像|恰如|喻如|譬之|設一?喻|比喻")
ATTR = re.compile(u"律中|律文|律藏|本律|此律|原文|經中|佛陀|佛言|佛告|世尊|律云|經云|"
                  u"宣言|宣讀|宣告|原話|所說|所記|譏嫌|譏呵|呵責|結戒|之禁|記之|云：|曰：|說：")
SELF = re.compile(u"本書|今譯|設喻|設一喻|律中但立|不記其辭|非逐字|取其意|大意|義引|義譯|"
                  u"括旨|括其旨|自為之文|非其經之句|非本律之文")
QUOTE = re.compile(u"([「\u300e])([^」\u300f]{6,})([」\u300f])")
SENT = re.compile(u"[。！？]")
# 款①之實形有三式：`**「…」」**`・`「**…**」`・`**「…」的評語：**`（引號全在粗體之內）。
# lane.PIN 只收前兩式（須兩側皆柵），書中第三式最常見，故此軸另立 PIN2（口徑同 hlchk 戊之 boldq）。
PIN2 = re.compile(u"\\*\\*「([^」]+)」|「([^」]+)」\\*\\*")

CORP = [(u"四分", _tk.VINAYA, _tk.norm), (u"五分", wufen.flat(), wufen.norm),
        (u"十誦", shisong.flat(), shisong.norm), (u"僧祇", sengqi.flat(), sengqi.norm),
        (u"根有", genyou.flat(), genyou.norm), (u"巴利", pali.flat(), pali.norm)]


def fence_mask(lines):
    depth, mask = 0, []
    for s in lines:
        if s.startswith(u"```"):
            mask.append(True)
            depth = 1 - depth
            continue
        mask.append(bool(depth))
    return mask


def canons_of(frag, minlen=6):
    """喻體之分句在哪幾部語料連寫可見（回部名集合）。口徑同 hlchk 戊：norm(引句) in 語料平文。"""
    core = lane.GLOSS.sub(u"", frag)
    parts = [p for p in SENT.split(core) if len(_tk.norm(p)) >= minlen] or [core]
    got = set()
    for who, flat, nf in CORP:
        for p in parts:
            t = nf(p)
            if len(t) >= minlen and t in flat:
                got.add(who)
                break
    return got


def check(lines):
    mask = fence_mask(lines)
    qa = []       # 甲：款①式樣含喻者之病
    qb = []       # 乙：歸屬喻體之病
    a_in = b_in = b_ev = b_self = 0
    pinned = set()
    # ── 甲：款①（粗體＋引號）＋喻詞 → 逐字核四分 ─────────────────────────
    buf = []
    for i, s in enumerate(lines):
        if mask[i]:
            buf = []
            continue
        buf.append((i, s))
        txt = u"\n".join(x[1] for x in buf[-6:])
        ms = list(PIN2.finditer(txt))
        if not ms:
            continue
        base = buf[-min(6, len(buf))][0]        # 窗首之行號（跨行塊不自窗內丟中段，見歷輪『折行』之戒）
        buf = []
        for mi, m in enumerate(ms):
            ln = base + txt[:m.start()].count(u"\n")
            q0 = m.group(1) or m.group(2)
            q = re.sub(r"\s+", u"", q0)
            if not SIM.search(q):
                continue
            pinned.add(q)
            for frag in re.split(u"…+|\\.{3}", lane.GLOSS.sub(u"", q)):
                t = _tk.norm(frag)
                if len(t) < 4:
                    continue
                a_in += 1
                if t not in _tk.VINAYA:
                    qa.append((u"L%d" % (ln + 1), u"款①之喻無據", frag[:44]))
    # ── 乙：非款①之引號喻體，須有據或自限 ───────────────────────────────
    for i, s in enumerate(lines):
        if mask[i]:
            continue
        prev = next((j for j in range(i - 1, -1, -1) if lines[j].strip()), None)   # 上一實文行（空行不隔斷）
        nxt = next((j for j in range(i + 1, len(lines)) if lines[j].strip()), None)
        head = lines[prev] if prev is not None and i - prev <= 2 else u""   # 上一實文行（空行不隔斷）
        nxt = next((j for j in range(i + 1, len(lines)) if lines[j].strip()), None)
        look = head + s                                      # 歸屬語之判：同段引號之前＋上一實文行
        win = look + (lines[nxt] if nxt is not None and nxt - i <= 2 else u"")   # 自限之稱：±1 實文行
        for m in QUOTE.finditer(s):
            q = re.sub(r"\*+", u"", m.group(2))
            if not SIM.search(q) or len(_tk.norm(q)) < 6:
                continue
            if re.sub(r"\s+", u"", q) in pinned or PIN2.search(s):
                continue                            # 款①者歸甲，不複報
            if not ATTR.search(head + s[:m.start()]):
                continue                            # 未掛典據＝散文之喻，不判
            b_in += 1
            if SELF.search(win):
                b_self += 1
                continue
            ev = canons_of(q)
            if ev:
                b_ev += 1
                continue
            qb.append((u"L%d" % (i + 1), u"喻掛典據而六典無據", q[:44]))
    return a_in, qa, b_in, b_ev, b_self, qb


def main():
    lines = io.open(HP.SRC, encoding="utf-8-sig").read().replace("\r\n", "\n").split("\n")
    a_in, qa, b_in, b_ev, b_self, qb = check(lines)
    print(u"管轄｜甲 款①含喻 %d 段（無據 %d）｜乙 歸屬之喻 %d 段（有據 %d・自限 %d・無據 %d）" % (
        a_in, len(qa), b_in, b_ev, b_self, len(qb)))
    print(u"      ｜六典字數 %s" % u"・".join(u"%s%d" % (w, len(f)) for w, f, _ in CORP))
    if u"-v" in sys.argv:
        for ln, kind, q in qa + qb:
            print(u"   %s｜%s｜%s" % (ln, kind, q))
    neg = ntest()
    print(u"負測｜%s" % neg)
    if qa or qb:
        print(u"判：%d 目病" % (len(qa) + len(qb)))
        for ln, kind, q in qa + qb:
            print(u"   %s｜%s｜%s" % (ln, kind, q))
    ok = not (qa or qb) and neg.endswith(u"俱逮")
    print(u"判：喻體之歸屬俱如實" if ok else u"判：不綠")
    return 0 if ok else 1


def ntest():
    """植假於臨時之頁：無據之款①喻・無據之歸屬喻須逮；有據者・自限者・圍欄內者須放。
       各案隔以閒行——自限之稱只認±1 行，相鄰即互贗（此即口徑之據）。"""
    F = u"（閒行：此段無喻，只為隔开兩案。）"
    good_pin = u"3. **「%s」的零容忍：** 律文之禁。" % u"以草木頭內著酒中而入口"
    bad_pin = u"3. **「譬如石女人」的零容忍：** 比喻。"
    good_attr = u"長老宣讀和解宣言。本書設一喻以明其效：「猶如在糞穢之上覆蓋青草」——一筆勾銷。"
    bad_attr = u"長老宣讀和解宣言：「猶如在糞穢之上覆蓋青草」——一筆勾銷。"
    good_ev = u"律中又說：「譬如斷人頭不可復起。」"
    fenced = u"\n".join([u"```", u"佛陀宣讀：「猶如在糞穢之上覆蓋青草」", u"```"])
    lines = [good_pin, F, bad_pin, F, good_attr, F, F, bad_attr, F, good_ev, F, fenced]
    a_in, qa, b_in, b_ev, b_self, qb = check(lines)
    caught_pin = len(qa) == 1 and u"石女人" in qa[0][2] and qa[0][0] == u"L3"
    caught_attr = len(qb) == 1 and u"糞穢" in qb[0][2] and b_self == 1 and b_ev == 1
    no_fence = all(x[0] != u"L12" for x in qb)
    return u"款①逮 %s（%s）・歸屬逮 %s（自限 %d・有據 %d）・圍欄放 %s｜%s" % (
        u"是" if caught_pin else u"否", u"・".join(x[0] for x in qa) or u"無",
        u"是" if caught_attr else u"否", b_self, b_ev,
        u"是" if no_fence else u"否",
        u"俱逮" if (caught_pin and caught_attr and no_fence) else u"有未逮")


if __name__ == u"__main__":
    sys.exit(main())
