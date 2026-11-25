# -*- coding: utf-8 -*-
"""第 185 輪・專案記憶索引（MEMORY.md）之更新——唯索引一行，topic 檔已由 mem185.py 入帳。

法：不重打舊文。以兩唯一標記切出「第 184 輪止…」之頭段（含 184 之詳），整段易為 185 之實測；
    另以唯一錨易其「債」語。184 之詳不逕抄——其全文仍在 topic 檔，索引只留今態。
自證：①先跑 hl185memchk.py（十軸・內含七單子進程與產物同齡比對），須 rc=0 且 73 合；
      ②本器自量正本之位元組・sha・行數・章案・附錄・印面段落，與新文之數逐一對合（assert）；
      ③積輪自 topic 檔之「補・印面重建」標頭推，不遞加舊帳之數。
用法：python -X utf8 _work/hl185idx.py [--go]
"""
import hashlib
import io
import os
import re
import subprocess
import sys

_R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, _R)
sys.path.insert(1, os.path.join(_R, "_work"))
import hulan_path as HP
import hlpara
import _simpmap
import _simpdict
import pairsimp

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
GO = u"--go" in sys.argv
MEM = r"C:\Users\lionc\.qoder\projects\C--Users-lionc-OneDrive-----------------\memory"
P = os.path.join(MEM, "MEMORY.md")
LED = os.path.join(MEM, "project-hulan-book-cases.md")

M = dict(_simpmap.MAP)
M.update(_simpdict.MAP)

print(u"== 甲・同齡自證（先跑帳文覆核器）==")
mc = os.path.join(_R, "_work", "hl185memchk.py")
p = subprocess.run([sys.executable, u"-X", u"utf8", mc], capture_output=True)
out = p.stdout.decode("utf-8", "replace")
m = re.search(u"第 185 輪帳文覆核：(\\d+)\\s*合[・‧]\\s*(\\d+)\\s*不合", out)
print(u"  hl185memchk rc=%d｜%s" % (p.returncode, m.group(0) if m else u"（無總結行）"))
assert p.returncode == 0 and m and m.group(1) == u"73" and m.group(2) == u"0", \
    u"帳文覆核未過，索引不可入：%s" % out[-400:]

print(u"\n== 乙・自量今產物 ==")
raw = io.open(HP.SRC, "rb").read()
T = raw.decode("utf-8")
L = T.split(chr(13) + chr(10))
NB, SHA, NL_ = len(raw), hashlib.sha256(raw).hexdigest()[:12], len(L)
NCH = sum(1 for x in L if re.match(u"^# 第[一二三四五六七八九十]+章", x))
NCA = sum(1 for x in L if x.startswith(u"#### 案例"))
apx = hlpara.apx_of(L)
cen = hlpara.census(L, apx)
ov = [(c, n) for c, n in cen if c > 320]
NTGT = sum(1 for x in L if re.match(u"^\\s*(?:\\*\\s*)?\\*\\*【防禦靶點】", x))
led = io.open(LED, encoding="utf-8", newline="").read()
BUILDS, DATED = [], []
for mm in re.finditer(u"^## 第 (\\d+) 輪(.*)$", led, re.M):
    n, rest = int(mm.group(1)), mm.group(2)
    if rest.startswith(u"補・印面重建"):
        BUILDS.append(n)
    elif rest.startswith(u"（2026-"):
        DATED.append(n)
built = max(BUILDS) if BUILDS else 0
JILEI = [n for n in DATED if n > built]
print(u"  正本 %d B・sha %s・%d 行｜章 %d・案 %d｜附錄起 L%d（%d 行）"
      % (NB, SHA, NL_, NCH, NCA, apx + 1, NL_ - apx))
print(u"  印面段落 %d・逾 320 者 %s｜靶點欄 %d" % (len(cen), ov, NTGT))
print(u"  末次重建輪 %d｜積輪 %d %s｜帳 %d B・CR %d・LF %d"
      % (built, len(JILEI), JILEI, len(led.encode("utf-8")),
         led.count(chr(13)), led.count(chr(10))))
assert (NB, SHA, NL_, NCH, NCA, apx + 1, NL_ - apx, len(cen), NTGT) == \
    (907372, u"c270acf87f29", 6848, 21, 129, 6234, 615, 2644, 134), u"今量與新文之數不合"
