# -*- coding: utf-8 -*-
import io, os, re, sys, glob
sys.stdout.reconfigure(encoding="utf-8")
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
files = sorted(glob.glob(os.path.join(ROOT, u"五分律", u"*.txt")))
rx = re.compile(u"卷[第一二三四五六七八九十]+")
JUANS = []
for fi, fp in enumerate(files):
    t = io.open(fp, encoding="utf-8", errors="replace").read()
    JUANS.append((fi, t, [(m.start(), m.group(0)) for m in rx.finditer(t)]))

def juan_of(fi, pos):
    cur = None
    for off, name in JUANS[fi][2]:
        if off <= pos:
            cur = name
        else:
            break
    return cur

terms = [u"雖是我所制", u"九種得施", u"應與本言治", u"畜生於我法中不生",
         u"僧今皆有此罪", u"若於和尚、阿闍梨", u"右肩擔父",
         u"世間有五大賊", u"自作己像", u"治腰使細"]
for term in terms:
    print(u"###", term)
    for fi, t, _ in JUANS:
        i = t.find(term)
        if i >= 0:
            print(u"  ", os.path.basename(files[fi]), i, juan_of(fi, i),
                  t[i:i+30].replace(u"\r", u"").replace(u"\n", u"|"))
            break
