# -*- coding: utf-8 -*-
"""第 154 輪・記帳（帳 128 節・索引今量與新教）＋削 153 帳之一句無效歸因。

153 之債帳寫『此岔非本輪所造（以 152・153 之備份復跑俱然）』——該覆跑讀的是
自己剛覆寫過的 `_work/appendix_jieben.md`，並非自備份新算之稿（二源不同齡），故其結論無效。
154 以『只改標題一行之副本＋匯入產生器讀記憶體之 md』重作實驗：岔實由 152 之標題簡寫所造。
"""
import io
import os
import sys

MEM = r"C:\Users\lionc\.qoder\projects\C--Users-lionc-OneDrive-----------------\memory"
sys.path.insert(0, r"C:\Users\lionc\OneDrive\桌面\教務交接\星韋師\戒律分析")
sys.path.insert(0, r"C:\Users\lionc\OneDrive\桌面\教務交接\星韋師\戒律分析\_work")
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
import _simpdict as SD
try:
    import _simpmap as SM
except Exception:
    SM = None
MAP = dict(SD.MAP)
if SM is not None:
    MAP.update(SM.MAP)

LED = os.path.join(MEM, "project-hulan-book-cases.md")
IDX = os.path.join(MEM, "MEMORY.md")

OLD_CLAIM = (u"     非本輪所造（以 152・153 之備份復跑，器俱作「－」），"
             u"乃 `_work/appendix_jieben.md`（143 輪版）\n     久未重生所致。")
NEW_CLAIM = (u"     【154 削此說】153 曾記『非本輪所造，以 152・153 之備份復跑俱然』——該覆跑讀的是\n"
             u"     自己剛覆寫的 `_work/appendix_jieben.md`，非自備份新算之稿（二源不同齡），故其歸因無效。\n"
             u"     154 改以『只改標題一行之副本＋讀產生器記憶體之 md』重作實驗，證此岔**實由 152 之標題\n"
             u"     簡寫所造**（見 154 節）。另 `_work/appendix_jieben.md`（143 輪版）久未重生亦真，\n"
             u"     二者合致，方成此漂移。")

SEC = u"""
## 第 154 輪（2026-11-03・附錄落點之復：形制被器所讀者，簡寫須先過器）

- **令**：『繼續修正』——首事即 153 留下之兩債（附錄 16 行之岔＋L6221 之稱）。
- **覆驗與翻案**（`_work/_r154_a.py`・假設實驗）：取現行正本之副本三份，**只改 L4543 一行**，
  各以 `HULAN_SRC` 指入而**讀產生器記憶體之 `md`**（不讀草稿檔——153 之誤即在此）：
  甲・今形「第1、3〜18條」→ 尼三十捨墮第4〜17號俱『－』；
  乙・標題內**逐號列舉**→ 十四號俱「第十四章第二節」；
  丙・「第1條、第3條乃至第18條」→ 俱『－』。
  ⇒ **產生器之書中索引只認逐號列舉，不認區間與首末之簡寫**；此岔為 152 之簡寫所造，
  153 的『先於本輪』說撤回（其法之誤並記於 153 節）。
- **刀・器・換版**（`_work/fix154.py`＋`gen_appendix.py --go`＋`append_appendix.py --refresh --go`）：
  1. L4543 標題改回逐號列舉，**保留 152 之正**：「（三） 十七條在連誦之段，第二十七條別起
     （尼捨墮第1、3、4…18條）」——文從字順而語意更準，不是退回原句。
  2. `_work/gen_appendix.py` 之通數句：『律於尼犍度多但云如前』→『律於**尼端之文**多但云如前』
     （152 已證其文在 22-30 檔尼端戒文——「如乞酥無異」「下眾學戒與大僧戒無異，故不出耳」——非犍度；
     153 曾直改書身一試，apxchk 即紅而回退，今連器同改，一次到位）。
  3. `_work/negchk.py` 丙帳之片段同改（帳與書須同辭，否則尺紅——紅得對）。
  4. 附錄一鍵換版入書：書身所摘之『如草覆地』案例文遂與 153 之改句同步（此項純靠換版，不求人手抄）。
- **旁證（同器之制）**：案例十六四處「比丘尼犍度」之稱**是對**的——遇賊尼之制戒在 38-49 檔
  『比丘尼揵度』目下 1,527 字（檔作『揵度』、書作『犍度』，凡例『用字一例』已約）。
  故『犍度』之稱不作全局改，只改此一句之錯置。
- **教**：
  1. **復跑之器須自證其所讀之產物是新算的**：讀檔即可能讀到舊產物、或自己剛覆寫的產物；
     真法為『改源之副本＋讀記憶體』。此是『二源之器須自證同齡』（67 度）之**三犯**——
     兩次誤歸因（153 及 148 前例）皆坐於此。
  2. **書中之形制若被器所讀，簡寫即改碼**：標題之逐號列舉是產生器的索引輸入，
     文句上更雅的「3〜18」會把 14 個落點靜靜抹成『－』。凡改標題／節題／篇名，
     須先問『誰在讀它』，改後須重生其產物。
  3. **附錄之句不可在書身直改**（apxchk 第四軸早已立此約；153 悟於紅、154 行於器）。
- **量**：正本 **6,669 行・848,669 B・sha `a1b473e243a2`**（附錄換版＋73 B）；
  `hlbattery` 31 尺・**30 綠**（`hlgrid` 紅於『陳印鑑』・**積輪 4**：151〜154 未出冊，俟『重建』之令）；
  `apxchk` 漂移檢合格、`negchk` 三帳俱入帳（負測三樁先已俱逮）。
"""

