# -*- coding: utf-8 -*-
import io, os, re, sys, glob
sys.stdout.reconfigure(encoding="utf-8")
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
files = sorted(glob.glob(os.path.join(ROOT, u"五分律", u"*.txt")))
rx = re.compile(u"卷[第一二三四五六七八九十]+")
for fi, fp in enumerate(files):
    t = io.open(fp, encoding="utf-8", errors="replace").read()
    print(u"###", os.path.basename(fp), len(t))
    for m in rx.finditer(t):
        s = t[m.start():m.start()+40].replace(u"\r", u"").replace(u"\n", u"|")
        print(m.start(), s)
