# -*- coding: utf-8 -*-
"""第七十四波之負測：為 `pair50audit` 七軸各植一病，驗其真紅（非殭尺之綠）。

   法：兩冊之副本置 `_work/_neg50/`，逐針改一行植病，以 PAIR50BOOKS 指尺讀副本；
   先跑基準（須綠），再逐針跑（須退 1 且該軸計數 ≥1），事後還原。
   用法：python -X utf8 _work/pair74neg.py
"""
import io
import os
import re
import shutil
import subprocess
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
NEG = os.path.join(HERE, u"_neg50")
F1 = u"原稿/起心動念：四分律的心智顯微鏡與唯識解剖.txt"
F2 = u"原稿/如法推尋：僧伽自治、程序審理與過失修復.txt"
AXES = [u"疑點", u"座次", u"入目", u"列數", u"名相", u"條號"]   # 新總表已撤語料欄，六軸

# (針名, 冊, 原句, 病句)
NEEDLES = [
    (u"引文非語料", F2, u"而於餘方不以為清淨者", u"而於餘方不以為清淨乙者"),   # 第399波：舊針「舉衣經十二年」已隨398波引文改寫而失錨，改綁現存〈隨方毘尼〉五分引文
    (u"鏡數虛報", F2, u"十三鏡＋一卡", u"十四鏡＋一卡"),   # 第293波：本節實為十三鏡＋一卡（原錨已隨補鏡而失效）
    (u"鏡名未入目", F1, u"〔部派之鏡・世間五大賊〕", u"〔部派之鏡・世間五大賊乙〕"),
    (u"表列數虛報", F2, u"共計十四目", u"共計十三目"),   # 同上：實為二十目
    (u"巴利見次虛報", F2, u"，673見）", u"，674見）"),
    (u"界說缺部名", F2, u"《五分律》則不標序號", u"彼部則不標序號"),
]


def run():
    env = dict(os.environ, PAIR50BOOKS=NEG, PYTHONIOENCODING="utf-8")
    p = subprocess.run([sys.executable, "-X", "utf8", os.path.join(HERE, "pair50audit.py")],
                       cwd=ROOT, env=env, capture_output=True, text=True, encoding="utf-8")
    m = re.search(u"疑點合計：(\\d+)｜座次不合：(\\d+)｜入目之缺：(\\d+)｜列數不合：(\\d+)｜"
                  u"名相不合：(\\d+)｜條號不合：(\\d+)｜語料不合：(\\d+)", p.stdout or u"")
    return p.returncode, ([int(x) for x in m.groups()] if m else None), (p.stderr or u"")[:200]


if os.path.isdir(NEG):
    shutil.rmtree(NEG)
os.makedirs(os.path.join(NEG, u'原稿'))
for f in (F1, F2):
    shutil.copyfile(os.path.join(ROOT, f), os.path.join(NEG, f))
PRISTINE = {f: io.open(os.path.join(NEG, f), encoding="utf-8").read() for f in (F1, F2)}

rc, counts, err = run()
print(u"基準（未植病）：退碼 %d｜六軸 %s%s" % (rc, counts, u"｜stderr " + err if err else u""))
if rc != 0 or not counts or any(counts):
    print(u"✗ 基準不綠——副本或尺有病，先治基準再談負測。")
    raise SystemExit(1)

miss = []
for i, (name, fn, old, new) in enumerate(NEEDLES):
    pth = os.path.join(NEG, fn)
    txt = PRISTINE[fn]
    if txt.count(old) < 1:
        print(u"✗ 針『%s』之原句在冊中未中：%s" % (name, old[:24]))
        miss.append(name)
        continue
    io.open(pth, "w", encoding="utf-8", newline="").write(txt.replace(old, new, 1))
    rc, counts, err = run()
    io.open(pth, "w", encoding="utf-8", newline="").write(txt)      # 還原
    hit = rc == 1 and counts and counts[i] >= 1
    print(u"  %s 針『%-10s』→ 軸『%s』計 %s｜退碼 %d%s"
          % (u"✓ 逮" if hit else u"✗ 漏", name, AXES[i],
             counts[i] if counts else u"無報", rc,
             u"｜" + u"・".join(u"%s%s" % (a, c) for a, c in zip(AXES, counts) if c and a != AXES[i])
             if counts else u""))
    if not hit:
        miss.append(name)
    if err:
        print(u"     stderr:", err.replace(u"\n", u" ")[:160])

shutil.rmtree(NEG)
print(u"\n牙列：針 %d・逮 %d・欠 %d（副本夾已清）"
      % (len(NEEDLES), len(NEEDLES) - len(miss), len(miss)))
raise SystemExit(1 if miss else 0)