assert ov == [(696, 4518)] and u"十一條如次" in L[4517], u"逾限段非連綴豁免"
assert JILEI == [184, 185], u"積輪非 2"
assert led.count(chr(13)) == 0, u"帳之行尾未歸一"

HEAD_A = u"**第 184 輪止（2026-11-19）："
HEAD_B = u"；165〜182 收十批外路報告"
TAIL_OLD = (u"**債：靶點呈裁案候裁（甲・乙宜採／丙擇要／丁宜駁）——未奉裁前靶點欄一字不動**"
            u"・**積輪 1**（唯 184 未出冊，俟「重建」之令）"
            u"・**待推十四筆**（183 止之十二筆＋本輪書・帳兩筆）")

NEW_HEAD = (
    u"**第 185 輪止（2026-11-19）：6,848 行・907,372 B・sha `c270acf87f29`・21 章・129 案"
    u"・附錄起 L6234（615 行）・印面段落 2,644／逾 320 字 0（唯一逾限者 L4518 之 696 字乃『十一條如次』連綴豁免）"
    u"・靶點欄 134（一字未動，候裁）"
    u"・兩式各 257 頁（11-17 20:53／20:55，該次重建已含 183）"
    u"・**積輪 2**（184・185 未出冊；`hlgrid` 紅即此，非病）"
    u"・32 尺（紅唯 `srccchk`〔九項俱在雙子星 `pair*.py`，依前裁不碰〕＋`hlgrid`）"
    u"・**七單俱綠 199 目**（verify172 43・verify180 25・verify181 21・verify182 24・verify183 23"
    u"・verify184 32・verify185 31）**")

NEW_185 = (
    u"；**185 乃自查輪（非外路）：提舍尼／眾學法二區之引文歸真，六事俱刀**"
    u"（`fix185a.py`・受改六行 L2988/3144/3171/3172/3174/3215・行數不變・＋391 B・逐字俱 `corpslice.Q` 回切）："
    u"①悔過語歸真「大德！我犯可呵法，所不應為，我今向大德悔過」（舊作「長老，我犯了可呵責法…發露悔過」，二偽形語料 0 見）"
    u"②佛呵責歸真（為執杖不恭敬者說法／與不恭敬反抄衣人說法／汝所為非…／呵責如上；五偽形全檔 0：無上甘露・輕慢心・云何愚癡人・來為我說法・泥地）"
    u"③居士語拆緣（溢鉢受食緣與大摶飯緣各冠其緣，舊拼接形 0 見）"
    u"④「嚼飯作聲」乃比丘嫌責非世尊呵責・定義歸真作「口不容受」"
    u"⑤開緣歸屬三戒（鉢小・墮案屬 26 用意受食／27 當平鉢受食／28 平鉢受羹；噎而索水屬含飯語・嚼乾餅及燋飯屬嚼飯作聲）"
    u"⑥象力削語回補（＋12 字「設眾僧中問時亦復如是」）"
    u"；**三案判偽病灶，書不改**（184 債④之罪級・高床乃第84條案題非此緣・驢牛字序底本自有）"
    u"；**一殭尺補實**：verify184／185 之 WATCH 軸以 `getattr(mod,'WATCH',())` 吞 None ⇒ 管轄 0 字而恆綠；"
    u"今併 `pairsimp.WATCH`＋盯形七字（后台干里面服沉，兩字典俱不收，入 MAP 即誤傷）＝**8 字**，"
    u"自印管轄＋逐枚上下文窗（非 `.index` 之首見窗）＋目驗白名單，各添一負測植（后 U+540E，不在 MAP 故不旁及）"
    u"⇒ **五植／七植俱逮・旁及 0**"
    u"；**新器 `hl185memchk.py`（十軸・73 合）**：歸屬之判以結戒句「當如是說：X，式叉迦羅尼／尸叉罽賴尼」"
    u"自語料前窗取——**底本異譯兩形 40／72 見，只認其一即錯配而假綠**（四十一・四十二作尸叉罽賴尼，本書 L3161 按語已記）"
    u"；**⚠185 自犯：`_tk.norm` 折標點故計數有跨句偶合**——「應當作」1 見實原檔「應，當作」（跋難陀涅槃語）・"
    u"「鉢小」6 見＝3 真＋3 偶合（大鉢、小鉢），**須印原檔跨度乃可判**；又「若鉢小」語料 0 見"
    u"（律實作「或鉢小故食時棄飯」／「或時鉢小」），我初稱其出二十六／二十七乃不精確"
    u"；**⚠換行口徑之新戒：通用換行讀＋`newline=\"\"` 寫，把全帳 215 個 CRLF 轉成 LF 而位元組數不顯**——"
    u"今刻意歸一為全 LF（CR 0・LF 3,799・726,774 B），以「除行尾外一字不易」之 assert 自證；"
    u"讀寫須同口徑（`newline=\"\"`），且量 CR／LF 之數非只量位元組")

