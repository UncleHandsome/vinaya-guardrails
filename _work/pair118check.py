# -*- coding: utf-8 -*-
"""第一百一十八波深檢驗收尺——2026-12-06 重立基準。

卷一換入新版（`new qx.txt`）後，舊波 599 項中 202 項之錨文已隨全稿換版消失，
非書病。今以現正本重立：
  * 舊期望仍合者 239 項 → 原樣保留（min 錨＋回植舊文負測）；
  * 錨文已消失者 190 項 → 改為〔清零〕（max 舊錯文 0，注入舊文負測）；
  * 4 項舊文仍在新稿中 → 手動重錨至現行對應句；
  * EXTRA 153 項保留、8 項手動重錨；
  * 五項實際普查（census）沿用 legacy 之器。
合計 594 項＋5 普查＝599 項，項數與舊波相同。舊尺完整保存在 `pair118legacy.py`。

用法：
  python -X utf8 _work/pair118check.py          # 全合則退碼 0
  python -X utf8 _work/pair118check.py --neg    # 逐項回植舊文，須全逮
"""
import sys

import pair118legacy as LEG
from pair118base import BASELINE

CRLF = LEG.CRLF


def failed(texts, row):
    label, key, kind, needle, want, regress = row
    got = texts[key].count(needle)
    if kind == "min":
        return got < want
    if kind == "max":
        return got > want
    return got != want


def audit(texts):
    errors = [row[0] for row in BASELINE if failed(texts, row)]
    return errors + LEG.census_errors(texts)


def negatives(texts):
    missed = []
    for row in BASELINE:
        label, key, kind, needle, want, regress = row
        trial = dict(texts)
        if kind == "min":
            if regress and needle not in regress and regress not in needle:
                trial[key] = trial[key].replace(needle, regress)
            else:
                trial[key] = trial[key].replace(needle, "")
        elif kind == "max":
            trial[key] = needle + trial[key]
        else:
            trial[key] = trial[key].replace(needle, needle + needle)
        if not failed(trial, row):
            missed.append(label)
    # 五項實際普查之負測（沿用 legacy 之錨）
    trials = [
        (u"第七階・實際案條數不合", "F2", u"`〔案例 06〕`檀越婦金剛嚴拒比丘支、", u""),
        (u"附錄四・實際資料列數不合", "F2", u"| **菩薩律儀·恭敬專精不違犯** |", u"· 菩薩律儀·恭敬專精不違犯 |"),
        (u"癡軸・實際案條數不合", "F2", u"`〔案例 52〕`娑伽陀飲酒醉倒吐地而不能自持、", u""),
        (u"第六階・實際案數不合", "F2", u"`〔案例 05〕`解牛慈心放生支（無犯而不應作）、", u""),
        (u"非染污端・實際案條數不合", "F2", u"`〔案例 05〕`（無盜意慈心放牛支）、", u""),
    ]
    for label, key, old, new in trials:
        trial = dict(texts)
        trial[key] = trial[key].replace(old, new)
        if label not in LEG.census_errors(trial):
            missed.append(label)
    return missed


def main():
    texts = {k: LEG.fix.read_book(k) for k in ("F1", "F2")}
    errors = audit(texts)
    if errors:
        for e in errors:
            print(u"✗ " + e)
        raise SystemExit(1)
    total = len(BASELINE) + 5
    print(u"✓ 基準：%d 項全合（min %d・清零 %d・普查 5）" % (
        total,
        sum(1 for r in BASELINE if r[2] == "min"),
        sum(1 for r in BASELINE if r[2] == "max")))
    if "--neg" not in sys.argv[1:]:
        return
    missed = negatives(texts)
    if missed:
        for m in missed:
            print(u"✗ 未逮：" + m)
        raise SystemExit(1)
    print(u"牙列：針 %d・逮 %d・欠 0" % (total, total))


if __name__ == "__main__":
    main()
