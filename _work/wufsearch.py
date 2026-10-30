# -*- coding: utf-8 -*-
import io, os, sys, glob
sys.stdout.reconfigure(encoding="utf-8")
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
files = sorted(glob.glob(os.path.join(ROOT, u"五分律", u"*.txt")))
kw = sys.argv[1]
span = int(sys.argv[2]) if len(sys.argv) > 2 else 80
lim = int(sys.argv[3]) if len(sys.argv) > 3 else 6
n = 0
for fp in files:
    t = io.open(fp, encoding="utf-8", errors="replace").read()
    base = os.path.basename(fp)
    i = 0
    while True:
        j = t.find(kw, i)
        if j < 0:
            break
        n += 1
        if n > lim:
            break
        a = max(0, j - span)
        b = min(len(t), j + len(kw) + span)
        print(u"=== %s @%d ===" % (base, j))
        print(t[a:b].replace(u"\r", u"").replace(u"\n", u"|"))
        print()
        i = j + len(kw)
print(u"total hits(sample) =", n)
