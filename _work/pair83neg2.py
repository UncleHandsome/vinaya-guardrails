# -*- coding: utf-8 -*-
"""第八十三波之負測（真病回溯）：以第七十六波之真實病型驗新尺。

  針一 `pair76dup`：卷二植入「守得住門檻的清淨，才容得下大千的生機；」一次
        （原已 1 次，變 2 次）——此即 p.44 重出之原句，隔留白標題，`pairclose` 甲軸所漏。
  針二 `pair80mirrorpos`：卷一案卷 82A 現象層與解剖層之間植入〔部派之鏡・顧影自憐〕
        真實卡首行——此即 p.76 橫切之原形。

用法：python -X utf8 _work/pair83neg2.py
"""
from __future__ import annotations

import os
import shutil
import subprocess
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
NEG = HERE / "_neg83"
F1 = "原稿/起心動念：四分律的心智顯微鏡與唯識解剖.txt"
F2 = "原稿/如法推尋：僧伽憲政、法權審理與修復正義.txt"
SENT = "本書旨在探討出家僧團內部之法權運作、正當程序與過失修復的制度邊界。"
CARD = "> **〔部派之鏡・顧影自憐〕** 化地部《五分律》卷第十四（比丘尼單提）云：「**爾時諸比丘尼自作己像。**」"


def run(script: str) -> tuple[int, str]:
    env = dict(os.environ, PAIR50BOOKS=str(NEG), PYTHONIOENCODING="utf-8")
    p = subprocess.run([sys.executable, "-X", "utf8", str(HERE / script)],
                       cwd=str(ROOT), env=env, capture_output=True, text=True,
                       encoding="utf-8")
    return p.returncode, (p.stdout or "") + (p.stderr or "")


def main() -> int:
    if NEG.is_dir():
        shutil.rmtree(NEG)
    (NEG / u'原稿').mkdir(parents=True)
    for f in (F1, F2):
        shutil.copyfile(ROOT / f, NEG / f)
    pristine = {f: (NEG / f).read_bytes().decode("utf-8-sig") for f in (F1, F2)}

    for sc in ("pair76dup.py", "pair80mirrorpos.py"):
        rc, out = run(sc)
        print("基準 %-20s rc=%d｜%s" % (sc, rc,
              next((l.strip() for l in out.split("\n") if l.startswith("退碼")), "")))
        if rc != 0:
            print("✗ 基準不綠，中止")
            shutil.rmtree(NEG)
            return 1

    miss = []

    # 針一：p.44 重出原句
    txt = pristine[F2]
    if txt.count(SENT) != 1:
        print("✗ 針『p.44 重出』原句未中（現 %d 次）" % txt.count(SENT))
        miss.append("p.44 重出")
    else:
        (NEG / F2).write_bytes(txt.replace(SENT, SENT + "\r\n>\r\n" + SENT, 1).encode("utf-8-sig"))
        rc, out = run("pair76dup.py")
        hit = rc == 1 and SENT[:24] in out
        print("  %s 針『p.44 重出』→ rc=%d｜%s"
              % ("✓ 逮" if hit else "✗ 漏", rc,
                 next((l.strip() for l in out.split("\n") if SENT[:24] in l), "無報")))
        if not hit:
            miss.append("p.44 重出")
        (NEG / F2).write_bytes(txt.encode("utf-8-sig"))

    # 針二：p.76 鏡卡橫切原形
    txt = pristine[F1]
    a = "#### 一、【現象層：行道見𤛓乳生疑與「法應爾」之開許】"
    if txt.count(a) != 1:
        print("✗ 針『p.76 鏡卡』層題未中")
        miss.append("p.76 鏡卡")
    else:
        (NEG / F1).write_bytes(txt.replace(a, a + "\r\n\r\n" + CARD, 1).encode("utf-8-sig"))
        rc, out = run("pair80mirrorpos.py")
        hit = rc == 1 and "顧影自憐" in out
        print("  %s 針『p.76 鏡卡』→ rc=%d｜%s"
              % ("✓ 逮" if hit else "✗ 漏", rc,
                 next((l.strip() for l in out.split("\n") if "顧影自憐" in l), "無報")))
        if not hit:
            miss.append("p.76 鏡卡")
        (NEG / F1).write_bytes(txt.encode("utf-8-sig"))

    shutil.rmtree(NEG)
    print("\n真病回溯：針 2・逮 %d・欠 %d（副本夾已清）" % (2 - len(miss), len(miss)))
    return 1 if miss else 0


if __name__ == "__main__":
    sys.exit(main())
