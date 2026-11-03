# -*- coding: utf-8 -*-
"""第 148 輪・刀後之治三：L1742 與 L1743 相連成一块（353 字），中間補空行。"""
import io
import os
import sys
import hashlib

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, u"_work"))
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
import hulan_path as HP
CR = chr(13) + chr(10)

raw = io.open(HP.SRC, "rb").read()
SHA = hashlib.sha256(raw).hexdigest()[:12]
book = raw.decode("utf-8-sig").replace(CR, u"\n").split(u"\n")
a = book[1741].startswith(u"律文中的「應如優婆私所說治」")
b = book[1742].lstrip().startswith(u"這與佛教司法的核心基石")
print(u"覆讀｜L1742 %s・L1743 %s｜%d 字/%d 字" % (
    u"✓" if a else u"✗", u"✓" if b else u"✗", len(book[1741]), len(book[1742])))
assert a and b, u"行形不合，停刀"
lines = book[:1742] + [u""] + book[1742:]
print(u"行數｜%d→%d%s" % (len(book), len(lines), u"（乾跑）" if u"--go" not in sys.argv else u""))
if u"--go" in sys.argv:
    out = CR.join(lines).encode("utf-8")
    io.open(HP.bakpath(u"r148c"), "wb").write(raw)
    io.open(HP.SRC, "wb").write(out)
    r = io.open(HP.SRC, "rb").read()
    assert r == out, u"覆讀不合"
    print(u"落刀｜行數 %d・位元組 %d→%d・sha %s→%s" % (
        r.count(CR.encode()) + 1, len(raw), len(r), SHA, hashlib.sha256(r).hexdigest()[:12]))
