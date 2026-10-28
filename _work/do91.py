# -*- coding: utf-8 -*-
"""第 91 輪：第十一章拆為第十一章（上）＋第十二章（下），舊十二～二十章順移為十三～二十一。
   序：①舊十二～二十章先順移（＋1）②舊十一章整章換出、新兩章入 ③目錄章行、宣稱、十線指針。
用法：python -X utf8 _work/do91.py [--go]
"""
import io
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import hulan_path as HP

GO = u"--go" in sys.argv
NL = u"\r\n"
BOOK = HP.SRC
raw0 = io.open(BOOK, encoding="utf-8", newline=u"").read()
raw = raw0
LOG = []


def rep(tag, old, new, n=1):
    global raw
    c = raw.count(old)
    assert c == n, u"%s：命中 %d（期 %d）" % (tag, c, n)
    raw = raw.replace(old, new)
    LOG.append((tag, c))


# ── ① 舊十二～二十章 → 十三～二十一（降冪，免連環）──────────────────
CN = {12: u"十二", 13: u"十三", 14: u"十四", 15: u"十五", 16: u"十六",
      17: u"十七", 18: u"十八", 19: u"十九", 20: u"二十", 21: u"二十一"}
for n in range(20, 11, -1):
    old = u"第%s章" % CN[n]
    new = u"第%s章" % CN[n + 1]
    c = raw.count(old)
    assert c > 0, u"章號 %s 未見" % old
    raw = raw.replace(old, new)
    LOG.append((u"順移 %s→%s" % (old, new), c))
# 範圍語（先於個別章號已無 '第X章' 形，故獨立處理）
rep(u"範圍語", u"第十二至十五章", u"第十三至十六章", 2)
rep(u"部別括註", u"【第五部（第十九、二十章）】", u"【第五部（第二十、二十一章）】")
rep(u"章數·自序", u"五大部、二十章", u"五大部、二十一章")
rep(u"章數·十線", u"二十章將依律藏原本的次序解剖", u"二十一章將依律藏原本的次序解剖")
rep(u"章數·尾聲", u"回顧我們這場跨越二十章的漫長朝聖之旅", u"回顧我們這場跨越二十一章的漫長朝聖之旅")

# ── ② 舊十一章換出，新十一章（上）／十二章（下）入 ──────────────────
body = raw.split(NL)
i11 = next(k for k, l in enumerate(body) if l.startswith(u"# 第十一章"))
i3 = next(k for k, l in enumerate(body) if l.startswith(u"# 【第三部"))
assert i3 > i11
print(u"舊十一章 L%d–L%d（%d 行）" % (i11 + 1, i3, i3 - i11))
new11 = io.open(os.path.join(HP.ROOT, u"_work", u"_ch11new.md"), encoding="utf-8").read().split("\n")
new12 = io.open(os.path.join(HP.ROOT, u"_work", u"_ch12new.md"), encoding="utf-8").read().split("\n")


def trail(lines):
    """文內硬斷行：非空、非標題、非引言、非表列、非圍欄者，行尾補二空格（本書之制）。"""
    out, n = [], 0
    for l in lines:
        s = l.rstrip()
        if not s or s.startswith((u"#", u">", u"|", u"```", u"---")):
            out.append(s)
            continue
        if not s.endswith(u"  "):
            s = s + u"  "
            n += 1
        out.append(s)
    print(u"  行尾補硬斷：%d 行" % n)
    return out


new11, new12 = trail(new11), trail(new12)
ins = new11 + [u"", u"---", u""] + new12 + [u"", u"---", u""]
body = body[:i11] + ins + body[i3:]
raw = NL.join(body)
print(u"新十一章 %d 行＋新十二章 %d 行" % (len(new11), len(new12)))

# ── ③ 目錄：舊十一章之節／樞紐／案例列整塊換為兩行章題 ──────────────
t = raw.split(NL)
a = next(k for k, l in enumerate(t) if l.startswith(u"* **第十一章 犍度精要——"))
b = next(k for k in range(a + 1, len(t)) if t[k].startswith(u"### **【第三部"))
old_block = NL.join(t[a:b])
assert u"案例二十八" in old_block and u"第二樞紐" in old_block, u"目錄塊判別失敗"
new_block = (u"* **第十一章 犍度精要（上）——憲章、議事與准入風控：誰說了算、誰能進來**" + NL +
             u"* **第十二章 犍度精要（下）——共有信託、醫療倫理與人道避險：公產怎麼分、肉體如何護**")
raw = raw.replace(old_block, new_block, 1)
LOG.append((u"目錄塊換", b - a))

# ── ④ 宣稱數與十線指針 ────────────────────────────────────────
rep(u"案例數·十線", u"全書一百一十五則案例中最可通貫的一部分", u"全書一百二十五則案例中最可通貫的一部分")
rep(u"案例數·節讀",
    u"案例最密之處是第十一章（二十八案）、第七章（十八案）、第九章（十三案）、第八章（十二案），四章合計七十一案，於全書一百一十五則案例中已過其半",
    u"案例最密之處是第十二章（十八案）、第七章（十八案）、第十一章（二十案）、第九章（十三案），四章合計六十九案，於全書一百二十五則案例中已過其半")
MAP = [(u"第十一章案例二十三", u"第十二章案例十"),
       (u"第十一章案例二十六", u"第十二章案例十三"),
       (u"第十一章案例二十七", u"第十二章案例十四"),
       (u"第十一章案例二十一", u"第十二章案例八"),
       (u"第十一章案例十三", u"第十一章案例十五"),
       (u"第十一章案例十四", u"第十一章案例十六"),
       (u"第十一章案例十二", u"第十一章案例十四")]
for o, nw in MAP:
    c = raw.count(o)
    assert c >= 1, u"指針 %s 未見" % o
    raw = raw.replace(o, nw)
    LOG.append((u"指針 %s→%s" % (o, nw), c))

print(u"── 帳 ──")
for tag, c in LOG:
    print(u"  %-30s %d" % (tag, c))
L0, L1 = raw0.split(NL), raw.split(NL)
print(u"行數 %d → %d（%+d）｜B %d → %d" % (len(L0), len(L1), len(L1) - len(L0),
                                      len(raw0.encode()), len(raw.encode())))
if not GO:
    print(u"（乾跑：未寫檔）")
    sys.exit(0)
bk = HP.bakpath(u"91")
io.open(bk, "wb").write(raw0.encode("utf-8"))
io.open(BOOK, "wb").write(raw.encode("utf-8"))
chk = io.open(BOOK, "rb").read().decode("utf-8")
assert chk == raw, u"回讀不等！備份 %s" % bk
print(u"已入冊｜備份 %s｜回讀全等" % os.path.relpath(bk, HP.ROOT))
