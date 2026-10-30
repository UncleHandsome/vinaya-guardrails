# -*- coding: utf-8 -*-
import io, os, sys, glob
sys.stdout.reconfigure(encoding="utf-8")
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
files = sorted(glob.glob(os.path.join(ROOT, u"五分律", u"*.txt")))
fi = int(sys.argv[1])
a = int(sys.argv[2]); b = int(sys.argv[3])
fp = files[fi]
t = io.open(fp, encoding="utf-8", errors="replace").read()
print(os.path.basename(fp), len(t))
print(t[a:b].replace(u"\r", u"").replace(u"\n", u"|"))
