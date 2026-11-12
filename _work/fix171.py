# -*- coding: utf-8 -*-
"""第 171 輪：附錄增「本書所稱現代著作之登記」（前報第 6 事：全書無參考書目）。
凡例既約「不引研究、不報數據」，故本表但識所出以備檢索，非引其數據為證；
版本年份出版社未在本地覆核，故不標——不標者非漏，乃不以未查之目冒充已查。
表之作者與書名俱自正文實算（羅馬轉寫為錨），不手打名單。
用法：python -X utf8 _work/fix171.py [--go]
"""
import io
import os
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GO = u"--go" in sys.argv
GA = os.path.join(ROOT, u"_work", u"gen_appendix.py")
g = io.open(GA, encoding="utf-8").read()

ANCH = u'md += hlregister.section(HP.SRC)'
assert g.count(ANCH) == 1
FN = u'''# ── 附・本書所稱現代著作之登記（第 171 輪：前報指全書無參考書目）──────────
# 錨取羅馬轉寫（穩定），中文稱與作者自該行取出；唯《原子習慣》只見於對照圖，
# 故另認圖中之【作者：著作】式。版本年份出版社本地未覆核，不標（凡例：未查不掛）。
MODERN = [u"Nudge", u"Fogg Behavior Model", u"Atomic Habits",
          u"Ego Depletion", u"The Buddhist Monastic Code"]


def modern_section():
    ap = next(i for i, s in enumerate(BKL) if s.startswith(u"# 附錄"))
    ch, rows = None, []
    zh = {}
    for i, s in enumerate(BKL[:ap]):
        m = re.match(u"^# 第([一二三四五六七八九十]+)章", s)
        if m:
            ch = m.group(1)
        for a, b in re.findall(u"【([^】：]{2,14})：([^】]{2,14})】", s):
            zh[b] = (a, ch, i + 1)
    for key in MODERN:
        hit = [(i, s) for i, s in enumerate(BKL[:ap]) if key in s and u"【" not in s]
        who = what = None
        loc = None
        for i, s in hit:
            m = re.search(u"《([^》（]{2,16})（" + re.escape(key) + u"）》", s)
            if m:
                what = m.group(1)
            m2 = re.search(u"([\\u4e00-\\u9fff·]{2,12})（" + re.escape(key) + u"）", s)
            if m2 and what is None:
                what = m2.group(1)
            m3 = re.search(u"([\\u4e00-\\u9fff·]{2,12})（[A-Z][A-Za-z .]+）", s)
            if m3:
                who = m3.group(1)
            c = None
            for k in range(i, -1, -1):
                mm = re.match(u"^# 第([一二三四五六七八九十]+)章", BKL[k])
                if mm:
                    c = mm.group(1)
                    break
            loc = (c, i + 1)
            if what:
                break
        if what is None and key == u"Atomic Habits":
            for t, (a, c, ln) in zh.items():
                if u"習慣" in t:
                    who, what, loc = a, t, (c, ln)
                    break
        if what is None:
            what = key
        rows.append((who or u"—", what, key, u"第%s章" % (loc[0] if loc else u"？")))
    out = [u"## 附·本書所稱現代著作之登記", u"",
           u"本節自正文實算：凡本書點名之現代學者與其著作、理論，登其作者、中文稱、原文名與見於何章，"
           u"以備檢索。**凡例既約「不引研究、不報數據」，此表但識所出，非引其數據為證**；"
           u"諸書之版本、年份與出版社未在本地覆核，故不標——不標者非漏，乃不以未查之目冒充已查。"
           u"書中凡涉此諸說者，一律以假說待之，其可取與否在能否指出一樁罪的作案條件。", u"",
           u"| 學者 | 中文稱 | 原文名 | 見於 |", u"| --- | --- | --- | --- |"]
    out += [u"| %s | %s | %s | %s |" % r for r in rows]
    out.append(u"")
    print(u"現代著作登記｜自正文實算 %d 條" % len(rows))
    assert len(rows) == len(MODERN), u"現代著作登記條數不符"
    return out


md += modern_section()
'''
g2 = g.replace(ANCH, FN + ANCH)
print(u"【產生器】gen_appendix 增 modern_section()：現代著作之登記，自正文實算")
if GO:
    io.open(GA, "w", encoding="utf-8", newline=u"").write(g2)
    print(u"已寫入")