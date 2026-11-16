# -*- coding: utf-8 -*-
"""第 180 輪・修刀（自犯三類，俱由本輪驗收器逮出）：

壹・引號重疊：`qq()` 本已帶「」，我又在外面包一層，遂成「「**X**」」六處（頁153・頁180・剖析一）。
贰・案例十八之插刀落在一行之**中**：原行「（此從本地戒本之甲部；…，其下復出「若比丘尼知物向僧…」）」
    被我從中途鋸斷，其尾句反掛在新增之按語之後——插入須錨整行，此吾舊戒（文字換文字之器須護三道）之再犯。
叁・硬換行佚失：插刀時以「條文整行」為錨，而該行實有行尾兩空格（Markdown 之斷行），
    錨只配到空格之前，遂把原行的斷標讓給了新入之重制行，自己反與下句併為一段。
    今不靠計數猜，逐支指名（157・158・159・161・162・163 之條文與重制俱 12 支，
    加第七章案例十八之【重制戒文】与其上之括注，共 15 行）補回。

用法：python -X utf8 _work/fix180b.py [--go]
"""
import os as _hp_os
import sys as _hp_sys

_ROOT = _hp_os.path.dirname(_hp_os.path.dirname(_hp_os.path.abspath(__file__)))
_hp_sys.path.insert(0, _ROOT)
import hulan_path as HP
import io
import os
import re
import sys
import hashlib

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
GO = u"--go" in sys.argv
NL = u"\r\n"

raw = io.open(HP.SRC, "rb").read()
txt = raw.decode("utf-8-sig")

# ══ 壹・引號重疊 ══════════════════════════════════════════════
PAT = re.compile(u"「「(\\*\\*[^「」]+?\\*\\*)」」")
hits = PAT.findall(txt)
print(u"【壹・引號重疊】逮 %d 處：%s" % (len(hits), u"／".join(h[:16] for h in hits)))
assert len(hits) == 6, u"重疊之數宜 6，今 %d——先查再改" % len(hits)
txt = PAT.sub(u"「\\1」", txt)
assert u"「「" not in txt and u"」」" not in txt, u"仍有重疊"
L = txt.split(NL)

# ══ 贰・案例十八之斷句復原 ═══════════════════════════════════
i211 = [i for i, s in enumerate(L) if s.startswith(u"> （此從本地戒本之甲部；《四分律》廣律之結戒宣說同作")]
i213 = [i for i, s in enumerate(L) if s.startswith(u"> （初制但云「斷僧物而自入己」")]
print(u"【贰】原行 L%s｜按語行 L%s" % ([str(i + 1) for i in i211], [str(i + 1) for i in i213]))
assert len(i211) == 1 and len(i213) == 1, u"錨不唯一"
i1, i3 = i211[0], i213[0]
assert i3 == i1 + 2, u"兩行之間宜恰隔一行【重制戒文】，今差%%%d" % (i3 - i1)
TAIL = (u"，其下復出「**若比丘尼知物向僧自求入己，尼薩耆波逸提**」"
        u"——尼部之文與此同實而異名，本書第十四章另論。）")
assert L[i3].endswith(TAIL), u"尾句不在按語之末，形制已變，先查再改"
assert not L[i1].endswith(TAIL), u"原行已有尾句，勿重複"
old1, old3 = L[i1], L[i3]
L[i1] = L[i1] + TAIL
L[i3] = L[i3][:len(L[i3]) - len(TAIL)]
print(u"【贰】尾句歸原位｜L%d %d→%d・L%d %d→%d" % (
    i1 + 1, len(old1), len(L[i1]), i3 + 1, len(old3), len(L[i3])))
assert L[i3].endswith(u"不在初制。）"), L[i3][-40:]

# ══ 叁・硬換行補回（逐支指名，不靠計數）═══════════════════════
BRK = u"  "
FIX = []
for n in (157, 158, 159, 161, 162, 163):
    for kind in (u"條文", u"重制戒文"):
        FIX.append((u"> **【第%d條 %s】：**" % (n, kind), n, kind))
FIX.append((u"> **【重制戒文】：** **若比丘知是僧物，自求入己者，尼薩耆波逸提。**", 30, u"案例十八重制"))
FIX.append((u"> （此從本地戒本之甲部；", 30, u"案例十八括注"))
FIX.append((u"> （初制但云「斷僧物而自入己」", 30, u"案例十八按語"))
done = 0
for prefix, _n, lab in FIX:
    got = [i for i, s in enumerate(L) if s.startswith(prefix)]
    assert len(got) == 1, (lab, len(got))
    i = got[0]
    if L[i].endswith(BRK):
        print(u"【叁】%-14s L%-5d 已有斷標，不動" % (lab, i + 1))
        continue
    L[i] = L[i] + BRK
    done += 1
    print(u"【叁】%-14s L%-5d 補斷標" % (lab, i + 1))
print(u"【叁】計補 %d 行（管轄 %d 行）" % (done, len(FIX)))
assert done > 0, u"一行未補＝插刀未落地，須先查"
# 補後之自證：此 Fifteen 行俱以兩空格收
for prefix, _n, lab in FIX:
    i = [k for k, s in enumerate(L) if s.startswith(prefix)][0]
    assert L[i].endswith(BRK), lab

out = NL.join(L)
assert out.count(u"\r") == len(L) - 1 == out.count(u"\n"), u"CRLF 自證失敗"
body = out.encode("utf-8")
if raw.startswith(b"\xef\xbb\xbf"):
    body = b"\xef\xbb\xbf" + body
print(u"【書】%d 行｜%d B｜sha %s" % (len(L), len(body), hashlib.sha256(body).hexdigest()[:12]))
if not GO:
    print(u"（試跑，未寫檔）")
    sys.exit(0)
bk = HP.bakpath(u"r180b")
io.open(bk, "wb").write(raw)
io.open(HP.SRC, "wb").write(body)
assert io.open(HP.SRC, "rb").read() == body, u"回讀不合"
print(u"已寫入；備檔 %s" % os.path.basename(bk))
