# -*- coding: utf-8 -*-
"""第 203 輪 E 案（補時空限定）：唯識語加標・過時神經模型換詞・兩院制譬喻旁註。

用法：python -X utf8 _work/hl203fix_e.py [--go]
"""
import io
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
import hulan_path as HP  # noqa: E402

GO = u"--go" in sys.argv
L = io.open(HP.SRC, encoding="utf-8", newline="").read().split(u"\r\n")

E = [
    (5865, u"  在沒有金錢、沒有封閉暗室、沒有私密長談、身披寬大五衣的環境中，修行者就算阿賴耶識深處偶然冒出一絲貪染動機，客觀環境也讓他「根本不具備犯大罪的能力與觸發條件」。",
     u"  在沒有金錢、沒有封閉暗室、沒有私密長談、身披寬大五衣的環境中，修行者就算阿賴耶識深處偶然冒出一絲貪染動機（「阿賴耶識」為後世唯識名相，此處只作今語譬喻），客觀環境也讓他「根本不具備犯大罪的能力與觸發條件」。"),
    (3203, u"完全出於爬行動物腦的本能", u"多半出於本能性的衝動與習氣"),
    (5297, u"**這五條戒律合併在一起，展示了佛教法制史上難得一見的「兩院制分立與外部獨立審計（Independent External Audit）」**",
     u"**這五條戒律合併在一起，可借現代組織學之語作譬喻，視為一種「兩院制分立與外部獨立審計（Independent External Audit）」的治理結構；惟其單向性與政治避險之第一因，已見第十六章案例八，不可逕讀為對等分權。**"),
    (5360, u"2. **兩院制制衡與反尋租工程（Separation of Powers & Anti-Rent-Seeking）：**  ",
     u"2. **兩院制制衡與反尋租工程（Organizational Analogy；Separation of Powers & Anti-Rent-Seeking）：**  "),
    (5361, u"   佛陀徹底粉碎了導師對弟子的私人控制。禁多度不教、禁以衣換戒、禁資格造假，將受戒權與考核權收歸全體僧團大眾；同時透過半月請教誡與安居自恣，將比丘僧團確立為女性僧團的「獨立外部審計機構」，徹底杜絕了封閉生態必然滋生的暗箱操作與集體腐敗。",
     u"   佛陀徹底粉碎了導師對弟子的私人控制。禁多度不教、禁以衣換戒、禁資格造假，將受戒權與考核權收歸全體僧團大眾；同時透過半月請教誡與安居自恣，可借「外部審計」之譬喻理解其制衡作用（其單向性與政治避險之第一因，見第十六章案例八），以杜絕封閉生態可能滋生的暗箱操作與集體腐敗。"),
    (5363, u"而兩院制與准入考核又把", u"而上述治理譬喻與准入考核又把"),
]

bad = []
for ln, old, new in E:
    s = L[ln - 1]
    base = s.rstrip(u" ")
    c = base.count(old) if old == base else s.count(old)
    if c != 1:
        bad.append((ln, u"錨點 %d 見：%s" % (c, old[:44])))
if bad:
    print(u"✗ 錨點不合 %d 處：" % len(bad))
    for x in bad:
        print(u"  L%s｜%s" % x)
    sys.exit(1)

print(u"E 案 %d 處｜乾跑：" % len(E))
for ln, old, new in E:
    print(u"L%-5d 舊｜%s" % (ln, old[:70]))
    print(u"      新｜%s" % new[:70])
if not GO:
    print(u"（未加 --go，未寫檔）")
    sys.exit(0)

bak = HP.bakpath("203e")
io.open(bak, "wb").write(io.open(HP.SRC, "rb").read())
for ln, old, new in E:
    s = L[ln - 1]
    base = s.rstrip(u" ")
    L[ln - 1] = (new + s[len(base):]) if old == base else s.replace(old, new, 1)
out = u"\r\n".join(L)
assert out.count(u"\r") == len(L) - 1 == out.count(u"\n"), u"形制不合"
io.open(HP.SRC, "wb").write(out.encode("utf-8"))
print(u"✓ 已寫入 %d 處｜備份 %s" % (len(E), bak))
print(u"形制｜行 %d・CR %d・LF %d" % (len(L), out.count(u"\r"), out.count(u"\n")))
