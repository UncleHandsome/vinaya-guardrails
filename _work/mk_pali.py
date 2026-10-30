# -*- coding: utf-8 -*-
"""把 SuttaCentral 的巴利律（root/pli/ms/vinaya，逐段 JSON）併為六個純文本檔。

口徑：
  一、每個 JSON 之值為一段巴利原文；依檔內次序連綴，段間換行，空段略之。
  二、檔序依律藏次第：比丘戒本・比丘尼戒本・比丘分別・比丘尼分別・犍度・附隨；
      各篇之內以自然序排（np1, np2, …, np10，不以字典序 np1, np10, np2）。
  三、不加任何標記行（語料保持原貌，供 `has()` 逐字比對）。
用法：python -X utf8 _work/mk_pali.py
"""
import io
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "_work", "_sc", "sc_bilara_data", "root", "pli", "ms", "vinaya")
OUT = os.path.join(ROOT, u"巴利律")

SECT = [u"pj", u"ss", u"ay", u"np", u"pc", u"pd", u"sk", u"as"]


def natkey(p):
    """自然序：數字段以整數比，其餘以字串比。"""
    parts = re.split(u"(\\d+)", os.path.basename(p))
    return [int(x) if x.isdigit() else x for x in parts]


def sectkey(p):
    base = os.path.basename(p)
    for i, s in enumerate(SECT):
        if u"-" + s in base:
            return i
    return len(SECT)


def collect(sub):
    d = os.path.join(SRC, sub)
    out = []
    for r, _ds, fs in os.walk(d):
        for f in fs:
            if f.endswith(u".json"):
                out.append(os.path.join(r, f))
    out.sort(key=lambda p: (sectkey(p), natkey(p)))
    return out


def emit(paths):
    buf = []
    for p in paths:
        d = json.load(io.open(p, encoding="utf-8"))
        for k in d:
            t = (d[k] or u"").strip()
            if t:
                buf.append(t)
    return u"\n".join(buf)


def main():
    groups = [
        (u"01-比丘戒本.txt", [os.path.join(SRC, u"pli-tv-bu-pm_root-pli-ms.json")]),
        (u"02-比丘尼戒本.txt", [os.path.join(SRC, u"pli-tv-bi-pm_root-pli-ms.json")]),
        (u"03-比丘分別.txt", collect(u"pli-tv-bu-vb")),
        (u"04-比丘尼分別.txt", collect(u"pli-tv-bi-vb")),
        (u"05-犍度.txt", collect(u"pli-tv-kd")),
        (u"06-附隨.txt", collect(u"pli-tv-pvr")),
    ]
    if not os.path.isdir(OUT):
        os.makedirs(OUT)
    total = 0
    for name, paths in groups:
        txt = emit(paths)
        io.open(os.path.join(OUT, name), "w", encoding="utf-8", newline=u"").write(txt)
        total += len(txt)
        print(u"出 %s：%d 檔・%d 字" % (name, len(paths), len(txt)))
    print(u"合計 %d 字" % total)


if __name__ == u"__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
