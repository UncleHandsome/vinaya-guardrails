# -*- coding: utf-8 -*-
"""第 91 輪・新稿形制歸一：把作者交付稿（四段交付）化為本書之制。
  · 案例題去『（新增）』『（原案NN）』之交付標記
  · 「#### 【第X樞紐…】」降為 H3（本書樞紐層）
  · 【律制】之條列改回引言塊（> **【律制】：** …）
  · 【案發現場】【防禦靶點】【行為心理剖析】之冒號收入粗體，案發行尾加二空格（硬斷行）
  · 縮排 4→2（4 空格在 pandoc 即縮排碼塊）
用法：python -X utf8 _work/mk91.py
"""
import io
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UP = os.path.join(ROOT, u"_work", u"_ch11up_raw.md")
DN = os.path.join(ROOT, u"_work", u"_ch12dn_raw.md")
OUT_UP = os.path.join(ROOT, u"_work", u"_ch11new.md")
OUT_DN = os.path.join(ROOT, u"_work", u"_ch12new.md")

RE_NEW = re.compile(u"^#### 案例([一二三四五六七八九十]+)（(?:新增|原案[一二三四五六七八九十]+)）：")
RE_LAW = re.compile(u"^\\*\\s+\\*\\*【律制】\\*\\*：\\s*")
RE_LAW2 = re.compile(u"^\\*\\s+\\*\\*【條文】\\*\\*：\\s*")
RE_KIND = re.compile(u"^\\*\\s+\\*\\*【(案發現場（[^）]*）|防禦靶點|行為心理分析|行為心理剖析)】\\*\\*：?\\s*")
RE_HUB = re.compile(u"^#### (【第[一二三四]樞紐：.*】)$")
RE_NUM = re.compile(u"^(\\s*)(\\d+)\\.\\s+\\*\\*")


def norm(lines, tag):
    out = []
    stat = {u"律制": 0, u"案發": 0, u"樞紐": 0, u"案題": 0}
    for l in lines:
        l = l.rstrip(u"\r")
        m = RE_NEW.match(l)
        if m:
            l = u"#### 案例%s：" % m.group(1) + l[m.end():]
            stat[u"案題"] += 1
        m = RE_HUB.match(l)
        if m:
            l = u"### " + m.group(1)
            stat[u"樞紐"] += 1
        if RE_LAW.match(l):
            l = u"> **【律制】：** " + RE_LAW.sub(u"", l).strip()
            stat[u"律制"] += 1
        elif RE_LAW2.match(l):
            l = u"> **【條文】：** " + RE_LAW2.sub(u"", l).strip()
            stat[u"律制"] += 1
        else:
            m = RE_KIND.match(l)
            if m:
                kind = m.group(1)
                rest = RE_KIND.sub(u"", l).strip()
                if kind.startswith(u"案發現場"):
                    l = u"* **【%s：**  " % kind + rest
                else:
                    l = u"* **【%s】：**" % kind + (u" " + rest if rest else u"")
                stat[u"案發"] += 1
            else:
                m = RE_NUM.match(l)
                if m:
                    l = u"  " + m.group(2) + u". **" + l[m.end():]
                else:
                    # 縮排 4→2、8→4；條列「    *   」→「  * 」
                    l = re.sub(u"^    \\*   ", u"  * ", l)
                    l = re.sub(u"^    ", u"  ", l)
        out.append(l)
    print(u"%s：案題去標記 %d・樞紐降級 %d・律制引言 %d・案發等 %d" %
          (tag, stat[u"案題"], stat[u"樞紐"], stat[u"律制"], stat[u"案發"]))
    return out


up = norm(io.open(UP, encoding="utf-8").read().split("\n"), u"上篇")
dn = norm(io.open(DN, encoding="utf-8").read().split("\n"), u"下篇")
io.open(OUT_UP, "w", encoding="utf-8", newline="\n").write(u"\n".join(up))
io.open(OUT_DN, "w", encoding="utf-8", newline="\n").write(u"\n".join(dn))

# 自檢：每案四塊是否齊
for name, seg in ((u"上", up), (u"下", dn)):
    cases = [i for i, l in enumerate(seg) if l.startswith(u"#### 案例")]
    bad = []
    for k, i in enumerate(cases):
        j = cases[k + 1] if k + 1 < len(cases) else len(seg)
        blk = u"\n".join(seg[i:j])
        need = [u"【律制】", u"【案發現場", u"【防禦靶點】", u"【行為心理剖析】"]
        miss = [x for x in need if x not in blk]
        if miss:
            bad.append((seg[i][:24], miss))
    print(u"%s篇：案例 %d・四塊不全 %d" % (name, len(cases), len(bad)))
    for b in bad:
        print(u"   ", b)
