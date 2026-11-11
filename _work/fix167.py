# -*- coding: utf-8 -*-
"""第 167 輪：①兩章章首矩陣補案例九（外路報告①，161 輪之遺漏）②附錄七滅諍指針認序數（報告⑥）
③立尺：fence_audit 增「矩陣案例戶口」軸——矩陣所列之案例須與該章實有者全等。

報告②（附記表）已於 165 輪治；其頁碼對應 164 輪之舊印面。
報告③④⑤屬結構區（板塊數・章次・篇制），依前裁不擅動，另陳損益。
用法：python -X utf8 _work/fix167.py [--go]
"""
import os as _hp_os, sys as _hp_sys; _hp_sys.path.insert(0, _hp_os.path.dirname(_hp_os.path.dirname(_hp_os.path.abspath(__file__)))); import hulan_path as HP  # hulan-path
import io
import os
import re
import sys
import hashlib

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = _hp_os.path.dirname(_hp_os.path.dirname(_hp_os.path.abspath(__file__)))
GO = u"--go" in sys.argv
NL = u"\r\n"

raw = io.open(HP.SRC, "rb").read()
L = raw.decode("utf-8-sig").split(NL)

# ── 案例九之條號自其標題取，不重打 ────────────────────────────────
def case9(ch):
    a = next(i for i, s in enumerate(L) if s.startswith(u"# 第%s章" % ch))
    z = next(i for i in range(a + 1, len(L)) if L[i].startswith(u"# 第"))
    h = next(i for i in range(a, z) if L[i].startswith(u"#### 案例九"))
    m = re.search(u"（第([0-9、～~]+)條）", L[h])
    assert m, L[h]
    return m.group(1)


N15, N16 = case9(u"十五"), case9(u"十六")
print(u"【法源】案例九條號自標題取：十五章 %s｜十六章 %s" % (N15, N16))

CUTS = [
    # 十五章：板塊四改├─，其續行補│，另立板塊五
    (u"甲一・十五章矩陣補板塊五",
     NL.join([u"└─ 【板塊四：封閉共住心理與互助契約】── 案例七、案例八",
              u"   案七｜第87～89、92、146、173條；案八｜第93～94、111條"]),
     NL.join([u"├─ 【板塊四：封閉共住心理與互助契約】── 案例七、案例八",
              u"│  案七｜第87～89、92、146、173條；案八｜第93～94、111條",
              u"└─ 【板塊五：世俗遊觀與僧相界線】── 案例九",
              u"   案九｜第%s條" % N15])),
    (u"甲二・十五章節題四大→五大",
     u"### 二、 新版四大防護板塊矩陣（身軀、空間與共住）",
     u"### 二、 新版五大防護板塊矩陣（身軀、空間與共住）"),
    (u"甲三・十五章導言四道→五道",
     u"本章重新整合後的條文，清晰構築起四道由內而外、由血肉至空間的立體防線：",
     u"本章重新整合後的條文，清晰構築起五道由內而外、由血肉至空間的立體防線："),
    # 十六章
    (u"乙一・十六章矩陣補防線五",
     NL.join([u"└─ 【防線四：二部僧外部審計與慢心降伏】── 案例七、案例八",
              u"   案七｜第140～142、144、174條；案八｜第145、172、175條"]),
     NL.join([u"├─ 【防線四：二部僧外部審計與慢心降伏】── 案例七、案例八",
              u"│  案七｜第140～142、144、174條；案八｜第145、172、175條",
              u"└─ 【防線五：依止授戒與程序信義】── 案例九",
              u"   案九｜第%s條" % N16])),
    (u"乙二・十六章節題四大→五大",
     u"### 二、 新版四大核心防線矩陣（生計、風控與法治）",
     u"### 二、 新版五大核心防線矩陣（生計、風控與法治）"),
    (u"乙三・十六章導言四大→五大",
     u"本章條文聚焦於組織生命週期的四大戰略維度：",
     u"本章條文聚焦於組織生命週期的五大戰略維度："),
]
txt = NL.join(L)
for tag, a, b in CUTS:
    assert txt.count(a) == 1, (tag, txt.count(a))
    txt = txt.replace(a, b)
    print(u"【%s】成" % tag)
L2 = txt.split(NL)
assert len(L2) == len(L) + 4, (len(L), len(L2))

out = NL.join(L2)
assert out.count(u"\r") == len(L2) - 1 == out.count(u"\n"), u"CRLF 自證失敗"
body = out.encode("utf-8")
if raw.startswith(b"\xef\xbb\xbf"):
    body = b"\xef\xbb\xbf" + body
print(u"【書】%d 行｜%d B｜sha %s" % (len(L2), len(body), hashlib.sha256(body).hexdigest()[:12]))

# ── ② mie_ptr 認序數（案例四題作「七滅諍·第二、第五」，名作「罪處所」，故名匹不中） ──
GA = os.path.join(ROOT, u"_work", u"gen_appendix.py")
g = io.open(GA, encoding="utf-8").read()
A = u'''        if not l.startswith(u"#### ") or nm not in l:
            continue
        if l.startswith(u"#### 案例"):
            return u"第十章" + l[5:].split(u"：")[0].strip()'''
