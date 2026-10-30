# -*- coding: utf-8 -*-
"""把 CBETA TEI-XML（T23n1435 十誦律）轉為純文本語料，供 `_work/ship.py` 使用。

口徑：
  一、正文取 <lem>（<app> 之校定讀法），棄 <rdg>（異讀）。
  二、<note>（校注）整棵略去——其為校勘記，非律文。
  三、<g ref="#…">…</g> 之字面即該字（CBETA 已置字於內），照錄。
  四、<pb>、<lb>、<anchor>、<cb:juan fun="close"> 無文可錄，略之；<cb:juan fun="open"> 為卷界。
  五、每卷之前加一行「十誦律卷第X」，以存卷次（原 XML 之卷界僅有 n= 屬性）。
用法：python -X utf8 _work/mk_ship.py [xml]（預設 _work/_ship/T23n1435.xml）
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


def main():
    src = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "_work", "_ship", "T23n1435.xml")
    body = ET.parse(src).getroot().find(".//t:text/t:body", NS)
    scan(body)
    if cur:
        vols.append((cur, u"".join(buf)))
    outdir = os.path.join(ROOT, u"十誦律")
    if not os.path.isdir(outdir):
        os.makedirs(outdir)
    groups = [(1, 10), (11, 20), (21, 30), (31, 40), (41, 50), (51, 61)]
    total = 0
    for a, b in groups:
        parts = []
        for n, txt in vols:
            if a <= n <= b:
                parts.append(u"十誦律卷%s\n\n%s\n" % (cn(n), txt.strip()))
                total += len(txt.strip())
        name = u"%02d-%02d原文.txt" % (a, b)
        io.open(os.path.join(outdir, name), "w", encoding="utf-8", newline=u"").write(u"\n".join(parts))
        print(u"出 %s：%d 卷・%d 字" % (
            name, sum(1 for n, _ in vols if a <= n <= b), sum(len(t) for n, t in vols if a <= n <= b)))
    print(u"卷數 %d（首 %s・末 %s）｜正文合計 %d 字" % (
        len(vols), vols[0][0] if vols else u"無", vols[-1][0] if vols else u"無", total))


if __name__ == u"__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
