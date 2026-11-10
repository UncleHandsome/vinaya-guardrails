# -*- coding: utf-8 -*-
"""第 162 輪·九十單提五板塊重組（報告④·奉丁令）——以 r157_map 為單一法源。

法：
  一·整塊搬移：舊案例之正文一字不易，唯改其案號；板塊之隸屬與新章由 r157_map.plan() 定。
  二·拆案二處（九章案例十→63／46；九章案例十一→57,61,62／56,60,65）：
      其條文·因緣·剖析諸行**自原文逐行抽取**重组，不重打；新案題·靶點·領句另撰。
  三·矩陣自算：條號之歸屬由 THEME 生，不手排（數由產物算）。
  四·章題·導言·結語去其「1～45／46～90」之腰斬語，改五板塊之說。
  五·指針 sweep：全書「第八章案例N／第九章案例N」依新舊對照改；歧義者（拆案之舊號）逐處判。
用法：python -X utf8 _work/r162_rebuild.py [--go]
"""
import io
import os
import re
import sys
import hashlib

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, u"_work"))
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
import hulan_path as HP  # noqa: E402
import r157_map as M  # noqa: E402
import _simpdict as SD  # noqa: E402
try:
    import _simpmap as SM
except Exception:
    SM = None
MAP = dict(SD.MAP)
if SM is not None:
    MAP.update(SM.MAP)
CR = chr(13) + chr(10)
GO = u"--go" in sys.argv[1:]
U = u"零一二三四五六七八九"


def cn(n):
    return M.int2cn(n)


raw = io.open(HP.SRC, encoding="utf-8", newline=u"").read()
L = raw.split(CR)
N0 = len(L)
print(u"【起】%d 行·%d B·sha %s" % (N0, len(raw.encode("utf-8")),
                                    hashlib.sha256(raw.encode("utf-8")).hexdigest()[:12]))

H1 = [i for i, l in enumerate(L) if l.startswith(u"# ")]
CH = {}
for k, i in enumerate(H1):
    m = re.match(u"^# 第([八九])章", L[i])
    if m:
        CH[m.group(1)] = (i, H1[k + 1] if k + 1 < len(H1) else len(L))
assert set(CH) == {u"八", u"九"}, CH


def blocks(a, b):
    """回 [(案號, 起, 訖)] 與非案例之諸節界。"""
    cs = []
    for i in range(a, b):
        m = re.match(u"^#### 案例([一二三四五六七八九十]+)：", L[i])
        if m:
            cs.append((M.cn2int(m.group(1)), i))
    out = []
    for k, (no, i) in enumerate(cs):
        j = cs[k + 1][1] if k + 1 < len(cs) else b
        #  案塊止於次一 #### 或 ### 或 ## 或 #
        j2 = next((t for t in range(i + 1, b) if L[t].startswith((u"#### ", u"### ", u"## ", u"# "))), b)
        out.append((no, i, j2))
    return out


B8, B9 = blocks(*CH[u"八"]), blocks(*CH[u"九"])
print(u"舊案：第八章 %d·第九章 %d" % (len(B8), len(B9)))
SRC_BLK = {(u"八", no): (i, j) for no, i, j in B8}
SRC_BLK.update({(u"九", no): (i, j) for no, i, j in B9})


def grab(ch, no, pred):
    """自某案塊中取合於 pred 之行（原文，不重打）。"""
    i, j = SRC_BLK[(ch, no)]
    return [l for l in L[i:j] if pred(l)]


def one(ch, no, frag):
    g = grab(ch, no, lambda l: frag in l)
    assert len(g) == 1, (ch, no, frag, len(g))
    return g[0]


# ── 拆案之四新块（條文·因緣·剖析俱自原文抽取） ──────────────
def split_case(title, rules, scenes, targets, analyses, extra_head=None):
    out = [title]
    if extra_head:
        out += extra_head
    out += rules + [u""]
    out += [u"* **【案發現場（制戒因緣）】：**  "] + scenes + [u""]
    out += [u"* **【防禦靶點】：**" + targets, u""]
    out += [u"* **【行為心理剖析】：**  "] + analyses
    return out