B = u'''        if not l.startswith(u"#### "):
            continue
        # 第 167 輪：案例題或以序數指滅諍（案例四作「憶念毘尼與罪處所…（七滅諍·第二、第五）」，
        # 第五即覓罪相而題中無其名）——徒以名匹則此號漏指，退為概論之節。故並認序數。
        hitname = nm in l
        if not hitname:
            mo = re.search(u"七滅諍·第([一二三四五六七八九十、]+)", l)
            if mo:
                hitname = any(cn2int(x) == 滅諍.index(nm) + 1
                              for x in mo.group(1).split(u"、") if x)
        if not hitname:
            continue
        if l.startswith(u"#### 案例"):
            return u"第十章" + l[5:].split(u"：")[0].strip()'''
assert g.count(A) == 1, g.count(A)
g2 = g.replace(A, B)
print(u"【產生器】mie_ptr 並認「七滅諍·第N」序數（名匹之外第二路）")

# ── ③ fence_audit 增矩陣案例戶口軸 ────────────────────────────────
FA = os.path.join(ROOT, u"_work", u"fence_audit.py")
f = io.open(FA, encoding="utf-8").read()
A2 = u'''blocks, i, cur, chapter = [], 0, None, ""
for ln, s in enumerate(lines, 1):
    if s.startswith("# ") and not s.startswith("##"):
        chapter = s[2:24]'''
B2 = u'''blocks, i, cur, chapter, sect = [], 0, None, "", ""
for ln, s in enumerate(lines, 1):
    if s.startswith("# ") and not s.startswith("##"):
        chapter = s[2:24]
    if s.startswith("### "):
        sect = s[4:].strip()'''
assert f.count(A2) == 1
f2 = f.replace(A2, B2)
A3 = u"            cur = [ln, None, [], chapter]"
assert f2.count(A3) == 1
f2 = f2.replace(A3, u"            cur = [ln, None, [], chapter, sect]")
A4 = u"for k, (_a, _b, body, _chp) in enumerate(blocks, 1):"
assert f2.count(A4) == 1
f2 = f2.replace(A4, u"for k, (_a, _b, body, _chp, _sec) in enumerate(blocks, 1):")

ADD = u'''
# 矩陣之案例戶口（第 167 輪立・外路報告①）：章首矩陣所列之案例，須與該章實有之案例全等。
# 病源：161 輪於十五・十六章各補案例九，兩章章首矩陣忘補，遂成「圖八案・文九案」——
# 舊軸只校條號之缺，不校案例之缺，故三十尺俱綠而圖文脫節。管轄：節題含「矩陣」之圍欄。
CN = u"零一二三四五六七八九"


def _cn2i(s):
    if s == u"十":
        return 10
    if s.startswith(u"十"):
        return 10 + CN.index(s[1])
    if u"十" in s:
        a, b = s.split(u"十", 1)
        return CN.index(a) * 10 + (CN.index(b) if b else 0)
    return CN.index(s)


_chcases, _cur = {}, None
for _l in lines:
    _m = re.match(u"^# 第([一二三四五六七八九十百]+)章", _l)
    if _m:
        _cur = _m.group(1)
        _chcases.setdefault(_cur, set())
    _m = re.match(u"^#### 案例([一二三四五六七八九十百]+)", _l)
    if _m and _cur:
        _chcases[_cur].add(_cn2i(_m.group(1)))
mx_bad, mx_n = [], 0
for k, (_a, _b, body, _chp, _sec) in enumerate(blocks, 1):
    if u"矩陣" not in _sec or not body:
        continue
    _cm = re.match(u"^第([一二三四五六七八九十百]+)章", _chp)
    if not _cm or _cm.group(1) not in _chcases:
        continue
    mx_n += 1
    listed = {_cn2i(x) for x in re.findall(u"案例([一二三四五六七八九十]+)", u"\\n".join(body))}
    real = _chcases[_cm.group(1)]
    if listed != real:
        mx_bad.append((k, _cm.group(1), sorted(real - listed), sorted(listed - real)))
print(u"矩陣案例戶口｜管轄 %d 段（節題含矩陣且有案例之章）｜不合 %d 段" % (mx_n, len(mx_bad)))
for k, c, miss, extra in mx_bad:
    print(u"  ✗ 段%d｜第%s章：圖缺案例 %s／圖多案例 %s" % (k, c, miss, extra))
assert mx_n >= 2, u"矩陣軸管轄 <2，尺啞非綠"
_mx_fake = {_cn2i(x) for x in re.findall(u"案例([一二三四五六七八九十]+)", u"案例一、案例二、案例三")}
print(u"  矩陣之負測｜章實九案而圖列三案，逮 %s（宜逮）"
      % (u"是" if _mx_fake != set(range(1, 10)) else u"否"))
'''
A5 = u'sys.exit(1 if (miss_bad or len(_gap) != 1) else 0)'
assert f2.count(A5) == 1
f2 = f2.replace(A5, ADD + u"\n" + u'sys.exit(1 if (miss_bad or mx_bad or len(_gap) != 1) else 0)')
print(u"【尺】fence_audit 增矩陣案例戶口軸（管轄＝節題含矩陣之圍欄）＋負測")

if GO:
    bk = HP.bakpath(u"r167")
    io.open(bk, "wb").write(raw)
    io.open(HP.SRC, "wb").write(body)
    assert io.open(HP.SRC, "rb").read() == body, u"回讀不合"
    io.open(GA, "w", encoding="utf-8", newline=u"").write(g2)
    io.open(FA, "w", encoding="utf-8", newline=u"").write(f2)
    print(u"已寫入；備檔 %s" % os.path.basename(bk))