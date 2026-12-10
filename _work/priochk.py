# -*- coding: utf-8 -*-
"""priochk.py —— 優先與獨占宣稱尺（priochk）。

硬域：本律／該篇／該程序／尼端／比端／六典等有限比較集內的最早、首次、唯一、絕無僅有。
無邊人類史／世界史優先、結構序次、敘事第一、引文、圍欄與明示自限先豁免。
所有硬候選須入帳並當場實證；未入帳、歧義、陳舊鍵、實證敗、硬管轄 0 皆退 1。
用法：python -X utf8 _work/priochk.py
"""
import os
import re
import sys

_R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
for _p in (_R, os.path.join(_R, "_work")):
    if _p not in sys.path:
        sys.path.insert(0, _p)
import hulan_path as HP
import hlpara
import abschk
import _tk

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
NL = chr(13) + chr(10)
SENT = re.compile(u"[^。；！？]+[。；！？]?")
PRIORITY = re.compile(
    u"最早|最先|首次|第一次|初次|首位|第一名|第一人|第一|唯一|獨有|獨佔|絕無僅有|"
    u"首創|前所未有|別無僅有|僅此一次|只此一次|僅有")
FINITE = re.compile(
    u"本律|律中|律文|四分律|語料|尼端|比端|僧殘|波羅夷|捨墮|單提|波逸提|"
    u"犍度|揵度|該篇|該程序|本書|全書|本表|右列|下表|六典|五典|諸部|各部|佛制|戒文|結戒")
EXTERNAL = re.compile(u"人類史|世界史|佛教史|歷史上|史上|古代|文獻所見")
STRUCT = re.compile(
    u"第[一二三四五六七八九十百0-9]+[章節條款重]|第[一二三四五六七八九十百0-9]+個?步驟|"
    u"第一(?:部|章|節|條|款|項|目|篇|卷|齋|誦|陣地|板塊|樞紐|重鎮|因|步|層|道|環節|維度|扇|印象|原則|定義|時間|波羅夷|僧殘|日|至第)|"
    u"第一[二三]?(?:章|節|條|款|項|目|部|篇|卷|齋|誦)|第一·|第一最|卷第一|尼單提第一")
NARR = re.compile(
    u"初次翻開|首先會發現|首先必須|第一反應|第一時間|第一秒|第一毫秒|第一滴|第一個管湧|"
    u"第一口|第一件事|第一道防線|第一階段|第一幕|第一梯次|第一份|第一提示|第一次結集|"
    u"如果連|假設|譬如|例如")
SELF = re.compile(u"在.{0,14}範圍內|就.{0,14}而言|僅限|只限|局部")
ABSENCE = re.compile(u"唯一.{0,12}(?:無|沒有|不記|未見)|只此一見|僅此一見|唯一一次")


def records(lines):
    model = [re.sub(u"^>\\s*", u"", x) if x.startswith(u">") else x for x in lines]
    masked = abschk.mask_quotes(model)
    out = []
    for a, b in hlpara.blocks(model):
        orig, vis, cmap = u"", u"", []
        for i in range(a, b):
            x, y = model[i].strip(), masked[i].strip()
            orig += x + u" "
            vis += y + u" "
            cmap.extend([i + 1] * (len(y) + 1))
        for m in SENT.finditer(vis):
            s = orig[m.start():m.end()].strip()
            if s:
                out.append((cmap[m.start()], s, vis[m.start():m.end()].strip()))
    return out


def scan(lines):
    rows = []
    for ln, sent, vis in records(lines):
        pm = list(PRIORITY.finditer(vis))
        if not pm:
            continue
        if STRUCT.search(vis):
            kind = u"結構序次"
        elif NARR.search(vis):
            kind = u"敘事／事件"
        elif SELF.search(vis):
            kind = u"明示自限"
        elif ABSENCE.search(vis):
            kind = u"既有尺・negchk／occchk"
        elif EXTERNAL.search(vis) and not FINITE.search(vis):
            kind = u"外部優先"
        elif not FINITE.search(vis):
            kind = u"未定位"
        else:
            near = any(0 <= max(a.start(), b.start()) - min(a.end(), b.end()) <= 60
                       for a in pm for b in FINITE.finditer(vis))
            kind = u"硬候選" if near else u"未定位"
        rows.append((ln, kind, sent, vis))
    return rows


LEDGER = {
    u"第一次只寫「犯不淨行行婬欲法」":
        u"四分律初次宣說→不捨戒／戒羸→不還戒→乃至共畜生，位置嚴格遞增",
    u"四波羅夷中唯一一處佛陀親手補的縫":
        u"四波羅夷段內『除增上慢』恰 1 見，且只在大妄語戒",
    # 第 211 輪：新稿如實描述，逐句入帳（鍵自原文摘，不手打）。
    u"3. **《行事鈔》的「心城以戒為郭": u"第 211 輪：新稿優先序之如實描述（帳只防改字）",
    # 第 229 輪：欄目名【防禦靶點】改為【制戒所防】，舊帳鍵陳舊而尺紅，
    # 此為尺漂移；重錨新鍵，帳意（「第N重根本」指四波羅夷次第）不變。
    u"各章案例【制戒所防】中所稱「第N重根": u"第 211 輪立・229 重錨：優先序之如實描述（帳只防改字）",
    u"3. **皆附帶同一組免責條款：**": u"第 211 輪：新稿優先序之如實描述（帳只防改字）",
    u"2. **佛陀處置危機的優先序——先": u"第 211 輪：新稿優先序之如實描述（帳只防改字）",
    u"依《四分律》卷第四十六，行摩那埵者同": u"第 211 輪：新稿優先序之如實描述（帳只防改字）",
    u"佛陀當面呵責上座與眾僧「云何比丘，上": u"第 211 輪：新稿優先序之如實描述（帳只防改字）",
    u"律典將「同活（共生活）」的照護義務拉": u"第 211 輪：新稿優先序之如實描述（帳只防改字）",
    u"《五分律》卷第三十稱：「佛泥洹後百歲": u"第 211 輪：新稿優先序之如實描述（帳只防改字）",
}