SPLIT_BODY = {}
#  63 → 板塊一（言語）
SPLIT_BODY[(u"九", 10, 1)] = split_case(
    u"#### 案例五：認知冷暴力與身份動搖——故疑惱他比丘戒（第63條）",
    [one(u"九", 10, u"【第63條 條文】")],
    [one(u"九", 10, u"動搖身份的認知冷暴力")],
    u"【語言微暴力與精神控制】、【以名相知識碾壓同修之防】、【令須臾間不樂之保護網】。",
    [one(u"九", 10, u"身份動搖（Gaslighting）")])
#  46 → 板塊五（人際）
SPLIT_BODY[(u"九", 10, 5)] = split_case(
    u"#### 案例五：人際惡意契約——誑騙同行先與食後驅逐戒（第46條）",
    [one(u"九", 10, u"【第46條 條文】")],
    [one(u"九", 10, u"放鴿子與人格侮辱")],
    u"【以承諾實施人身支配】、【契約誠信之心理防護】、【微型權力霸凌之防】。",
    [one(u"九", 10, u"將第46條從雜物堆中拯救出來")])
#  57,61,62 → 板塊四（生態）
SPLIT_BODY[(u"九", 11, 4)] = split_case(
    u"#### 案例二：微觀生態與敬畏生命——露地燃火（第57條）、故斷畜命（第61條）與飲蟲水（第62條）",
    [one(u"九", 11, u"【第57條 條文】"), one(u"九", 11, u"【第61條 條文】"),
     one(u"九", 11, u"【第62條 條文】")],
    [one(u"九", 11, u"逃避監督引發的焚寺大火"), one(u"九", 11, u"迦留陀夷的射鳥血跡")],
    u"【第三重根本：殺戒（微細生命與過失毀滅）】、【規避監督引發災難之防範】、【器具化慈悲】。",
    [u"  1. **微小生命與過失毀滅：** 故斷畜命（61）與飲蟲水（62）把護生推進到肉眼難見之層；"
     u"露地燃火（57）則記一樁由「逃離監督」而起的焚寺大火——其初機只是找一個沒有長老在場的輕鬆角落。",
     one(u"九", 11, u"逃避同儕監督所產生的毀滅性外部性")])
#  56,60,65 → 板塊五（准入與生活威儀）
SPLIT_BODY[(u"九", 11, 5)] = split_case(
    u"#### 案例十：准入審查與生活威儀——知年未滿二十與授大戒（第65條）、半月洗浴（第56條）與新衣壞色（第60條）",
    [one(u"九", 11, u"【第65條 條文】"), one(u"九", 11, u"【第56條 條文】"),
     one(u"九", 11, u"【第60條 條文】")],
    [one(u"九", 11, u"夜半索食啼哭的少年"), one(u"九", 11, u"國王在浴室外的屈辱等待")],
    u"【僧團准入門檻之生理風控】、【破除視覺自戀與特權壟斷】、【少欲知足之日常節拍】。",
    [u"  1. **誰能進來，與進來之後如何穿衣沐浴：** 未滿二十而授大戒（65），律明言「此人不得戒」——"
     u"羯磨自始無效，不是事後懲罰而已；半月洗浴（56）與新衣壞色（60）則把少欲落在身體與視覺的日常節拍上。",
     one(u"九", 11, u"主動「弄壞」一點點完美")])

# ── 依 map 组装新章之案例節 ─────────────────────────────────
rows, cnt = M.plan()
#  映射須於改前取：plan() 讀活書，改後再取即得新→新之映射（162 之實害）。今存快照供指針 sweep。
import json
SNAP = {}
for _ch, _t, _new, _ch0, _no0, _ns, _ti, _sp in rows:
    SNAP.setdefault(u"%s|%d" % (_ch0, _no0), []).append([_ch, _new, _ns, _sp])
io.open(os.path.join(ROOT, u"_work", u"_r162_mp.json"), "w", encoding="utf-8").write(
    json.dumps(SNAP, ensure_ascii=False, indent=1))