NEW_TAIL = (
    u"**債：①靶點呈裁案候裁（甲・乙宜採／丙擇要／丁宜駁）——未奉裁前靶點欄一字不動**"
    u"・②引文閘未全書掃（184 覆六案 125 枚＋185 六行；白話引號與逐字宣稱之界無明文凡例，宜併靶點案裁）"
    u"・③粗體兼表強調與逐字，故無形制之尺能判「此引號是否自稱逐字」＝尺之盲側"
    u"・④有戒文行而其文無罪級詞者 2 欄（L3146／L3176 眾學法）宜另輪量而後刀"
    u"・**積輪 2**（184・185 未出冊，俟「重建」之令）・**待推十六筆**（184 止之十四筆＋本輪書・帳兩筆）")

rawm = io.open(P, "rb").read()
t = rawm.decode("utf-8")
print(u"\n== 丙・索引之刀 ==")
print(u"  原檔 %d B・sha %s・CR %d" % (len(rawm), hashlib.sha256(rawm).hexdigest()[:12],
                                       t.count(chr(13))))
lines = t.split(chr(10))
hit = [i for i, l in enumerate(lines) if u"](project-hulan-book-cases.md)" in l]
assert len(hit) == 1, u"索引須恰一行"
k = hit[0]
old = lines[k]
assert old.count(HEAD_A) == 1 and old.count(HEAD_B) == 1
assert old.index(HEAD_A) < old.index(HEAD_B)
a, b = old.index(HEAD_A), old.index(HEAD_B)
print(u"  索引行 L%d・原 %d 字｜頭段 %d 字（含 184 之詳，其全文仍在 topic 檔）" % (k + 1, len(old), b - a))
assert t.count(TAIL_OLD) == 1, u"債語須唯一"

new = old[:a] + NEW_HEAD + NEW_185 + old[b:]
new = new.replace(TAIL_OLD, NEW_TAIL, 1)
assert new.count(u"第 185 輪止") == 1 and new.count(u"第 184 輪止") == 0
assert new.count(NEW_TAIL) == 1 and TAIL_OLD not in new
assert new.startswith(old[:a]) and new.endswith(old[b:].replace(TAIL_OLD, NEW_TAIL, 1))
assert u"第 184 輪" not in new and u"184 債④" in new
lines[k] = new
t2 = chr(10).join(lines)
assert t2.count(u"](project-hulan-book-cases.md)") == 1
assert t2.count(chr(13)) == 0, u"索引檔行尾須仍全 LF"
print(u"  新索引行 %d 字（%+d）｜新檔 %d B" % (len(new), len(new) - len(old), len(t2.encode("utf-8"))))

NEW = NEW_HEAD + NEW_185 + NEW_TAIL
bad = [(ch, M[ch]) for ch in NEW if ch in M]
print(u"  新文簡形（MAP 聯集 %d 字）：%d %s" % (len(M), len(bad), bad))
assert not bad, u"新文有簡形"
WJ = (set(getattr(pairsimp, u"WATCH", ()) or ()) | set(u"后台干里面服沉"))
for w in sorted(WJ):
    n = NEW.count(w)
    if n:
        print(u"  盯形『%s』U+%04X %d 見（須目驗）" % (w, ord(w), n))
        for seg in NEW.split(u"・"):
            if w in seg:
                print(u"    " + seg[:96])

if not GO:
    print(u"\n[乾跑] 未寫檔。加 --go 落刀。")
    sys.exit(0)

bak = HP.bakpath(u"idx185", src=P)
io.open(bak, "wb").write(rawm)
io.open(P, "wb").write(t2.encode("utf-8"))
rb = io.open(P, "rb").read()
assert rb == t2.encode("utf-8"), u"回讀不合"
print(u"\n落刀成｜備份 %s" % bak)
print(u"今 %d B・sha %s" % (len(rb), hashlib.sha256(rb).hexdigest()[:12]))