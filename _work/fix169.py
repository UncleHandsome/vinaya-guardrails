# -*- coding: utf-8 -*-
"""第 169 輪：【化地部鏡像】索引自正文實算（外路報告 B1）。
舊表乃第十一線時代之手抄十列，其後新增之鏡皆不入表——正文 23 面而索引只 10，漏 56%。
今掃描全書標记，逐面計其章案與卷次；舊有之「兩典之差」按題名承接（不另立手抄名單），
新面之差取其本文首句（逐字取自書，非新撰）。並更新導言與「此十題」之數。
用法：python -X utf8 _work/fix169.py [--go]
"""
import io
import os
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GO = u"--go" in sys.argv
GA = os.path.join(ROOT, u"_work", u"gen_appendix.py")
g = io.open(GA, encoding="utf-8").read()

ANCH = u'md += DUIJIAN.split(u"\\n") + [u""]'
assert g.count(ANCH) == 1, g.count(ANCH)

FN = u'''def mirror_index():
    """【化地部鏡像】之索引，自正文實算（第 169 輪）。
       病源：此表原為第十一線時代之手抄十列，其後諸章新立之鏡皆不入表，
       正文 23 面而索引只 10——宣稱「收成一張索引」而漏其半。
       今逐面掃標記，章案由所在標題實算，卷次取該面本文之「卷第N」；
       舊有之「兩典之差」按題名自舊表承接（題名不在書中者即棄，不留幽靈），
       新面之差取其本文首句（逐字取自書，不新撰）。"""
    old = {}
    for _s in DUIJIAN.split(u"\\n"):
        _c = [x.strip() for x in _s.strip().strip(u"|").split(u"|")]
        if len(_c) == 3 and u"·" in _c[1] and not _c[1].startswith(u"《五分律》卷次"):
            old[_c[1].split(u"·")[-1]] = _c[2]
    ch = sec = case = None
    out = []
    for _s in BKL:
        _m = re.match(u"^# 第([一二三四五六七八九十]+)章", _s)
        if _m:
            ch, sec, case = _m.group(1), None, None
        _m = re.match(u"^### ([一二三四五六七八九十]+)、", _s)
        if _m:
            sec, case = _m.group(1), None
        _m = re.match(u"^#### (案例[一二三四五六七八九十]+)", _s)
        if _m:
            case = _m.group(1)
        if u"【化地部鏡像·" not in _s or ch is None:
            continue
        t = re.search(u"【化地部鏡像·([^】]+)】", _s).group(1)
        body = _s.split(u"】", 1)[1].strip().strip(u"*").strip()
        mv = re.search(u"卷第[一二三四五六七八九十百]+", body)
        loc = u"第%s章%s" % (ch, case or (u"第%s節" % sec if sec else u""))
        if t in old:
            diff = old[t]
        else:
            diff = re.split(u"[。：]", body)[0].strip()
            if len(diff) > 46:
                diff = diff[:46] + u"…"
        out.append((loc, u"%s·%s" % (mv.group(0) if mv else u"卷次未標", t), diff))
    return out


MI = mirror_index()
_dj = DUIJIAN.split(u"\\n")
_a = next(i for i, s in enumerate(_dj) if s.startswith(u"| 書中位置"))
_b = _a
while _b < len(_dj) and _dj[_b].startswith(u"|"):
    _b += 1
_dj[_a:_b] = ([u"| 書中位置 | 《五分律》 | 兩典之差 |", u"| --- | --- | --- |"]
              + [u"| %s | %s | %s |" % r for r in MI])
DUIJIAN = u"\\n".join(_dj)
DUIJIAN = DUIJIAN.replace(u"下表依書中次序，取差異最清楚者；其餘各章之鏡，各隨文自見。",
                          u"下表依書中次序，盡列書中諸鏡，凡%d面，各標其所在之章案與《五分律》卷次。" % len(MI))
DUIJIAN = DUIJIAN.replace(u"此十題皆取五分與本律可對者而列。",
                          u"此%d題皆取五分與本律可對者而列。" % len(MI))
print(u"化地部鏡像索引｜自正文實算 %d 面（舊表手抄 10 列）" % len(MI))
assert len(MI) >= 20, u"鏡像索引面數異常，疑掃描失效"
'''
g2 = g.replace(ANCH, FN + ANCH)
print(u"【產生器】gen_appendix 增 mirror_index()：索引自正文實算，舊差語按題名承接")
if GO:
    io.open(GA, "w", encoding="utf-8", newline=u"").write(g2)
    print(u"已寫入")