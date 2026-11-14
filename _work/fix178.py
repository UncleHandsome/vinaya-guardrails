# -*- coding: utf-8 -*-
"""第 178 輪補：①第一線補捨墮30（已入）②「列而不講」三處補剖析
③兜羅紵之注歸真（律釋乃樹華蒲臺之絮，非蠶絲）。
用法：python -X utf8 _work/fix178.py [--go]
"""
import os as _hp_os, sys as _hp_sys; _hp_sys.path.insert(0, _hp_os.path.dirname(_hp_os.path.dirname(_hp_os.path.abspath(__file__)))); import hulan_path as HP  # hulan-path
import io
import os
import sys
import hashlib

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = _hp_os.path.dirname(_hp_os.path.dirname(_hp_os.path.abspath(__file__)))
GO = u"--go" in sys.argv
NL = u"\r\n"
raw = io.open(HP.SRC, "rb").read()
L = raw.decode("utf-8-sig").split(NL)

# ── ③ 兜羅紵之條文歸逐字（注移入剖析） ────────────────────────────
A = u"> **【第85條 條文】：** 若比丘，作兜羅紵（絲綿）繩床木床大小褥成者，波逸提。"
B = u"> **【第85條 條文】：** 若比丘，作兜羅紵繩床、木床、大小褥成者，波逸提。"
hit = [i for i, s in enumerate(L) if s.startswith(A)]
assert len(hit) == 1, hit
L[hit[0]] = L[hit[0]].replace(A, B)
print(u"【③兜羅紵條文歸逐字】L%d" % (hit[0] + 1))

# ── ② 第九章案例六：補第85條之剖析（置於剖析首項之前） ──────────────
i = next(k for k, s in enumerate(L) if s.startswith(u"  1. **第47條與第59條的歸位：**"))
NEW85 = (u"  1. **兜羅紵之禁：不只是尺寸，更是材質與傷生（第85條）：** "
         u"律自釋其名——「**兜羅者，白楊樹華、楊柳華、蒲臺也**」，是樹絮草絨，**非蠶絲**；"
         u"以之填褥，取其輕軟。居士之譏嫌有二：一曰「**無有慈心，斷眾生命**」（採絮傷生），"
         u"二曰「**如似國王，亦如大臣**」（受用逾分）。犯者為六群比丘。"
         u"故此條與第84、87～89之尺寸管制**不同科**：彼鎖其量，此禁其質——"
         u"**一件臥具可以合於尺寸，而仍不合於慈心與少欲**。")
L[i:i] = [NEW85]
# 原三項順移
for k in range(i + 1, i + 5):
    for a, b in ((u"  1. **第47條", u"  2. **第47條"),
                 (u"  2. **信眾的破產", u"  3. **信眾的破產"),
                 (u"  3. **尺寸的法治化", u"  4. **尺寸的法治化")):
        if L[k].startswith(a):
            L[k] = b + L[k][len(a):]
print(u"【②第九章案例六補第85條剖析】L%d，原三項順移" % (i + 1))

# ── ② 第十六章案例六：補第102、106條之剖析（附於末項之後） ───────────
j = next(k for k, s in enumerate(L) if s.startswith(u"3. **阻絕「緊急狀態的無限期延展」（第108～110條）：**"))
NEW102 = (u"4. **浴衣之量與他衣之主（第102、106條）：** 此二條舊列於框而未及剖，今補。"
          u"**第102條**浴衣「長佛六磔手、廣二磔手半，若過者波逸提」——與第87～89之坐具、覆瘡衣、雨衣同科，"
          u"皆是**以尺寸鎖死物質攀比**：浴衣本為遮身，一逾其量便成莊嚴之具。"
          u"**第106條**「不問主便著他衣」，守的是**所有權之界**：僧中衣物多有互借，"
          u"「不問而著」看似小事，實是把「共有」偷換為「我可任意取用」——"
          u"與比丘端第59條（與衣不語主取）同脈，一防借者擅用，一防施者反悔，兩面俱護。")
L[j + 1:j + 1] = [NEW102]
print(u"【②第十六章案例六補第102、106條剖析】L%d" % (j + 2))

out = NL.join(L)
assert out.count(u"\r") == len(L) - 1 == out.count(u"\n")
assert u"（絲綿）" not in out
body = out.encode("utf-8")
if raw.startswith(b"\xef\xbb\xbf"):
    body = b"\xef\xbb\xbf" + body
print(u"【書】%d 行｜%d B｜sha %s" % (len(L), len(body), hashlib.sha256(body).hexdigest()[:12]))
if GO:
    bk = HP.bakpath(u"r178c")
    io.open(bk, "wb").write(raw)
    io.open(HP.SRC, "wb").write(body)
    assert io.open(HP.SRC, "rb").read() == body
    print(u"已寫入；備檔 %s" % os.path.basename(bk))