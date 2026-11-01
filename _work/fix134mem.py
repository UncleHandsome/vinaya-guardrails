# -*- coding: utf-8 -*-
"""第 134 輪記帳：長帳末補一節＋索引一行；落刀前以兩張字典全形掃，禁形亦掃。"""
import io
import os
import sys

sys.path.insert(0, u"_work")
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
import _simpmap as SM
import _simpdict as SD
MAP = dict(SD.MAP)
MAP.update(SM.MAP)

D = os.path.expanduser(u"~/.qoder/projects/C--Users-lionc-OneDrive-----------------/memory")
LED = os.path.join(D, u"project-hulan-book-cases.md")
ADD = u"""## 第 134 輪（2026-11-02・喻體歸屬七刀＋凡例立『喻之兩家』＋第 28 尺 simchk）

- **債之來由**：第 132 輪記『喻體之歸屬尚無尺——屬敘事更深一層』。今了。
- **取證**：全書喻詞 44 枚（行 39）・引號含喻之段 249 枚・宽窗（±3 行）見歸屬語者 123 枚——
  寬窗乃探針之估，尺之管轄另以窄口徑定（見下『教一』）。語料反查：**《四分律》實有**
  『譬如種種花散置案上，風吹則散……以無線貫穿故』・『常接眾人猶如泉水』・『似王若王大臣』・
  『若人有慈心，以米泔汁若盪滌汁棄著不凈水蟲中……況復與人』・『以草木頭內著酒中而入口』；
  **六典俱無**『糞穢之上覆蓋青草』之語（『如草覆地』在律中唯羯磨之名，三典同此），亦無『汲取井泉之水』之喻。
- **七刀**：K1 L912 酒誡掛佛言之「以草頭點酒入口」改標『本書今譯其意』並正其辭；
  K2 L2768 款①之**「草木頭點酒入口」**改律文逐字**「以草木頭內著酒中而入口」**（此即偽託逐字之實形）；
  K3 L3153・K4 L3274 如草覆地之喻脫『宣言』之掛、標『本書設喻』，並註『律中但立其名而不記其辭』；
  K5 L2047 居士譏嫌旁註律文**「似王若王大臣」**六字；K6 L3924 私呵段去自添之『井泉』喻，
  改全段今譯＋附律文逐字 37 字（逐字之文自語料切片複製，不重打）；K7 凡例新增『（喻之兩家）』一則。
- **器・simchk（第 28 尺）**：甲＝款①式樣而含喻詞者，一律入閘逐字核四分（不問 LITSTYLE，補辛軸之縫）；
  乙＝引號內含喻詞、而歸屬語（律中／宣讀／宣告／原話／譏嫌／佛陀…）見於同段或上一實文行者，
  須六典實見此喻，或貼身（±1 實文行）有自限之稱（本書／今譯／設喻／律中但立／不記其辭…），否則紅。
  今量：甲 6 段（無據 0）・乙 3 段（有據 1・自限 2・無據 0）。負測三桩俱逮，圍欄內不判。
- **教一・尺之管轄須以敏感度量定**：乙之窗放至 1・2・3 實文行，入閘乃 3・3・4 段——窄窗非偷懶，
  因全書『掛典據之喻』本僅此數；三窗之數俱寫入尺之頭注（綠要有戶口，且戶口隨窗口而變）。
- **教二・式樣之判須先量書中實形**：共器 `lane.PIN` 只收『兩側皆柵』之款①形，而書中最常用
  `**「…」的評語：**`（引號在粗體之內、柵在外）——故 simchk 另立 PIN2，口徑同 hlchk 戊之 boldq。
  教：有共器之名不等於共器合於實形，取用前先以實形驗之。
- **教三・刀之自校連擋兩犯**：K7 之 U+30FB（第四犯）由乾跑閘下，改用 chr(0xB7)；
  fix134b 硬編『len==38』而實 37，由 assert 現形——**數不可凭記憶寫死，須由產物算**。
  本輪 fix134 系列改以明文直書＋MAP 全形掃，零簡形泄漏（133 之『形從法源取』行有效）。
- **量**：正本 **6,612 行・833,474 B・sha `f794b55d09d2`**；**28 尺**，唯 hlgrid 紅於『陳印鑑』
  （PDF 仍為 133 之 241 頁版，本輪未奉令出冊➔積輪 1）；喻之宣稱俱如實。commit `59d09f3`。
- **留債**：散文之喻（無歸屬語）不判——此是界非縫；K3／K4／K6 之印面行數俟下次重建自歸位。
"""
t = io.open(LED, encoding="utf-8").read()
assert u"第 134 輪（2026-11-02" not in t, u"已記過"
# 傳遞層之歸簡三字（帳中新撰之句不許）：形由法源取，即以 MAP 直換，換畢再掃。
FIX = u"凭宽桩"
BEF = u"".join(sorted({c for c in ADD if c in FIX}))
ADD = u"".join(MAP[c] if c in FIX else c for c in ADD)
print(u"歸簡換形｜%s ➔ %s" % (BEF, u"".join(sorted({MAP[c] for c in BEF}))))
dots = ADD.count(u"\u30fb")
simp = sorted({c for c in ADD if c in MAP})
print(u"新段｜%d 字・簡形 %d 枚：%s" % (len(ADD), len(simp), u"".join(simp) or u"無"))
# 分隔點：書中禁 U+30FB（punctchk 有約），記憶帳則歷輪皆用『・』為目點——此非病，只報數不阻塞。
print(u"      ・U+30FB %d 枚（記憶檔之舊例，書中方禁，帳中不改）" % dots)
for c in sorted(set(simp)):
    print(u"   U+%04X %s→%s" % (ord(c), c, MAP[c]))
if u"--go" in sys.argv:
    assert not simp, u"簡形未淨，停刀"
    io.open(LED, "w", encoding="utf-8", newline="\n").write(t.rstrip("\n") + "\n\n" + ADD)
    r = io.open(LED, encoding="utf-8").read()
    print(u"落刀｜帳 %d 行・尾 %d 字" % (r.count("\n"), len(ADD)))
else:
    print(u"乾跑｜未落刀")
