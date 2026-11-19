# -*- coding: utf-8 -*-
"""第 184 輪・專案記憶索引（MEMORY.md）之更新——唯索引一行，.topic 檔已由 mem184.py 入帳。

法：不重打舊文。以兩唯一標記切出「第 183 輪止…」之頭段，整段易為 184 之實測；
    另以唯一錨易其「債」語。舊頭段之數（附錄諸列・136 目）不逕抄——
    **舊帳之數亦是宣稱**：凡未於本輪重測者，不入新索引（其詳仍在 topic 檔）。
用法：python -X utf8 _work/hl184idx.py [--go]
"""
import hashlib
import io
import os
import sys

_R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, _R)
sys.path.insert(1, os.path.join(_R, "_work"))
import hulan_path as HP
import _simpmap
import _simpdict

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
GO = u"--go" in sys.argv
MEM = r"C:\Users\lionc\.qoder\projects\C--Users-lionc-OneDrive-----------------\memory"
P = os.path.join(MEM, "MEMORY.md")

M = dict(_simpmap.MAP)
M.update(_simpdict.MAP)

HEAD_A = u"**第 183 輪止（2026-11-17）："
HEAD_B = u"；165〜182 收十批外路報告"
TAIL_OLD = (u"**債：外路「防禦靶點機械貼標籤」未辦（全書體例，須先立判準・另案呈裁）"
            u"・積輪 0・待推十二筆**")

NEW_HEAD = (
    u"**第 184 輪止（2026-11-19）：6,848 行・906,981 B・sha `674fc9d53fee`・21 章・129 案"
    u"・附錄起 L6234（615 行）・印面段落 2,644／逾 320 字 0（唯一逾限者 L4518 乃『十一條如次』連綴豁免）"
    u"・兩式各 257 頁（11-17 20:53／20:55，該次重建已含 183）"
    u"・**積輪 1**（唯 184 未出冊；`hlgrid` 紅即此，非病）"
    u"・32 尺（紅唯 `srccchk`〔九項俱在雙子星 `pair*.py`，依前裁不碰〕＋`hlgrid`）"
    u"・**六單俱綠 168 目**（verify172 43・verify180 25・verify181 21・verify182 24・verify183 23・verify184 32）**")

NEW_184 = (
    u"；**184 收 183 所留之債「防禦靶點機械貼標籤」——依前裁只量不改靶點，另案呈裁**："
    u"靶點欄 **134**（129 案＋5 非案欄）・靶點語 **366**／去重 336"
    u"・掛「第N重」**80 欄／100 欄次**（一26・二48・三16・四10），**80 欄俱點名根本戒（婬／盜／殺／妄語），無一但書「第N重」者**"
    u"・罪級法源：戒文 **87**／律制 **3**／無法源 **44**"
    u"・**掛重戒而本罪非波羅夷者 73 欄，其在場自標延伸者 0**（全書延伸標記僅 6 語／4 欄：同構・同脈・互為表裡・滑坡・同一）"
    u"・多條案 69／134，掛重戒之 80 欄中 **51** 屬多條（最多 14 條）"
    u"；**其說半真半偽**——偽者三：L1070 早已宣告「第N重」之編號語義（四波羅夷之次，與城郭之喻無涉）"
    u"・和合 17 語俱戒名「破和合僧」而非無此法益（僧團22＋僧伽5・息世譏嫌4・少欲知足1）"
    u"・瞻病案落點誤置（其罪級實由【律制】得波羅夷，非無據）；"
    u"真者四：**十句義原文詞於 366 靶點語 0 見**・慈2／正法0 偏薄・73 欄延伸無標記・51 多條案一欄一掛名"
    u"；**呈裁四方案：甲・增補 L1070 宣告（宜採，0 險）／乙・73 欄在場標記「（本書之推）」（宜採，須重量段長）"
    u"／丙・法益補掛（擇要，只五事所涉之案）／丁・按條拆子標籤（宜駁，結構區依前裁）**"
    u"；同輪以「查無≠無」之戒自查引文，**得真病七事俱已刀**（`fix184a.py`・九錨各命中 1・逐字俱 `corpslice.Q` 回切）："
    u"客房里（U+91CC）→裡（62 輪自犯）・七日藥之因果誤置（烏鳥二問別在殘食之緣，與儲藥樁相鄰而非同樁）"
    u"・二引文非律語（「我今欲得雜食！」「我曹賈客常買賣生活…」）・菴婆羅村（語料 0 見，27 見之『菴婆羅』逐枚點名俱非村名）"
    u"・供酒之緣一從本律（唯拘睒彌主一請，醉於中路）・「起殺心斷其命」→律實答言「殺心」（與檀越婦樁之「以殺心」不可混）"
    u"・洴沙王／瓶沙王二形俱底本自有，從本書成例（敘事作瓶沙・逐字引文存洴沙）"
    u"；**新器 `hl184memchk.py`（十軸）——帳文自身亦是產物，其行號與計數亦是宣稱，須立尺**"
    u"；**⚠184 自犯：沿 183 帳之「積輪 4」遞加而稱「積輪 5」，未量產物 mtime——實則 11-17 已重建（帳內另有「183 輪補」一節明記『積輪 4 → 0』），今正為 1**"
    u"；**⚠二器之縫須對合而非擇一：probe184b 判「無法源 44」與 probe184f 判「無戒文行 45」數異而實同"
    u"（45＝42＋3 律制自帶罪級；89＝87＋0＋2 有戒文行而其文無罪級詞〔L3146／L3176 眾學法〕），差 1＝3−2**")