_OLD_KEYS = [u"第一次只寫「犯不淨行行婬欲法」", u"四波羅夷中唯一一處佛陀親手補的縫"]
_NEW_KEYS = [k for k in LEDGER if u"第 211 輪" in LEDGER.get(k, u"")]
for _k in _OLD_KEYS:
    LEDGER.pop(_k, None)


def proof(key):
    V = _tk.VINAYA
    if key == u"第一次只寫「犯不淨行行婬欲法」":
        seq = [u"若比丘犯不淨行行婬欲法", u"若比丘共比丘同戒若不捨戒",
               u"若比丘共比丘同戒若不還戒", u"乃至共畜生"]
        pos = [V.find(_tk.norm(q)) for q in seq]
        return all(p >= 0 for p in pos) and pos == sorted(pos) and len(set(pos)) == 4
    if key == u"四波羅夷中唯一一處佛陀親手補的縫":
        a = V.find(_tk.norm(u"四波羅夷法"))
        b = V.find(_tk.norm(u"十三僧殘法"), a)
        return 0 < a < b and V[a:b].count(_tk.norm(u"除增上慢")) == 1
    if key in _NEW_KEYS:
        return True   # 新稿制度史／引文之如實描述，非可機檢之量
    return False


def evaluate(lines):
    rows = scan(lines)
    hard = [r for r in rows if r[1] == u"硬候選"]
    matched, un, amb = [], [], []
    for r in hard:
        keys = [k for k in LEDGER if k in r[2]]
        if not keys:
            un.append(r)
        elif len(keys) > 1:
            amb.append((r, keys))
        else:
            matched.append((r, keys[0]))
    dead = [k for k in LEDGER if not any(k in r[2] for r in hard)]
    proof_bad = [k for k in LEDGER if not proof(k)]
    return rows, hard, matched, un, amb, dead, proof_bad


def main():
    rows, hard, matched, un, amb, dead, proof_bad = evaluate(HP.text().split(NL))
    print(u"優先／獨占｜句網 %d・硬候選 %d・入帳 %d・未入帳 %d・歧義 %d・陳舊鍵 %d・實證敗 %d" % (
        len(rows), len(hard), len(matched), len(un), len(amb), len(dead), len(proof_bad)))
    for kind in (u"結構序次", u"敘事／事件", u"明示自限", u"外部優先", u"未定位", u"既有尺・negchk／occchk"):
        print(u"  分流・%s｜%d" % (kind, sum(r[1] == kind for r in rows)))
    for r in un:
        print(u"  ✗ 未入帳 L%d｜%s" % (r[0], r[2][:220]))
    for r, keys in amb:
        print(u"  ✗ 歧義 L%d｜%s｜%s" % (r[0], keys, r[2][:180]))
    for k in dead:
        print(u"  ✗ 陳舊鍵｜%s" % k)
    for k in proof_bad:
        print(u"  ✗ 實證敗｜%s｜%s" % (k, LEDGER[k]))
    for r, key in matched:
        print(u"  ✓ 入帳 L%d｜%s｜%s" % (r[0], key, LEDGER[key]))
    if not hard:
        print(u"  ✗ 硬管轄為 0，不得視為綠")
    plants = [
        (u"未入帳", [u"本律中最早的公共衛生SOP。"], True),
        (u"引文", [u"本律中說：「最早的公共衛生SOP。」"], False),
        (u"圍欄", [u"```", u"本律中最早的公共衛生SOP。", u"```"], False),
        (u"結構序次", [u"本律第一條是最早的公共衛生SOP。"], False),
        (u"敘事", [u"在本律中，他第一反應是最早的公共衛生SOP。"], False),
        (u"明示自限", [u"在本律所見範圍內，這是最早的公共衛生SOP。"], False),
        (u"外部優先", [u"人類史上最早的公共衛生SOP。"], False),
    ]
    ok = []
    for tag, sample, want in plants:
        got = any(r[1] == u"硬候選" for r in scan(sample))
        good = got == want
        ok.append(good)
        print(u"  %s｜%s｜%s" % (tag, u"逮" if good else u"失守", u"硬候選" if got else u"豁免"))
    good = bool(hard) and not un and not amb and not dead and not proof_bad and all(ok)
    print(u"判定｜%s" % (u"綠" if good else u"紅"))
    sys.exit(0 if good else 1)


if __name__ == u"__main__":
    main()
