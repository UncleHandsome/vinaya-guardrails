# -*- coding: utf-8 -*-
"""修訂抽取器（取證用）：word/document.xml → 三段對照。

產出三口徑，皆一行一段：
  rej   ＝拒絕所有修訂（w:ins 內之文不取、w:delText 取回）＝docx 自己的底稿
  acc   ＝接受所有修訂（取 w:ins、棄 w:delText）
  mark  ＝行內標記：插入以 〔+…+〕、刪除以 〔-…-〕，保留原序——判「改在哪一處」用此
標題依 pStyle 還原 #，列表依 numPr 還原『* 』。
用法：python -X utf8 _work/_docxrev.py <xml> <rej|acc|mark> <out.txt>
"""
import io
import re
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
HEAD = {u"Title": 1, u"Heading1": 1, u"Heading2": 2, u"Heading3": 3,
        u"Heading4": 4, u"Heading5": 5, u"Heading6": 6}
RUN_T = re.compile(r"<w:t(?:\s[^>]*)?>(.*?)</w:t>|<w:delText(?:\s[^>]*)?>(.*?)</w:delText>", re.S)
PART = re.compile(r"<w:(ins|del)\b[^>]*>(.*?)</w:\1>"
                  r"|<w:t(?:\s[^>]*)?>(.*?)</w:t>"
                  r"|<w:delText(?:\s[^>]*)?>(.*?)</w:delText>", re.S)


def unesc(s):
    return (s or u"").replace(u"&amp;", u"&").replace(u"&lt;", u"<").replace(u"&gt;", u">").replace(u"&quot;", u'"')


def para_parts(p):
    """回 [((kind, text), ...)]，kind ∈ keep/ins/del，依文檔序。"""
    out = []
    for m in PART.finditer(p):
        tag, inner, t, dt = m.group(1), m.group(2), m.group(3), m.group(4)
        if t is not None:
            out.append((u"keep", unesc(t)))
            continue
        if dt is not None:
            out.append((u"del", unesc(dt)))
            continue
        for m2 in RUN_T.finditer(inner or u""):
            a, b = m2.group(1), m2.group(2)
            out.append((u"del" if b is not None else u"ins", unesc(b if b is not None else a)))
    return out


def render(parts, mode):
    if mode == u"acc":
        return u"".join(x for k, x in parts if k != u"del")
    if mode == u"rej":
        return u"".join(x for k, x in parts if k != u"ins")
    buf, prev = [], None
    for k, x in parts:
        if not x:
            continue
        if k == u"ins":
            buf.append(u"〔+" + x + u"+〕")
        elif k == u"del":
            buf.append(u"〔-" + x + u"-〕")
        else:
            buf.append(x)
        prev = k
    return u"".join(buf)


def main():
    xml, mode, out = sys.argv[1], sys.argv[2], sys.argv[3]
    t = io.open(xml, encoding="utf-8").read()
    paras = re.findall(r"<w:p[ >].*?</w:p>", t, re.S)
    lines, nedit = [], 0
    for p in paras:
        sty = re.search(r'<w:pStyle w:val="([^"]+)"', p)
        lvl = HEAD.get(sty.group(1) if sty else u"", 0)
        num = re.search(r"<w:numPr>", p)
        parts = para_parts(p)
        txt = render(parts, mode).strip()
        if any(k != u"keep" for k, _x in parts):
            nedit += 1
        if not txt:
            continue
        pre = (u"#" * lvl + u" ") if lvl else (u"* " if num else u"")
        lines.append(pre + txt)
    io.open(out, "w", encoding="utf-8", newline="\n").write(u"\n".join(lines) + u"\n")
    print(u"%s｜%s｜段 %d・字 %d・含修訂之段 %d" % (
        xml.split("/")[-1], mode, len(lines), sum(len(x) for x in lines), nedit))


if __name__ == u"__main__":
    main()
