# -*- coding: utf-8 -*-
"""ratiochk.py —— 比率、倍數與單位換算尺（ratiochk）。

硬域：無分母數字倍數、明確單位換算、有限律制單位與比例原則。引文、圍欄、百分比修辭、
法律術語「比例原則」、結構序次先豁免。硬候選須入帳並當場實證。
用法：python -X utf8 _work/ratiochk.py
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
NUM = u"(?:[一二三四五六七八九十百千零〇兩0-9]+(?:\\.[0-9]+)?)"
MULT = re.compile(NUM + u"\\s*倍|百倍以上|無數倍|千倍|萬倍")
UNIT_TOKEN = u"(?:由旬|肘|搩手|磔手|夜|半月|十五日|十五天|六夜|六天|天|日|小時|分鐘|秒|毫秒|微秒|公里|里)"
EXPLICIT_CONV = re.compile(
    NUM + u"\\s*" + UNIT_TOKEN + u"\\s*(?:＝|等於|相當於|約|合計|折合|計作|當作)\\s*" + NUM + u"\\s*" + UNIT_TOKEN + u"|"
    + NUM + u"\\s*" + UNIT_TOKEN + u"\\s*[（(]\\s*(?:約|相當於|等於)?\\s*" + NUM + u"\\s*" + UNIT_TOKEN)
UNITCLAIM = re.compile(
    u"三由旬（古印度路程單位，本書不換算現代距離）|五六由旬（古印度路程單位）|"
    u"離衣六夜|限定六夜必須回防|半月摩那埵")
PROPORTION = re.compile(u"按人數計算比例")
RHET = re.compile(u"百分之百|比例原則|比例感|守比例|成功率")
STRUCT = re.compile(u"第[一二三四五六七八九十百0-9]+[日天夜步階]|第[一二三四五六七八九十百0-9]+個?步驟")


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
        hard = list(MULT.finditer(vis)) + list(EXPLICIT_CONV.finditer(vis)) + list(UNITCLAIM.finditer(vis)) + list(PROPORTION.finditer(vis))
        if hard:
            kind = u"硬候選"
        elif RHET.search(vis):
            kind = u"修辭／法律術語"
        elif STRUCT.search(vis):
            kind = u"結構序次"
        else:
            continue
        rows.append((ln, kind, sent, vis))
    return rows


LEDGER = {
    u"三由旬（古印度路程單位，本書不換算現代距離）": u"四分律『三由旬』13 見；本書明示不換算現代距離",
    u"五六由旬（古印度路程單位）": u"四分律『五六由旬』4 見；只記古印度單位",
    u"離衣六夜": u"第29條『離衣宿乃至六夜』恰 1 見",
    u"限定六夜必須回防": u"第29條『離衣宿乃至六夜』恰 1 見",
    u"半月摩那埵": u"『應在二部僧中半月行摩那埵』恰 1 見",
    u"按人數計算比例": u"『若有好惡當相參分』恰 1 見，為分配比例原則",
}


def proof(key):
    n = lambda q: _tk.VINAYA.count(_tk.norm(q))
    if key == u"三由旬（古印度路程單位，本書不換算現代距離）":
        return n(u"三由旬") == 13
    if key == u"五六由旬（古印度路程單位）":
        return n(u"五六由旬") == 4
    if key in (u"離衣六夜", u"限定六夜必須回防"):
        return n(u"離衣宿乃至六夜") == 1
    if key == u"半月摩那埵":
        return n(u"應在二部僧中半月行摩那埵") == 1
    if key == u"按人數計算比例":
        return n(u"若有好惡當相參分") == 1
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
    print(u"比率／倍數／單位｜句網 %d・硬候選 %d・入帳 %d・未入帳 %d・歧義 %d・陳舊鍵 %d・實證敗 %d" % (
        len(rows), len(hard), len(matched), len(un), len(amb), len(dead), len(proof_bad)))
    for kind in (u"修辭／法律術語", u"結構序次"):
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
        (u"未入帳倍數", [u"本律中危險十倍於男性。"], True),
        (u"明確換算", [u"本律中六夜＝六天。"], True),
        (u"引文", [u"本律中說：「危險十倍於男性。」"], False),
        (u"圍欄", [u"```", u"本律中危險十倍於男性。", u"```"], False),
        (u"百分比修辭", [u"他把百分之百精力投入修行。"], False),
        (u"法律術語", [u"此案須守比例原則。"], False),
        (u"結構序次", [u"第一日得衣、第二日得衣。"], False),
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
