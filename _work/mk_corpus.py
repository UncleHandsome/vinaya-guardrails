# -*- coding: utf-8 -*-
"""把 CBETA TEI-XML 轉為純文本語料（十誦律・摩訶僧祇律等），供各語料模組使用。

口徑：
  一、正文取 <lem>（<app> 之校定讀法），棄 <rdg>（異讀）。
  二、<note>（校注）整棵略去——其為校勘記，非律文。
  三、<g ref="#…">…</g> 之字面即該字（CBETA 已置字於內），照錄；<choice> 取 <corr>。
  四、<pb>、<lb>、<anchor>、<cb:juan fun="close"> 無文可錄，略之；<cb:juan fun="open"> 為卷界。
  五、每卷之前加「{題}卷第X」，以存卷次（原 XML 之卷界僅有 n= 屬性）。
用法：
  python -X utf8 _work/mk_corpus.py [--xml PATH] [--out DIR] [--title 題] [--last N] [--prefix 字]
  預設：--xml _work/_ship/T23n1435.xml --out 十誦律 --title 十誦律 --last 61
  --prefix 用於同一資料夾收兩部（如根有律之比丘 50 卷與尼 20 卷）。
"""
import io
import os
import sys
import xml.etree.ElementTree as ET

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NS = {"t": "http://www.tei-c.org/ns/1.0", "cb": "http://www.cbeta.org/ns/1.0"}
T = "{%s}" % NS["t"]
CB = "{%s}" % NS["cb"]
CN = u"零一二三四五六七八九"


def cn(n):
    if n < 10:
        return CN[n]
    if n < 20:
        return u"十" + (CN[n % 10] if n % 10 else u"")
    if n < 100:
        return CN[n // 10] + u"十" + (CN[n % 10] if n % 10 else u"")
    return str(n)


SKIP = {T + "note", T + "back"}
DROP = {T + "pb", T + "lb", T + "anchor", CB + "juan"}
vols = []
cur = 0
buf = []


def scan(el):
    global cur, buf
    if el.tag == CB + "juan":
        if el.get("fun") == "open":
            if cur:
                vols.append((cur, u"".join(buf)))
            cur = int(el.get("n") or 0) or (cur + 1)
            buf = []
        return
    if el.tag in SKIP or el.tag in DROP:
        return
    if el.tag == T + "choice":
        corr = el.find(T + "corr")
        pick = corr if corr is not None else el.find(T + "sic")
        if pick is not None:
            if pick.text:
                buf.append(pick.text)
            for ch in pick:
                scan(ch)
                if ch.tail:
                    buf.append(ch.tail)
        return
    if el.tag == T + "app":
        lem = el.find(T + "lem")
        if lem is not None:
            if lem.text:
                buf.append(lem.text)
            for ch in lem:
                scan(ch)
                if ch.tail:
                    buf.append(ch.tail)
        return
    if el.text:
        buf.append(el.text)
    for ch in el:
        scan(ch)
        if ch.tail:
            buf.append(ch.tail)


def opt(name, default):
    a = sys.argv
    return a[a.index(name) + 1] if name in a else default


def main():
    src = opt(u"--xml", os.path.join(ROOT, "_work", "_ship", "T23n1435.xml"))
    out = opt(u"--out", u"十誦律")
    title = opt(u"--title", u"十誦律")
    last = int(opt(u"--last", u"61"))
    prefix = opt(u"--prefix", u"")
    body = ET.parse(src).getroot().find(".//t:text/t:body", NS)
    scan(body)
    if cur:
        vols.append((cur, u"".join(buf)))
    outdir = os.path.join(ROOT, out)
    if not os.path.isdir(outdir):
        os.makedirs(outdir)
    groups = []
    a = 1
    while a <= last:
        b = min(a + 9, last)
        groups.append((a, b))
        a = b + 1
    total = 0
    for a, b in groups:
        parts = []
        for n, txt in vols:
            if a <= n <= b:
                parts.append(u"%s卷%s\n\n%s\n" % (title, cn(n), txt.strip()))
                total += len(txt.strip())
        name = u"%s%02d-%02d原文.txt" % (prefix, a, b)
        io.open(os.path.join(outdir, name), "w", encoding="utf-8", newline=u"").write(u"\n".join(parts))
        print(u"出 %s：%d 卷・%d 字" % (
            name, sum(1 for n, _ in vols if a <= n <= b), sum(len(t) for n, t in vols if a <= n <= b)))
    print(u"卷數 %d（首 %s・末 %s）｜正文合計 %d 字｜題 %s" % (
        len(vols), vols[0][0] if vols else u"無", vols[-1][0] if vols else u"無", total, title))


if __name__ == u"__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
