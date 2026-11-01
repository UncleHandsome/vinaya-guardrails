# -*- coding: utf-8 -*-
"""第 134 輪・K6：私呵段之喻體歸真（simchk 乙軸逮出之實病）。

病：『…如同汲取井泉之水…』掛在佛陀開示之名下，而六典無此喻；律文所說乃『米泔汁・盪滌汁・水蟲』。
治：引號之文一律改為律文之今譯（去自添之喻），另以款①式樣附其逐字（逐字之文自語料切片複製，不重打）。
自校四目同 K1–K5：逐字・U+30FB・簡形・指針（此刀不新增指針，故只核逐字與字形）。
"""
import io
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
import hulan_path as HP
import _tk
import _simpmap as SM
import _simpdict as SD
MAP = dict(SD.MAP)
MAP.update(SM.MAP)

V = _tk.VINAYA
i0 = V.find(u"若人有慈心以米")
i1 = V.find(u"況復與人", i0)
assert i0 > 0 and i1 > i0, u"語料錨失"
VERB = V[i0:i1 + len(u"況復與人")]                     # 自語料複製，不重打
assert _tk.norm(VERB) in V and _tk.norm(VERB) == VERB, u"語料切片非連寫：%s" % VERB
print(u"語料切片｜%s｜%d 字" % (VERB, len(VERB)))
QUOTE = u"「若人有慈心，以米泔汁若盪滌汁棄著不凈水蟲中，使彼蟲得此食氣，我說彼猶有福，況復與人！」"
assert _tk.norm(QUOTE) == _tk.norm(VERB), u"標點之外之文與語料不合一"
assert _tk.norm(QUOTE) in V, u"加標點後不合語料"

OLD = (u"  「彼尼揵外道在你家取水受供已歷經長年，如同汲取井泉之水，豈可在今日因你一人改宗便驟然斷其生路？"
       u"布施應當普施一切，甚至將洗米洗菜之水棄於濁溝中令水蟲受食，皆有福德，何況於人！」  ")
NEW = (u"  （以下乃本書今譯其意，非律文逐字）「彼尼揵外道在你家取水受供，已歷經長年，豈可因你一人改宗，便驟然斷其生路？"
       u"布施應當普施一切——乃至將洗米洗菜之水棄於濁溝，令水蟲得其食，我說彼人猶有福報，何況於人。」律文作："
       u"**" + QUOTE + u"**  ")

raw = io.open(HP.SRC, "rb").read()
txt = raw.decode("utf-8-sig").replace("\r\n", "\n")
n = txt.count(OLD)
print(u"錨命中｜%d" % n)
bad = []
if n != 1:
    bad.append((u"錨不唯一", n))
dots = NEW.count(u"\u30fb")
simp = sorted({c for c in NEW if c in MAP})
print(u"禁形｜U+30FB %d・簡形 %d 枚：%s" % (dots, len(simp), u"".join(simp) or u"無"))
print(u"逐字｜款①之段 norm 見於四分：%s" % (_tk.norm(QUOTE) in V))
print(u"段長｜舊 %d → 新 %d｜嘆號 %d 枚（宜 ≤1）" % (len(OLD), len(NEW), NEW.count(u"！")))
if dots or simp:
    bad.append((u"字形", u"%d/%d" % (dots, len(simp))))
if bad:
    print(u"校目｜病：%s，停刀" % bad)
    sys.exit(1)
print(u"校目｜俱中%s" % (u"（乾跑，未落刀）" if u"--go" not in sys.argv else u""))
if u"--go" in sys.argv:
    t2 = txt.replace(OLD, NEW, 1)
    assert OLD not in t2 and t2.count(NEW) == 1
    out = t2.replace("\n", "\r\n").encode("utf-8")
    io.open(HP.bakpath(u"r134b"), "wb").write(raw)
    io.open(HP.SRC, "wb").write(out)
    r = io.open(HP.SRC, "rb").read()
    assert r == out and r.count(b"\r\n") == raw.count(b"\r\n")
    back = r.decode("utf-8-sig").replace("\r\n", "\n").split("\n")
    ln = next(k + 1 for k, s in enumerate(back) if NEW[:20] in s)
    print(u"落刀｜L%d（行 %d 不變・位元組 %d→%d）" % (ln, r.count(b"\r\n"), len(raw), len(r)))
    print(u"覆讀｜%s" % back[ln - 1].strip())