NEW_TAIL = (
    u"**債：靶點呈裁案候裁（甲・乙宜採／丙擇要／丁宜駁）——未奉裁前靶點欄一字不動**"
    u"・**積輪 1**（唯 184 未出冊，俟「重建」之令）・**待推十四筆**（183 止之十二筆＋本輪書・帳兩筆）")

raw = io.open(P, "rb").read()
t = raw.decode("utf-8")
print(u"原檔 %d B・sha %s" % (len(raw), hashlib.sha256(raw).hexdigest()[:12]))

lines = t.split(chr(10))
hit = [i for i, l in enumerate(lines) if u"](project-hulan-book-cases.md)" in l]
assert len(hit) == 1, u"索引須恰一行"
k = hit[0]
old = lines[k]
assert old.count(HEAD_A) == 1 and old.count(HEAD_B) == 1
assert old.index(HEAD_A) < old.index(HEAD_B)
a, b = old.index(HEAD_A), old.index(HEAD_B)
print(u"索引行 L%d・原 %d 字｜頭段 %d 字（L%d〜L%d 字元）" % (k + 1, len(old), b - a, a, b))
print(u"  舊頭段：" + old[a:b][:110] + u"…")
assert t.count(TAIL_OLD) == 1, u"債語須唯一"

new = old[:a] + NEW_HEAD + NEW_184 + old[b:]
new = new.replace(TAIL_OLD, NEW_TAIL, 1)
assert new.count(u"第 184 輪止") == 1 and new.count(u"第 183 輪止") == 0
assert new.count(NEW_TAIL) == 1 and TAIL_OLD not in new
assert new.startswith(old[:a]) and new.endswith(old[b:].replace(TAIL_OLD, NEW_TAIL, 1))
lines[k] = new
t2 = chr(10).join(lines)
assert t2.count(u"](project-hulan-book-cases.md)") == 1
print(u"新索引行 %d 字（+%d）｜新檔 %d B" % (len(new), len(new) - len(old), len(t2.encode("utf-8"))))

bad = [(ch, M[ch]) for ch in NEW_HEAD + NEW_184 + NEW_TAIL if ch in M]
print(u"新文簡形（MAP 聯集）：%d %s" % (len(bad), bad))
assert not bad, u"新文有簡形"
for w in (u"后", u"台", u"干", u"里", u"面", u"服", u"沉"):
    n = (NEW_HEAD + NEW_184 + NEW_TAIL).count(w)
    if n:
        print(u"  WATCH『%s』U+%04X %d 見（須目驗）" % (w, ord(w), n))
        for seg in (NEW_HEAD + NEW_184 + NEW_TAIL).split(u"・"):
            if w in seg:
                print(u"    " + seg[:90])

if not GO:
    print(u"\n[乾跑] 未寫檔。加 --go 落刀。")
    sys.exit(0)

bak = HP.bakpath(u"idx184", src=P)
io.open(bak, "wb").write(raw)
io.open(P, "wb").write(t2.encode("utf-8"))
rb = io.open(P, "rb").read()
assert rb == t2.encode("utf-8"), u"回讀不合"
print(u"\n落刀成｜備份 %s" % bak)
print(u"今 %d B・sha %s" % (len(rb), hashlib.sha256(rb).hexdigest()[:12]))