# -*- coding: utf-8 -*-
"""pair91neg —— 引文分級尺之負測

三針：
  甲 卷一：把「無犯，不應作！」改回『無犯，不應作！』→ 應逮
  乙 卷二：把「若比丘自手掘地…」改回『…』→ 應逮
  丙 卷二：把一處撮述（『推定不得創極刑』）保持不動 → 不應逮（防尺過寬）

用法：python -X utf8 _work/pair91neg.py
"""
import os
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NEG = ROOT / "_work" / "_neg91"
F1 = "原稿/起心動念：四分律的心智顯微鏡與唯識解剖.txt"
F2 = "原稿/如法推尋：僧伽憲政、法權審理與修復正義.txt"


def run():
    env = dict(os.environ, PAIR50BOOKS=str(NEG))
    r = subprocess.run([sys.executable, "-X", "utf8", str(ROOT / "_work" / "pair91quotechk.py")],
                       capture_output=True, text=True, encoding="utf-8", env=env)
    return r.returncode, r.stdout


def main():
    if NEG.exists():
        shutil.rmtree(NEG)
    (NEG / u'原稿').mkdir(parents=True)
    for f in (F1, F2):
        shutil.copy2(ROOT / f, NEG / f)

    pins = []

    # 甲
    p = NEG / F1
    b = p.read_bytes(); bom = b.startswith(b"\xef\xbb\xbf")
    s = b.decode("utf-8-sig")
    a = "「若比丘不取我衣，彼何由識我？是為比丘殺我，非是彼人！」"
    assert s.count(a) == 1
    p.write_bytes(s.replace(a, "『若比丘不取我衣，彼何由識我？是為比丘殺我，非是彼人！』", 1).encode("utf-8-sig" if bom else "utf-8"))
    pins.append(("甲 卷一 律文改『』", p))

    # 乙
    p2 = NEG / F2
    b2 = p2.read_bytes(); bom2 = b2.startswith(b"\xef\xbb\xbf")
    s2 = b2.decode("utf-8-sig")
    a2 = "「若比丘知而妄語者，波逸提」論處"
    assert s2.count(a2) == 1
    p2.write_bytes(s2.replace(a2, "『若比丘知而妄語者，波逸提』論處", 1)
                   .encode("utf-8-sig" if bom2 else "utf-8"))
    pins.append(("乙 卷二 律文改『』", p2))

    rc, out = run()
    print(out.strip())
    caught = out.count("   L")
    print("—— 針 2・逮 %d・欠 %d（rc=%d）" % (caught, max(0, 2 - caught), rc))

    # 丙：撮述不動，不應逮（由上列輸出已可驗：只應出現 2 條，且無『推定不得創極刑』）
    over = "推定不得創極刑" in out
    print("   丙 撮述未誤逮：%s" % ("✓" if not over else "✗ 尺過寬"))

    shutil.rmtree(NEG)
    ok = (caught == 2 and rc == 1 and not over)
    print("✓ 負測全逮" if ok else "✗ 負測未全")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
