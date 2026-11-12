# -*- coding: utf-8 -*-
"""第 170 輪補：①校註獨立成段（hlannot 段長）②偷蘭遮按入 negchk 丙帳
③小節三之條號須帶篇名（第十章主篇為提舍尼，無「眾學」則號歸錯篇，附錄遂成『－』）。
用法：python -X utf8 _work/fix170b.py [--go]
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

# ① 校註前補空行，使自成一段
i = next(k for k, s in enumerate(L) if s.startswith(u"   **校註：第27條之歸屬須辨。**"))
assert L[i - 1].strip() != u"", u"其上已有空行"
L[i:i] = [u""]
print(u"【①段長】L%d 前補空行，校註獨立成段" % (i + 1))

# ③ 小節三之條號帶篇名
A = u"#### 3. 衛生與敬畏自然：慈護細小有情（第49、50、51條）"
B = u"#### 3. 衛生與敬畏自然：慈護細小有情（眾學法第49、50、51條）"
hit = [k for k, s in enumerate(L) if s == A]
assert len(hit) == 1, hit
L[hit[0]] = B
print(u"【③篇名】L%d 條號前補「眾學法」（第十章主篇為提舍尼，不帶篇名則號歸錯篇）" % (hit[0] + 1))

out = NL.join(L)
assert out.count(u"\r") == len(L) - 1 == out.count(u"\n")
body = out.encode("utf-8")
if raw.startswith(b"\xef\xbb\xbf"):
    body = b"\xef\xbb\xbf" + body
print(u"【書】%d 行｜%d B｜sha %s" % (len(L), len(body), hashlib.sha256(body).hexdigest()[:12]))

# ② negchk 丙帳
Q = os.path.join(ROOT, u"_work", u"negchk.py")
t = io.open(Q, encoding="utf-8").read()
ANCH = u'    (u"律於尼端不出其文", u"有",'
assert t.count(ANCH) == 1
NEW = (u'    (u"非謂律無此罪", u"有", [u"偷蘭遮"],\n'
       u'     u"170 量：偷蘭遮通部實見，此按乃辨其「不在五重之數」非「律無其罪」——'
       u'五重依戒本篇目而畫，偷蘭遮非獨立篇目，故不佔一重"),\n')
t2 = t.replace(ANCH, NEW + ANCH)
print(u"【②尺】negchk 丙增帳：偷蘭遮按（有式，記其正面證據）")

if GO:
    bk = HP.bakpath(u"r170b")
    io.open(bk, "wb").write(raw)
    io.open(HP.SRC, "wb").write(body)
    assert io.open(HP.SRC, "rb").read() == body
    io.open(Q, "w", encoding="utf-8", newline=u"").write(t2)
    print(u"已寫入；備檔 %s" % os.path.basename(bk))