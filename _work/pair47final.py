# -*- coding: utf-8 -*-
import io
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
import pymupdf as fitz

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F1 = os.path.join(ROOT, u"起心動念：四分律的心智顯微鏡與唯識解剖.txt")
F2 = os.path.join(ROOT, u"如法推尋：僧伽憲政、法權審理與修復正義.txt")
P1 = os.path.join(ROOT, "_print", u"起心動念_四分律的心智顯微鏡與唯識解剖_影印版.pdf")
P2 = os.path.join(ROOT, "_print", u"如法推尋_僧伽憲政法權審理與修復正義_影印版.pdf")
OLD = [u"卷第二十一（第三分之五衣法下）", u"卷第一（第四波羅夷", u"卷第十一（七滅諍",
       u"卷第二十四（僧殘覆藏法）", u"文獻底冊與引文承諾八律"]
NEW = [u"卷第二十（第三分之五衣法上）", u"卷第二（第四波羅夷", u"卷第十四（比丘尼單提）",
       u"卷第十（七滅諍", u"卷第十八云：全僧同犯", u"卷第二十三（僧殘覆藏法）",
       u"文獻底冊與引文承諾九律"]
for fp in (F1, F2):
    t = io.open(fp, encoding="utf-8").read()
    print(u"###", os.path.basename(fp), u"鏡", t.count(u"〔部派之鏡"))
    for s in OLD:
        if s in t:
            print(u"  ✗ 舊語殘留：", s)
    for s in NEW:
        print(u"  ✓" if s in t else u"  ✗", s)
for pp in (P1, P2):
    d = fitz.open(pp)
    txt = u"".join(p.get_text() for p in d)
    print(u"###", os.path.basename(pp), u"pages", len(d), u"鏡", txt.count(u"部派之鏡"))
    for s in OLD:
        if s in txt:
            print(u"  ✗ 印面舊語殘留：", s)
    d.close()
