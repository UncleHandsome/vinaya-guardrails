# -*- coding: utf-8 -*-
"""第 29 尺：見數宣稱之核（occchk）——書中凡稱『某詞在律中見 N 次』者，須與語料實數對合；稱『此篇之內』者，篇名須與窗表同名。

緣起（第 135 輪留債）：『跋難陀 250 見』之類句式有三型，只有一型可機械對——
  甲＝『詞』＋（不跨句讀外之字）＋ N 見／次／處，此型主詞明確，可對；
  乙＝詞後只隔空白而無引號（『阿難 3』之屬），實測 11 枚俱為敘事之數而非語料之數（『世尊默然 3』對語料得 33），
      配錯主詞・配錯動詞兩型偽陽由此而生，故**明文不閘**（不管之界亦須由尺自己說出口）；
  丙＝只此一見／僅此一見，主詞取最近之引號詞，可對。
窗：宣稱若點名篇聚（如『尼三十捨墮之篇』），取 `canonseg` 同名之窗計；若稱『全六十卷／通計／全語料』或未稱範圍，
    以全語料計（並註明係預設）。點名了篇聚而窗表無此名者，報『宣稱不可複查』——名與器不同名，即無從覆核。
分工：negchk 管否定宣稱（本律無／不記），本尺管肯定之計數宣稱；句式互斥，不兩校（第 126 輪之約）。
管轄自印：甲・丙各入閘幾枚・紅幾枚・乙不閘之據・窗表座數，俱當場印出（窗為 0 之綠不是綠）。
用法：python -X utf8 _work/occchk.py [-v]
"""
import io
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
import hulan_path as HP
import _tk
import canonseg

V = _tk.VINAYA
S = u"零一二三四五六七八九"


def cn2int(s):
    s = s.strip()
    if s.isdigit():
        return int(s)
    if s == u"十":
        return 10
    tot, cur = 0, 0
    for ch in s:
        if ch == u"十":
            tot += (cur or 1) * 10
            cur = 0
        elif ch in S:
            cur = S.index(ch)
    return tot + cur


Q = u"[「\u300e]([^」\u300f*]{2,30})[」\u300f]"
N = u"[零一二三四五六七八九十百0-9]{1,6}"
GAP = u"[\\s，、：;（(\u3000]{0,8}(?:一詞|之詞|此詞|之文)?(?:凡|通計|都|共|計|亦)?"
A = re.compile(u"(?:" + Q + u")(" + GAP + u")(" + N + u")[\\s\\u3000]{0,2}(見|次|處)")
C = re.compile(u"(?:" + Q + u")([^。\\n]{0,20}?)(只此一見|僅此一見)")
GLOBAL = re.compile(u"全六十卷|全語料|通計|本地語料|六十卷")
SEGWORD = re.compile(u"篇之中|篇之內|一篇|此段|全段|篇中")
BADSEG = re.compile(u"戒本|之篇|一篇")
# 第二式：詞＋『出現』＋數（如『六群』一詞在本律出現 994 次）。隔字須少且要有動詞，免配錯主詞（135 之教）。
A2 = re.compile(u"(?:" + Q + u")[\\s，、]{0,4}(?:一詞|之詞|此詞)?[^，。；\\n]{0,6}?出現[\\s\\u3000]{0,2}(" + N + u")[\\s\\u3000]{0,2}(次|見|處)")


STOP = u"。！？；"


def scope(line, at):
    """回（窗名或 None, 範圍說明）。範圍取『該枚宣稱所在之句』——同一長段中，
       前句可稱篇聚、後句可稱全局，以全行為窗會把對的判成錯（第 136 輪量得）。"""
    lo = max([line.rfind(c, 0, at) for c in STOP] + [-1]) + 1
    hi = min([p for c in STOP for p in [line.find(c, at)] if p >= 0] + [len(line)])
    seg = line[lo:hi + 1]
    for name in canonseg.SEG:
        if name in seg:
            return name, u"窗：" + name
    return None, u"全局" if GLOBAL.search(seg) else u"全局（預設）"


def measure(word, win):
    t = _tk.norm(word)
    if win is None:
        return V.count(t)
    _a, _b, seg = canonseg.window(win)
    return seg.count(t)


