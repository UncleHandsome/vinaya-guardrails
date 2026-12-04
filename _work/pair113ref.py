# -*- coding: utf-8 -*-
"""交叉引用目標存在性（只報不改）：案例／案卷／子案／專題／附錄／現案。"""
import re
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
F1=(ROOT/"起心動念：四分律的心智顯微鏡與唯識解剖.txt").read_text(encoding="utf-8").split("\n")
F2=(ROOT/"如法推尋：僧伽憲政、法權審理與修復正義.txt").read_text(encoding="utf-8").split("\n")
def ids(L,pat):
    s=set()
    for l in L: s|=set(re.findall(pat,l))
    return s
# 定義面
apx=ids(F2,r"^\|\s*\*\*〔案例\s*(\d+)〕")            # 附錄二 102 案
cards=ids(F1,r"^####\s*【案卷\s*(\d+)")               # 卷一案卷卡
subs=ids(F1,r"^####\s*【子案\s*(\d+)")                # 卷一卷一子案卡（若有）
topics=ids(F2,r"^####\s*〔專題\s*(\d+)〕")             # 卷二專題
print("定義：附錄二案",len(apx),"卷一案卷卡",len(cards),"子案卡",len(subs),"專題",len(topics))
# 引用面
for name,L in (("F1",F1),("F2",F2)):
    refs=ids(L,r"案例\s*(\d+)")
    miss=sorted(refs-apx,key=lambda x:int(x))
    print(name,"引案例",len(refs),"缺定義",miss)
    rc=ids(L,r"案卷\s*(\d+)")
    print(name,"引案卷",len(rc),"卷一無此卡",sorted(rc-cards,key=lambda x:int(x)))
    rs=ids(L,r"子案\s*(\d+)")
    print(name,"引子案",sorted(rs,key=int),"定義",sorted(subs,key=int))
    rt=ids(L,r"專題\s*(\d+)")
    print(name,"引專題",len(rt),"缺定義",sorted(rt-topics,key=lambda x:int(x)))
    ra=ids(L,r"附錄\s*([一二三四五])")
    print(name,"引附錄",sorted(ra))
