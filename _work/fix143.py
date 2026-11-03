# -*- coding: utf-8 -*-
"""第 143 輪·第三批刀：凡例立『科學之語』之約＋附錄新增『本書題記與自撰之登記』。

緣起：舊版《修訂版》之「詮釋守分寸」與『附錄二·題記與自撰文句一覽』。其意可取，其文不可抄（彼表記彼版之句）。
量測：全書『研究顯示／實驗證明／統計顯示』俱 0 見（不引數據屬實）；而多巴胺 17·前額葉 18·
     演化心理學 2·公地悲劇 3·千分之一秒 6·褪黑 1 見——類比之語成羣，向無一約，故立約。
     署名題詞 12 條·正文自稱自撰之辭 7 條，由 `hlregister.py` 實算成表（筆落在產生器）。
"""
import io
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, "_work"))
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
import hulan_path as HP
import _simpmap as SM
import _simpdict as SD

MAP = dict(SD.MAP)
MAP.update(SM.MAP)
GEN = os.path.join(ROOT, u"_work", u"gen_appendix.py")

K1_OLD = u"**（案例條次之序）** 本書案例引述學處條號，依事件發動之因果時序為序，不以條文序號之升冪為限。"
K1_NEW = (K1_OLD + u"\n\n"
          u"**（科學之語）** 本書以現代心理學與行為科學之語釋律——多巴胺、前額葉、演化心理學、公地悲劇、"
          u"千分之一秒之類，皆**本書所設之框架與類比**，不是文獻之引證。全書不引研究、不報數據"
          u"（『研究顯示』『實驗證明』『統計顯示』諸形在本書凡 0 見），故此類斷語請以**假說**待之："
          u"其可取之處在能否指出一樁罪的作案條件，不在它聽起來是否「科學」。"
          u"反之，把戒律還原為心理機制亦非本書立場——律之為律，仍在僧團之共議與如法懺悔。")

ANCHOR = None
for _l in io.open(GEN, encoding="utf-8").read().splitlines():
    if _l.startswith(u"# 終筆（第 89 輪"):
        ANCHOR = _l
        break
print(u"終筆之錨｜取形於檔：%r" % (ANCHOR,))
assert ANCHOR, u"產生器無『# 終筆（第 89 輪…』之錨"
REG = (u"# ── 附·本書題記與自撰之登記（第 143 輪，收舊版《修訂版》附錄二之意）──────\n"
       u"# 算在 `_work/hlregister.py`，只登書中已有自稱者（不另立新說）；此表即凡例『粗體＋引號專留四分律』之反面帳。\n"
       u"sys.path.insert(0, os.path.join(ROOT, u\"_work\"))\n"
       u"import hlregister\n"
       u"md += hlregister.section(HP.SRC)\n")

raw = io.open(HP.SRC, "rb").read()
txt = raw.decode("utf-8-sig").replace("\r\n", "\n")
g = io.open(GEN, encoding="utf-8").read()
bad = []
print(u"K1·凡例立約｜書錨命中 %d｜段長 %d→%d" % (txt.count(K1_OLD), len(K1_OLD), len(K1_NEW)))
if txt.count(K1_OLD) != 1:
    bad.append((u"K1", txt.count(K1_OLD)))
print(u"K2·產生器接線｜錨命中 %d｜插入 %d 行" % (g.count(ANCHOR), REG.count("\n")))
if g.count(ANCHOR) != 1:
    bad.append((u"K2", g.count(ANCHOR)))
NEW = K1_NEW + REG
dots = NEW.count(u"\u30fb")
simp = sorted({c for c in NEW if c in MAP})
print(u"禁形｜U+30FB %d·簡形 %d 枚：%s" % (dots, len(simp), u"".join(simp) or u"無"))
if dots or simp:
    bad.append((u"字形", u"%d/%d" % (dots, len(simp))))
if bad:
    print(u"校目｜病：%s，停刀" % bad)
    sys.exit(1)
print(u"校目｜俱中%s" % (u"（乾跑）" if u"--go" not in sys.argv else u""))
if u"--go" in sys.argv:
    t2 = txt.replace(K1_OLD, K1_NEW, 1)
    out = t2.replace("\n", "\r\n").encode("utf-8")
    io.open(HP.bakpath(u"r143"), "wb").write(raw)
    io.open(HP.SRC, "wb").write(out)
    assert io.open(HP.SRC, "rb").read() == out, u"復讀不合"
    g2 = g.replace(ANCHOR, REG + ANCHOR, 1)
    io.open(GEN, "w", encoding="utf-8", newline="\n").write(g2)
    import ast
    try:
        ast.parse(io.open(GEN, encoding="utf-8").read())
    except SyntaxError as e:
        print(u"停｜產生器語法病：%s L%s（書刀已落，產生器待覆）" % (e.msg, e.lineno))
        sys.exit(2)
    print(u"落刀｜書 %d→%d B·產生器已接線（ast 合）" % (len(raw), len(out)))
