# -*- coding: utf-8 -*-
"""第七十九波之負測：為新立三支硬尺各植一病，驗其真紅。

  針一 `pair76dup`    ：卷一兩處不相鄰之散文段植入同一長句 → 須逮「跨段重出」。
  針二 `pair77topic`  ：卷二第三板塊宣「14」改「13」 → 須逮「板塊宣實不合」。
  針三 `pair80mirrorpos`：卷一案卷 82A 現象層與解剖層之間植入鏡卡 → 須逮「夾切」。

法：兩冊副本置 `_work/_neg79/`，以 `PAIR50BOOKS` 指尺讀副本；先跑基準（須綠），
    再逐針植病（須退 1），事後還原。`pair81cardorder` 恆退 0，不入負測。

用法：python -X utf8 _work/pair82neg.py
"""
from __future__ import annotations

import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
NEG = HERE / "_neg79"
F1 = "原稿/起心動念：四分律的心智顯微鏡與唯識解剖.txt"
F2 = "原稿/如法推尋：僧伽憲政、法權審理與修復正義.txt"
SENT = "此為跨段重出之負測針句，長逾十八字而無引號。"
MIRROR = "> **〔部派之鏡・負測針〕** 化地部《五分律》卷第一云：「**負測之文。**」"


def run(script: str) -> tuple[int, str]:
    env = dict(os.environ, PAIR50BOOKS=str(NEG), PYTHONIOENCODING="utf-8")
    p = subprocess.run([sys.executable, "-X", "utf8", str(HERE / script)],
                       cwd=str(ROOT), env=env, capture_output=True, text=True,
                       encoding="utf-8")
    return p.returncode, (p.stdout or "") + (p.stderr or "")


def prose(line: str) -> bool:
    s = line.strip()
    if not s or s[0] in "#|>*`-─═" or line.startswith("  "):
        return False
    return "「" not in s and "」" not in s and "…" not in s


def main() -> int:
    if NEG.is_dir():
        shutil.rmtree(NEG)
    (NEG / u'原稿').mkdir(parents=True)
    for f in (F1, F2):
        shutil.copyfile(ROOT / f, NEG / f)
    pristine = {f: (NEG / f).read_bytes().decode("utf-8-sig") for f in (F1, F2)}

    # 基準
    base_ok = True
    for sc in ("pair76dup.py", "pair77topic.py", "pair80mirrorpos.py"):
        rc, out = run(sc)
        tail = [l for l in out.strip().split("\n") if l.startswith("退碼") or "合計" in l]
        print("基準 %-20s rc=%d｜%s" % (sc, rc, tail[-1] if tail else ""))
        base_ok = base_ok and rc == 0
    if not base_ok:
        print("✗ 基準不綠——副本或尺有病，先治基準再談負測。")
        shutil.rmtree(NEG)
        return 1

    miss = []

    # 針一：兩處植入同一長句
    txt = pristine[F1]
    lines = txt.split("\r\n")
    idx = [i for i, l in enumerate(lines) if prose(l)]
    a, b = idx[3], idx[len(idx) // 2]
    lines[a] = lines[a] + "\r\n\r\n" + SENT
    lines[b] = lines[b] + "\r\n\r\n" + SENT
    (NEG / F1).write_bytes("\r\n".join(lines).encode("utf-8-sig"))
    rc, out = run("pair76dup.py")
    hit1 = rc == 1 and "重出" in out and SENT[:12] in out
    print("  %s 針『跨段重出』→ rc=%d｜%s"
          % ("✓ 逮" if hit1 else "✗ 漏", rc,
             next((l.strip() for l in out.split("\n") if SENT[:8] in l), "無報")))
    if not hit1:
        miss.append("跨段重出")
    (NEG / F1).write_bytes(pristine[F1].encode("utf-8-sig"))

    # 針二：第三板塊 14 → 13
    txt = pristine[F2]
    old = "（專題 04、09、11、14）"
    if txt.count(old) != 1:
        print("✗ 針『板塊專題號』之原句未中")
        miss.append("板塊專題號")
    else:
        (NEG / F2).write_bytes(txt.replace(old, "（專題 04、09、11、13）", 1).encode("utf-8-sig"))
        rc, out = run("pair77topic.py")
        hit2 = rc == 1 and "不合" in out
        print("  %s 針『板塊專題號』→ rc=%d｜%s"
              % ("✓ 逮" if hit2 else "✗ 漏", rc,
                 next((l.strip() for l in out.split("\n") if "✗" in l), "無報")))
        if not hit2:
            miss.append("板塊專題號")
        (NEG / F2).write_bytes(txt.encode("utf-8-sig"))

    # 針三：82A 現象層與解剖層之間植鏡卡
    txt = pristine[F1]
    a = "#### 一、【現象層：行道見𤛓乳生疑與「法應爾」之開許】"
    b = "#### 二、【解剖層：善慧相應之「審慎自疑」與煩惱疑之辨】"
    if txt.count(a) != 1 or txt.count(b) != 1:
        print("✗ 針『鏡卡夾切』之層題未中")
        miss.append("鏡卡夾切")
    else:
        (NEG / F1).write_bytes(txt.replace(a, a + "\r\n\r\n" + MIRROR, 1).encode("utf-8-sig"))
        rc, out = run("pair80mirrorpos.py")
        hit3 = rc == 1 and "夾切" in out
        print("  %s 針『鏡卡夾切』→ rc=%d｜%s"
              % ("✓ 逮" if hit3 else "✗ 漏", rc,
                 next((l.strip() for l in out.split("\n") if "✗" in l), "無報")))
        if not hit3:
            miss.append("鏡卡夾切")
        (NEG / F1).write_bytes(pristine[F1].encode("utf-8-sig"))

    shutil.rmtree(NEG)
    print("\n牙列：針 3・逮 %d・欠 %d（副本夾已清）" % (3 - len(miss), len(miss)))
    return 1 if miss else 0


if __name__ == "__main__":
    sys.exit(main())
