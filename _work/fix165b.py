# -*- coding: utf-8 -*-
"""第 165 輪補：negchk 丁帳之靶隨偽引刪除而失，撤其帳；獨見・卷次二式改由負測常駐。
（器不可因書中今無此宣稱而失其測——M=0 之綠不是綠。）
用法：python -X utf8 _work/fix165b.py [--go]
"""
import io
import os
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GO = u"--go" in sys.argv
P = os.path.join(ROOT, u"_work", u"negchk.py")
s = io.open(P, encoding="utf-8").read()

OLD = u'''LEDGER4 = [(u"唯根有卷三十一有一見", u"根有", u"邪定", u"獨見", u"遠離邪定")]
if NEGTEST:
    LEDGER4 = LEDGER4 + [(u"負測・植錯卷之帳｜唯根有卷三十二有一見", u"根有", u"邪定", u"結", u"遠離邪定")]
'''
NEW = u'''# 第 165 輪：此帳之靶（二十章三學格言之自註）已奉作者明令刪引，帳遂無靶，今撤。
# 獨見與卷次二式改由負測常駐：書中無此宣稱，不等於器可以不測。
LEDGER4 = []
if NEGTEST:
    LEDGER4 = LEDGER4 + [
        (u"負測・植錯卷之帳｜唯根有卷三十二有一見", u"根有", u"邪定", u"結", u"遠離邪定"),
        (u"負測・獨見不合之帳｜唯四分有一見", u"四分", u"波羅夷", u"獨見", u"波羅夷"),
    ]
'''
assert s.count(OLD) == 1, s.count(OLD)
s2 = s.replace(OLD, NEW)

A = u'    caught6 = any(b[1].startswith(u"丁・帳內之卷次不合器查") for b in bad)'
assert s2.count(A) == 1
s2 = s2.replace(A, A + u'\n    caught8 = any(b[1] == u"丁・獨見之宣稱不合" for b in bad)')

B = u'''    print(u"負測・丁卷｜帳植『卷三十二』（器查實在三十一），逮 %s（宜逮）" % (
        u"有" if caught6 else u"未逮"))'''
assert s2.count(B) == 1
s2 = s2.replace(B, B + u'''
    print(u"負測・丁獨見｜帳植『波羅夷唯四分有一見』（四分實多見），逮 %s（宜逮）" % (
        u"有" if caught8 else u"未逮"))''')

C = u"sys.exit(0 if (caught and caught2 and caught3 and caught4 and caught6 and caught7) else 1)"
assert s2.count(C) == 1
s2 = s2.replace(C, u"sys.exit(0 if (caught and caught2 and caught3 and caught4 and caught6 and caught7 and caught8) else 1)")
print(u"【尺】negchk 丁：撤無靶之帳 1 條；負測增獨見一樁（常駐）")

if GO:
    io.open(P, "w", encoding="utf-8", newline=u"").write(s2)
    print(u"已寫入")