def check(lines, upto):
    bad, rows = [], []
    for i in range(min(upto, len(lines))):
        s0 = lines[i]
        s = s0.replace(u"*", u"")          # 款①之粗體柵不屬詞身：先去柵，免得『**詞**』逃過引號之判
        hits = 0                           # 本行有無計數宣稱——窗名之規只隨計數宣稱而起
        for m in A.finditer(s):
            w, claim, unit = m.group(1), cn2int(m.group(3)), m.group(4)
            win, how = scope(s, m.start())
            real = measure(w, win)
            hits += 1
            rows.append((i + 1, u"甲", w, claim, real, how))
            if claim != real:
                bad.append((u"L%d" % (i + 1), u"見數不合",
                            u"『%s』稱 %d%s｜實 %d｜%s" % (w, claim, unit, real, how)))
        for m in A2.finditer(s):
            w, claim, unit = m.group(1), cn2int(m.group(2)), m.group(3)
            win, how = scope(s, m.start())
            real = measure(w, win)
            hits += 1
            rows.append((i + 1, u"甲二", w, claim, real, how))
            if claim != real:
                bad.append((u"L%d" % (i + 1), u"見數不合",
                            u"『%s』稱 %d%s｜實 %d｜%s｜出現式" % (w, claim, unit, real, how)))
        for m in C.finditer(s):
            win, how = scope(s, m.start())
            w, real = m.group(1), measure(m.group(1), win)
            hits += 1
            rows.append((i + 1, u"丙", w, 1, real, how))
            if real != 1:
                bad.append((u"L%d" % (i + 1), u"只一見不合",
                            u"『%s』稱一見｜實 %d｜%s" % (w, real, how)))
        if hits and SEGWORD.search(s) and BADSEG.search(s) and not any(
                r[5].startswith(u"窗：") for r in rows if r[0] == i + 1):
            bad.append((u"L%d" % (i + 1), u"宣稱不可複查",
                        u"計數宣稱點名『%s』而窗表無此名（窗表：%s）" % (
                            BADSEG.search(s).group(0), u"、".join(canonseg.SEG))))
    return bad, rows


def ntest():
    L = [
        u"尼三十捨墮之篇之中，『自今已去與比丘尼結戒』凡13 見。",          # 對窗對數 → 放
        u"尼三十捨墮之篇之中，『自今已去與比丘尼結戒』凡9 見。",           # 對窗錯數 → 逮
        u"『當如是說』通計463 見。",                                      # 全局對數 → 放
        u"『當如是說』通計464 見。",                                      # 全局錯數 → 逮
        u"『三十捨墮法』全六十卷只此一見。",                              # 實 7 見 → 逮
        u"尼戒本捨墮一篇之中，『自今已去與比丘尼結戒』凡13 見。",            # 窗表無此名 → 逮
        u"『六群』一詞在本律出現 995 次。",                                # 出現式・實 994 → 逮
    ]
    bad, _rows = check(L, len(L))
    exp = {1: False, 2: True, 3: False, 4: True, 5: True, 6: True, 7: True}
    hit = set(int(b[0][1:]) for b in bad)
    ok = [(i in hit) == v for i, v in exp.items()]
    return u"七桩 %s・逮 %d/%d｜%s" % (
        u"逐枚點名" if all(ok) else u"有未合（%s）" % u"、".join(
            str(i) for i, v in exp.items() if (i in hit) != v),
        len(bad), sum(1 for v in exp.values() if v),
        u"俱逮" if all(ok) else u"有未逮")


def main():
    lines = io.open(HP.SRC, encoding="utf-8-sig").read().replace("\r\n", "\n").split("\n")
    apx = next((i for i, s in enumerate(lines) if s.startswith(u"# 附錄")), len(lines))
    bad, rows = check(lines, apx)
    print(u"管轄｜甲丙入閘 %d 枚（附錄以外）・紅 %d・窗表 %d 座・語料 %d 字" % (
        len(rows), len(bad), len(canonseg.SEG), len(V)))
    print(u"      ｜乙式（無引號之名數）不閘——第 135 輪量得 11 枚俱屬敘事之數，非語料之數")
    if u"-v" in sys.argv:
        for ln, k, w, claim, real, how in rows:
            print(u"   L%-5d %s｜『%s』稱 %d｜實 %d｜%s" % (ln, k, w, claim, real, how))
    print(u"負測｜%s" % ntest())
    for b in bad:
        print(u"   %s｜%s｜%s" % b)
    ok = not bad and ntest().endswith(u"俱逮")
    print(u"判：見數宣稱俱與語料對合" if ok else u"判：不綠")
    return 0 if ok else 1


if __name__ == u"__main__":
    sys.exit(main())
