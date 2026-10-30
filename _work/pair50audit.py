# -*- coding: utf-8 -*-
"""部派之鏡全審：逐句核語料、逐引文以最近之卷題核卷次（只審五分律鏡與附錄三表）。"""
import io
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BOOKS = [os.path.join(ROOT, u"起心動念：四分律的心智顯微鏡與唯識解剖.txt"),
         os.path.join(ROOT, u"如法推尋：僧伽憲政、法權審理與修復正義.txt")]
WUF = os.path.join(ROOT, u"五分律")
RX_JUAN = re.compile(u"卷(第?[一二三四五六七八九十]+)")
CN = {u"一": 1, u"二": 2, u"三": 3, u"四": 4, u"五": 5, u"六": 6,
      u"七": 7, u"八": 8, u"九": 9, u"十": 10}


def cn2int(s):
    s = s.lstrip(u"第")
    if s == u"十":
        return 10
    if u"十" in s:
        a, b = s.split(u"十")
        return (CN.get(a, 1) if a else 1) * 10 + (CN.get(b, 0) if b else 0)
    return CN[s]


raw = u""
for fn in sorted(os.listdir(WUF)):
    if fn.endswith(".txt"):
        raw += io.open(os.path.join(WUF, fn), encoding="utf-8", errors="replace").read().replace(u"\r", u"").replace(u"\n", u"").replace(u"「", u"").replace(u"」", u"").replace(u"『", u"").replace(u"』", u"")
marks = [(m.start(), cn2int(m.group(1))) for m in RX_JUAN.finditer(raw)]


def juan_at(pos):
    cur = None
    for off, n in marks:
        if off <= pos:
            cur = n
        else:
            break
    return cur


def outer_spans(line):
    out, stack = [], []
    for i, c in enumerate(line):
        if c == u"「":
            stack.append(i)
        elif c == u"」" and stack:
            a = stack.pop()
            if not stack:
                out.append((a + 1, i))
    return out


def find_all(text, sub):
    out, i = [], 0
    while True:
        j = text.find(sub, i)
        if j < 0:
            return out
        out.append(j)
        i = j + 1


probs = 0
for fp in BOOKS:
    print(u"###", os.path.basename(fp))
    LS = io.open(fp, encoding="utf-8").read().replace(u"\r", u"").split(u"\n")
    a0 = next((k for k, l in enumerate(LS) if l.startswith(u"### 第三節　化地部《五分律》名相對照")), None)
    a1 = next((k for k, l in enumerate(LS) if l.startswith(u"## 附錄四")), None)
    for i, line in enumerate(LS):
        in_apx = a0 is not None and a1 is not None and a0 <= i < a1
        if not (line.startswith(u"> **〔部派之鏡・") or (in_apx and line.startswith(u"| **"))):
            continue
        labels = [(m.start(), cn2int(m.group(1))) for m in RX_JUAN.finditer(line)]
        all_labels = {n for _, n in labels}
        spans = outer_spans(line)
        if not spans:
            continue
        issues = []
        for a, b in spans:
            s = line[a:b].replace(u"*", u"").replace(u"『", u"「").replace(u"』", u"」")
            for f in [x.strip() for x in re.split(u"…+", s) if len(x.strip()) >= 4]:
                fq = f.replace(u"「", u"").replace(u"」", u"").replace(u"『", u"").replace(u"』", u"")
                hits = find_all(raw, fq)
                if not hits:
                    alt = fq.rstrip(u"。！？；")
                    hits = find_all(raw, alt)
                    if hits:
                        issues.append(u"標點：" + f[:26])
                if hits:
                    vs = {juan_at(j) for j in hits}
                    if all_labels and not (vs & all_labels):
                        issues.append(u"標卷%s→實卷%s：%s" % (sorted(all_labels), sorted(v for v in vs if v), f[:24]))
                else:
                    issues.append(u"未見：" + f[:26])
        if issues:
            probs += 1
            print(u"  L%d %s" % (i + 1, u"；".join(issues)))
            print(u"    ", line[:110])
print(u"\n疑點合計：", probs)