IDX_PATCH = [
    (u"**第 153 輪止：6,669 行・848,596 B・sha `b407fed40199`",
     u"**第 154 輪止：6,669 行・848,669 B・sha `a1b473e243a2`"),
    (u"（**30 綠**・積輪 3：151〜153 未出冊）", u"（**30 綠**・積輪 4：151〜154 未出冊）"),
    (u"＋丙類之收（凡例立『祖師之說』一款・十九章補指針）",
     u"＋第十一批（附錄落點之復：產生器只認逐號列舉，簡寫曾抹去十四號；通數句『尼犍度』改『尼端之文』）"
     u"＋丙類之收（凡例立『祖師之說』一款・十九章補指針）"),
    (u"・153 立『**清洗與切分的順序即是口徑**",
     u"・154 立『**復跑之器須自證所讀之產物為新算**（讀檔即可能讀到舊產物或自己剛覆寫者——"
     u"『二源同齡』之三犯，兩次誤歸因皆坐此）』與『**書中之形制若被器所讀，簡寫即改碼**"
     u"（標題之逐號列舉是產生器的索引輸入，更雅的『3〜18』會把 14 個落點靜靜抹成『－』）』"
     u"・153 立『**清洗與切分的順序即是口徑"),
    (u"俱在檔內（127 節）。", u"俱在檔內（128 節）。"),
]

led = io.open(LED, encoding="utf-8").read()
idx = io.open(IDX, encoding="utf-8").read()
print(u"【起】帳 %d 行・索引 %d 行" % (led.count("\n") + 1, idx.count("\n") + 1))
assert u"第 154 輪" not in led, u"帳已有 154（勿重記）"
c = led.count(OLD_CLAIM)
print(u"【削無效歸因】153 節原句命中 %d" % c)
assert c == 1, u"153 節原句不合——須先核形再改"
led = led.replace(OLD_CLAIM, NEW_CLAIM)
led = led.rstrip(u"\n") + u"\n" + SEC.strip() + u"\n"
for old, new in IDX_PATCH:
    n = idx.count(old)
    assert n == 1, u"索引錨非唯一：%d｜%s" % (n, old[:22])
    idx = idx.replace(old, new)
news = SEC + NEW_CLAIM + u"".join(x[1] for x in IDX_PATCH)
sim = sorted(set(ch for ch in news if ch in MAP))
print(u"【掃】新增文字之簡形：%s" % (u"・".join(u"%s U+%04X" % (ch, ord(ch)) for ch in sim) or u"無"))
assert not sim, u"有簡形入帳"
print(u"【終】帳 %d 行・見第 154：%s・千分位：%s・節數：%s・舊說已削：%s" % (
    led.count("\n") + 1, u"是" if u"第 154 輪止" in idx else u"否",
    u"是" if u"848,669" in idx else u"否", u"是" if u"128 節" in idx else u"否",
    u"是" if OLD_CLAIM not in led else u"否"))
if u"--go" not in sys.argv[1:]:
    print(u"（乾跑・未寫檔）")
    sys.exit(0)
io.open(LED, "wb").write(led.encode("utf-8"))
io.open(IDX, "wb").write(idx.encode("utf-8"))
b = io.open(LED, encoding="utf-8").read()
assert u"第 154 輪（2026-11-03" in b and OLD_CLAIM not in b
assert u"第 154 輪止" in io.open(IDX, encoding="utf-8").read()
print(u"【入冊】覆讀合")
