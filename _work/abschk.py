# -*- coding: utf-8 -*-
"""abschk.py —— 絕對量詞範圍尺（abschk）。

硬域：律制／篇聚／程序句中帶有全稱或絕對語者。引文、圍欄、標題表格、明示自限與修辭先豁免。
所有硬候選須入帳；未入帳、帳鍵陳舊或管轄為 0 皆退 1。
用法：python -X utf8 _work/abschk.py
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
import _tk

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
NL = chr(13) + chr(10)
SENT = re.compile(u"[^。；！？]+[。；！？]?")
SCOPE = re.compile(
    u"全書|全段|整段|本章|本節|本款|本條|此條|本戒|此戒|本書|書中|"
    u"本律|律中|律文|律藏|戒本|四分律|他部|尼端|比端|僧殘|波羅夷|"
    u"捨墮|單提|波逸提|處分|度人|收徒|摩那埵|五衣|羊毛|初制|重制|"
    u"附錄|本表|右列|下表|語料|犍度|揵度|說戒")
ABS = re.compile(
    u"全書(?:凡|皆|都|不|無|沒有|0)|(?:凡|皆|都|不|無|沒有).{0,8}全書|"
    u"(?:全段|整段)(?:皆|都|不|無|沒有)|"
    u"(?<!這)所有(?!權)|(?<!這)(?<!其)一切(?!去|知見|種智|有部)|一律|"
    u"從不(?!在)|從未|任何|無一|完全不|絲毫未|始終|全部|全數|"
    u"(?<!不)凡(?![一二三四五六七八九十百千0-9]+\\s*(?:見|行|面|種|條|個|項))|每一條|"
    u"一個字都(?:不|沒)|皆(?:不|無|沒有|須|是|為|各)|都(?:無|沒有|不|須|是|為)|"
    u"(?:皆|都)無(?:明文|此|其)|無論.{0,20}都")
SELF = re.compile(
    u"除.{0,30}(?:之外|外)|除非|但.{0,20}除外|就.{0,14}而言|在.{0,14}範圍|"
    u"僅限|只限|不是.{0,12}通例|並非|不是說|無意|不宜理解|不必理解|不止於|不強歸")
RHET = re.compile(
    u"模型|比喻|象徵|意象|修辭|筆法|可以把|不妨|近乎|幾乎|某種|一種|層面|視角|讀法|最|"
    u"雷霆|極刑|神聖|偉大|深邃|震撼|奇蹟|鋼鐵紀律|武器|真空罩|煩惱病毒|靈魂|法眼|"
    u"大醫王|腫瘤|癌細胞|城牆|弓弩|哨兵|底層|作業系統|護欄|保險繩|安全氣囊|"
    u"核心全部|超越時代|完全不具拘束力|流氓訴訟|性惡|罪質|一切懲罰|雷霆極刑")
OPEN = {u"「": u"」", u"『": u"』", u"`": u"`"}
CLOSE = set(OPEN.values())


def mask_quotes(lines):
    out, stack = [], []
    for line in lines:
        chars = []
        for ch in line:
            if stack:
                chars.append(u" ")
                if ch == stack[-1]:
                    stack.pop()
            elif ch in OPEN:
                stack.append(OPEN[ch])
                chars.append(u" ")
            else:
                chars.append(ch)
        out.append(u"".join(chars))
    return out


def sentence_records(lines):
    model = [re.sub(u"^>\\s*", u"", x) if x.startswith(u">") else x for x in lines]
    masked = mask_quotes(model)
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
                out.append((cmap[m.start()], s, vis[m.start():m.end()].strip(), orig))
    return out


CONVENTION = re.compile(
    u"本書凡|書中凡|本表|下表|右列|附錄|全書凡|凡未經覆核|凡引他部|兩式欄|"
    u"凡已識別|凡此間所列|凡以現代名詞|凡律自釋|凡例|全數備於|全數具列|列盡|盡列|"
    u"凡他部之文|凡本書剖析一案|凡一案之第一因|凡引三師之說|全書無一例|凡案例俱在|"
    u"整部《四分律》之比丘戒本|戒文一律取|凡本書點名之現代學者")
NARR = re.compile(
    u"獻給|深願|建議通讀|導讀提醒|初讀者|全書的路標|全書所探討|全書所對治|"
    u"每一條規則的邊界|每一條都是正當|每一條都發生|把每個人的名字|從不掩飾|"
    u"任何組織|主角皆是|施主給多少|凡有客僧|凡夫|所有人對於|向所有人|"
    u"不給危險|絕不慣著|絕不向|律藏從不把|從來不相信|一切糾纏|任何小習慣|"
    u"任何可能|全部畫卷|全部奧祕|一套「空間規避|psychological|心理")
EXEMPT_META = re.compile(u"義撮|義引|大意|義譯|括旨|非逐字|本書今譯|本書所設|本書讀作|本書稱")


def scan(lines):
    rows = []
    for ln, sent, vis, para in sentence_records(lines):
        if re.match(u"^(?:\\*\\s*)?(?:【?第[一二三四五六七八九十百0-9]+章|【?第[0-9]+條|【第[0-9]+條 條文】|案例[一二三四五六七八九十百0-9]+：|[一二三四五六七八九十]+、\\s*全書)", sent):
            continue
        if re.search(u"【第[0-9]+條 條文】", sent):
            continue
        sm, dm = list(ABS.finditer(vis)), list(SCOPE.finditer(vis))
        if not sm or not dm:
            continue
        near = any(0 <= max(a.start(), b.start()) - min(a.end(), b.end()) <= 60
                   for a in sm for b in dm)
        if not near:
            continue
        if SELF.search(vis):
            kind = u"明示自限"
        elif RHET.search(vis) or NARR.search(vis) or EXEMPT_META.search(vis):
            kind = u"修辭／敘事"
        elif CONVENTION.search(vis):
            kind = u"書內形制"
        else:
            kind = u"硬候選"
        rows.append((ln, kind, sent, vis))
    return rows


LEDGER = {
    u"從不說他們是試探者": u"四分律全庫『試探』0 見；negchk 丙帳同形",
    u"四波羅夷的戒文與釋文中": u"四波羅夷段 14,401 字內『懺悔／復位／原諒』各 0 見",
    u"比丘犯僧殘者，無論有無隱匿": u"不覆藏與覆藏二式皆入六夜摩那埵；尼端另有半月制",
    u"至第八日黎明": u"第26條『七日中所得藥盡』並接『此尼薩耆當捨與僧』",
    u"本律於此二者皆無明文": u"四分律『去一卵／七日試看』各 0 見；negchk 甲帳",
    u"二十一組門檻": u"收徒窗內不應／應授人大戒各 21 組，末註『五五為句』",
    u"每一條下皆繫一句": u"八不可違法窗內閉句恰 8 見，與八條同數",
}


def proof(key):
    V = _tk.VINAYA
    n = lambda s: V.count(_tk.norm(s))
    if key == u"從不說他們是試探者":
        return n(u"試探") == 0
    if key == u"四波羅夷的戒文與釋文中":
        a = V.find(_tk.norm(u"四波羅夷法"))
        b = V.find(_tk.norm(u"十三僧殘法"), a)
        return 0 < a < b and all(V[a:b].count(_tk.norm(q)) == 0
                                  for q in (u"懺悔", u"復位", u"原諒"))
    if key == u"比丘犯僧殘者，無論有無隱匿":
        return n(u"六夜摩那埵") > 0 and n(u"不覆藏") > 0 and n(u"應在二部僧中半月行摩那埵") == 1
    if key == u"至第八日黎明":
        return n(u"七日中所得藥盡") == 1 and n(u"此尼薩耆當捨與僧") > 0
    if key == u"本律於此二者皆無明文":
        return n(u"去一卵") == 0 and n(u"七日試看") == 0
    if key == u"二十一組門檻":
        a = V.find(_tk.norm(u"有五法不應授人大戒"))
        b = V.find(_tk.norm(u"若比丘調順無畏堪能語言"), a)
        return (0 < a < b and V[a:b].count(_tk.norm(u"有五法不應授人大戒")) == 21
                and V[a:b].count(_tk.norm(u"有五法應授人大戒")) == 21)
    if key == u"每一條下皆繫一句":
        a = V.find(_tk.norm(u"教授者八不可違法何等八"))
        b = V.find(_tk.norm(u"於說戒時上座當問比丘尼眾遣何人來耶"), a)
        return 0 < a < b and V[a:b].count(_tk.norm(u"此法應尊重恭敬讚歎盡形壽不應違")) == 8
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
    lines = HP.text().split(NL)
    rows, hard, matched, un, amb, dead, proof_bad = evaluate(lines)
    print(u"絕對量詞｜句網 %d・硬候選 %d・入帳 %d・未入帳 %d・歧義 %d・陳舊鍵 %d・實證敗 %d" % (
        len(rows), len(hard), len(matched), len(un), len(amb), len(dead), len(proof_bad)))
    for kind in (u"明示自限", u"修辭／敘事", u"書內形制"):
        print(u"  豁免・%s｜%d" % (kind, sum(r[1] == kind for r in rows)))
    for ln, kind, sent, _vis in rows:
        if kind != u"硬候選":
            print(u"  豁免 L%d｜%s｜%s" % (ln, kind, sent[:150]))
    for r, keys in amb:
        print(u"  ✗ 歧義 L%d｜%s｜%s" % (r[0], keys, r[2][:150]))
    for r in un:
        print(u"  ✗ 未入帳 L%d｜%s" % (r[0], r[2][:220]))
    for k in dead:
        print(u"  ✗ 陳舊鍵｜%s" % k)
    for k in proof_bad:
        print(u"  ✗ 實證敗｜%s｜%s" % (k, LEDGER[k]))
    for r, key in matched:
        print(u"  ✓ 入帳 L%d｜%s｜%s" % (r[0], key, LEDGER[key]))
    if not hard:
        print(u"  ✗ 硬管轄為 0，不得視為綠")
    plants = [
        (u"未入帳", [u"律中所有處分皆須先經三諫。"], True),
        (u"引文", [u"律中說：「所有處分皆須先經三諫。」"], False),
        (u"圍欄", [u"```", u"律中所有處分皆須先經三諫。", u"```"], False),
        (u"明示自限", [u"除僧羯磨外，五衣中任何一件異處宿經一夜即犯捨墮。"], False),
        (u"修辭", [u"在本書模型中，所有譬語都不過是視角。"], False),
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
