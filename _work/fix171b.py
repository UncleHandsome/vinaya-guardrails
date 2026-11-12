# -*- coding: utf-8 -*-
"""第 171 輪補：現代著作登記之抽取改以「人名錨」與「書名錨」分取——
舊版以泛式抓括號前之中文，遂把「防錯」「國心理學家羅伊·鮑邁斯特」一類上下文當成人名。
今人名取「X·Y（Latin）」之定形，書名取《…（Latin）》或「…（Latin）」之定形。
用法：python -X utf8 _work/fix171b.py [--go]
"""
import io
import os
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GO = u"--go" in sys.argv
GA = os.path.join(ROOT, u"_work", u"gen_appendix.py")
g = io.open(GA, encoding="utf-8").read()

A = g[g.index(u"MODERN = ["):g.index(u'    out = [u"## 附·本書所稱現代著作之登記"')]
NEW = u'''# 每條：(原文名, 人名之錨, 書名之鰨)。人名取「X·Y（Latin）」之定形，
# 不取括號前之任意中文——泛式會把「美國心理學家」一類上下文吞入人名（第 171 輪首版之病）。
MODERN = [
    (u"Nudge", u"理查·塞勒（Richard Thaler）", u"《助推（Nudge）》", u"理查·塞勒・卡斯·桑斯坦"),
    (u"Fogg Behavior Model", u"BJ·福格（BJ Fogg）", u"福格行為模型（Fogg Behavior Model）", u"BJ·福格"),
    (u"Atomic Habits", None, None, u"詹姆斯·克利爾"),
    (u"Ego Depletion", u"羅伊·鮑邁斯特（Roy Baumeister）", u"「自我耗損理論（Ego Depletion）」", u"羅伊·鮑邁斯特"),
    (u"The Buddhist Monastic Code", u"坦尼沙羅尊者（Thanissaro Bhikkhu）",
     u"《佛教僧伽法典》（The Buddhist Monastic Code）", u"坦尼沙羅尊者"),
]


def modern_section():
    ap = next(i for i, s in enumerate(BKL) if s.startswith(u"# 附錄"))
    body = BKL[:ap]

    def chap_of(i):
        for k in range(i, -1, -1):
            mm = re.match(u"^# 第([一二三四五六七八九十]+)章", body[k])
            if mm:
                return mm.group(1)
        return u"？"

    rows = []
    for key, person, title, who in MODERN:
        # 人名與書名之錨俱須於書中實見（不見即紅，不靜默略過）
        if person is not None:
            assert any(person in s for s in body), u"人名錨查無：%s" % person
        if title is not None:
            hit = [i for i, s in enumerate(body) if title in s]
            assert hit, u"書名錨查無：%s" % title
            what = re.search(u"[《「]?([^》」《「（]{2,16})（", title).group(1)
            loc = chap_of(hit[0])
        else:
            # 《原子習慣》唯見於對照圖之【作者：著作】式
            hit = [i for i, s in enumerate(body) if key in s]
            assert hit, u"原文名查無：%s" % key
            what = None
            for i in hit:
                for a, b in re.findall(u"【([^】：]{2,14})：([^】]{2,14})】", body[i]):
                    if a == who:
                        what = b
                        break
                if what:
                    break
            assert what, u"圖中查無【%s：…】" % who
            loc = chap_of(hit[0])
        rows.append((who, what, key, u"第%s章" % loc))
'''
g2 = g.replace(A, NEW)
assert g2 != g
print(u"【產生器】modern_section 改人名錨＋書名錨分取，錨查無即 assert（不靜默略過）")
if GO:
    io.open(GA, "w", encoding="utf-8", newline=u"").write(g2)
    print(u"已寫入")