print(u"【映射快照】%d 鍵（含拆案之歧義鍵）已存 _work/_r162_mp.json" % len(SNAP))
THEME_HEAD = {
    1: u"### 【第一板塊：言語與知見防線——從字詞放逸到司法解構】",
    2: u"### 【第二板塊：空間幾何與兩性隔離——日光之下的可見性防禦】",
    3: u"### 【第三板塊：飲食與餐桌公義——從餐桌公義到身念處的生理急煞車】",
    4: u"### 【第四板塊：微觀生態與敬畏生命——在泥土草木蟲水間修習無害】",
    5: u"### 【第五板塊：人際秩序、司法與組織邊界——共有物資、程序正義與神聖符號】",
}
new_cases = {u"八": [], u"九": []}
last = None
for ch, t, new, ch0, no0, ns, title, sp in rows:
    if t != last:
        new_cases[ch] += [THEME_HEAD[t], u""]
        if t == 3:
            lead = [l for l in L[CH[u"八"][0]:CH[u"八"][1]] if l.startswith(u"在《四分律》原典中")]
            assert len(lead) == 1, len(lead)
            new_cases[ch] += [lead[0], u""]
        last = t
    if sp:
        body = SPLIT_BODY[(ch0, no0, t)]
    else:
        i, j = SRC_BLK[(ch0, no0)]
        body = L[i:j]
        while body and not body[-1].strip():
            body.pop()
        while body and body[-1].strip() == u"---":
            body.pop()
        while body and not body[-1].strip():
            body.pop()
        body = list(body)
        body[0] = re.sub(u"^#### 案例[一二三四五六七八九十]+：", u"#### 案例%s：" % cn(new), body[0])
    new_cases[ch] += body + [u"", u"---", u""]
print(u"新案：第八章 %d·第九章 %d（合 %d）" % (cnt[u"八"], cnt[u"九"], sum(cnt.values())))

# ── 矩陣自算 ────────────────────────────────────────────────
def matrix(ch):
    ts = [t for t in sorted(M.THEME_NAME) if M.CH_OF[t] == ch]
    out = [u"```", u"【九十單提法·%s】" % (u"板塊一〜三" if ch == u"八" else u"板塊四〜五")]
    out.append(u"│")
    for k, t in enumerate(ts):
        ns = sorted(n for n, v in M.THEME.items() if v == t)
        branch = u"└─" if k == len(ts) - 1 else u"├─"
        out.append(u"%s 板塊%s·%s（%d條）" % (branch, cn(t), M.THEME_NAME[t], len(ns)))
        pad = u"     " if k == len(ts) - 1 else u"│    "
        for z in range(0, len(ns), 12):
            out.append(pad + u" ".join(str(x) for x in ns[z:z + 12]))
    out.append(u"```")
    return out


# ── 章之重组 ────────────────────────────────────────────────
CH_TITLE = {
    u"八": (u"# 第八章 九十單提（一）：言語、空間與飲食",
           u"## ——板塊一至三：口之真實、身之界線與餐桌之公義"),
    u"九": (u"# 第九章 九十單提（二）：生態、人際與司法",
           u"## ——板塊四至五：微觀護生、組織邊界與神聖符號"),
}
INTRO = {
    u"八": u"本章與第九章合起來解剖九十單提法（波逸提，巴利 Pācittiya）。**今不復以條號腰斬為前後各四十五**，"
           u"而依行為性質分為五板塊：本章任板塊一至三（言語與知見·空間與兩性·飲食與餐桌），"
           u"第九章任板塊四至五（微觀生態·人際司法與組織邊界）。同類之條雖跨條號，今聚於一板塊；"
           u"板塊之歸屬與條號俱見下之矩陣，其條號之歸俱見下之矩陣（1〜90 各歸一次，不重不漏）。",
    u"九": u"本章承第八章，任九十單提之板塊四至五：**微觀生態與敬畏生命**（10·11·19·20·57·61·62），"
           u"與**人際秩序、司法與組織邊界**（含物資規格與神聖符號）。舊稿以「第46～90條」名本章，"
           u"今改從主題——板塊四之諸條本散在舊第八章，今與故斷畜命、飲蟲水同聚，護生之義乃得連貫。",
}
OUTRO = {
    u"八": u"### 五、 結語與過渡：言語、空間與飲食既立，下一步是生命與組織",
    u"九": u"### 五、 結語與過渡：比丘戒的最後拼圖",
}

newL = list(L)
#  由後而前代換兩章
for ch in (u"九", u"八"):
    a, b = CH[ch]
    #  旧章之諸節：取第三節（案例）之前與第四節之後
    sec3 = next(i for i in range(a, b) if L[i].startswith(u"### 三、"))
    sec4 = next(i for i in range(a, b) if L[i].startswith(u"### 四、"))
    head = [CH_TITLE[ch][0], CH_TITLE[ch][1], u""]
    #  保留旧章首之引文（> 波逸提者…）
    ep = [l for l in L[a:sec3] if l.startswith(u"> ")]
    head += ep + [u"", u"---", u""]
    head += [u"### 一、 五板塊之分類原則：同類相聚，不以條號腰斬", u"", INTRO[ch], u"", u"---", u""]
    head += [u"### 二、 九十單提·%s矩陣（條號自算法源）" % (u"板塊一〜三" if ch == u"八" else u"板塊四〜五"),
             u"", u"板塊之條號歸屬如下（由法源自算，非手排）：", u""]
    head += matrix(ch) + [u"", u"---", u""]
    head += [u"### 三、 核心案例深度剖析", u"", u"---", u""]
    body = new_cases[ch]
    #  第四節以下保留，唯去其腰斬語
    tail = L[sec4:b]
    tail = [l.replace(u"這前四十五條單提戒", u"本章諸板塊之單提戒")
             .replace(u"透過這四十五條法規", u"透過這些法規")
             .replace(u"縱觀第八章這前四十五條單提戒", u"縱觀本章諸板塊之單提戒")
             .replace(u"後半部（第46～90條）", u"板塊四與板塊五")
             .replace(u"前半部（第1～45條）", u"板塊一至板塊三")
            for l in tail]
    #  第五節之題與過渡語
    tail = [OUTRO[ch] if l.startswith(u"### 五、") else l for l in tail]
    newL[a:b] = head + body + tail
    print(u"【%s】L%d〜L%d 重组：前 %d 行＋案例 %d 行＋後 %d 行" % (ch, a + 1, b, len(head), len(body), len(tail)))

out = CR.join(newL)
assert out.count(chr(13)) == len(newL) - 1 == out.count(chr(10)), u"CRLF 形制不合"
bad = []
for c in sorted({x for x in (INTRO[u"八"] + INTRO[u"九"] + u"".join(THEME_HEAD.values())) if x in MAP}):
    bad.append(u"簡形 U+%04X %s" % (ord(c), c))
n8 = sum(1 for l in newL[CH[u"八"][0]:] if l.startswith(u"#### 案例"))
print(u"【檢】病 %d｜%s" % (len(bad), u"·".join(bad) or u"無"))
assert not bad, bad
if not GO:
    io.open(os.path.join(ROOT, u"_work", u"_r162_dry.txt"), "w", encoding="utf-8", newline=u"\n").write(out.replace(CR, u"\n"))
    print(u"（乾跑·未寫書）%d 行→%d 行｜新稿另存 _work/_r162_dry.txt 供覆讀" % (N0, len(newL)))
    sys.exit(0)
BK = HP.bakpath(u"r162")
io.open(BK, "wb").write(raw.encode("utf-8"))
io.open(HP.SRC, "wb").write(out.encode("utf-8"))
assert io.open(HP.SRC, encoding="utf-8", newline=u"").read() == out
print(u"【入冊】備份 %s·%d 行·%d B·sha %s" % (
    os.path.basename(BK), len(newL), len(out.encode("utf-8")),
    hashlib.sha256(out.encode("utf-8")).hexdigest()[:12]))
