#!/usr/bin/env python3
"""第一百一十八波第九批補丁；備份前綴 w118i_。"""
import hashlib
import os
import shutil
import sys

import pair118fix as base

sys.stdout.reconfigure(encoding="utf-8")
CRLF = "\r\n"
EDITS = [
    (u"十三難・總稱去自始不可得", "F1",
     u"**十三難包含五逆無間（5事）、體制破法（4事）與身心報障（4事），凡具備者終身駁回，戒體自始不可得**",
     u"**十三難包含五逆無間（5事）、體制破法（4事）與身心報障（4事），凡具備者不應受具；已受者依律個別處理，不得一概宣稱戒體自始不可得**", 1),
    (u"十三難・五逆神識說標本書法相", "F1",
     u"* **五逆無間重罪（5事）**：殺父、殺母、殺阿羅漢、**出佛身血與破僧（本書所稱破法輪僧；此二限佛世）**。此等極重惡業對神識造成不可逆之創傷，無法承載比丘清淨戒體。  ",
     u"* **五逆無間重罪（5事）**：殺父、殺母、殺阿羅漢、**出佛身血與破僧（本書所稱破法輪僧；此二限佛世）**。**〔本書法相〕** 本書以此等極重惡業說明受具障礙；律白文對五逆之處理，仍依「不應受／已受滅擯」之明文。  ", 1),
    (u"龍王・承載機能說標本書法相", "F2",
     u"佛宣告「畜生者於我法中無所長益」，並非歧視其生命，而是因畜生道受制於強大之本能業報，缺乏人類大腦具備之穩定「思心所（審慮、決定）」與自我反省機能，自始無法在法界中納受、維持金剛不壞之無作戒體；",
     u"佛宣告「畜生者於我法中無所長益」。**〔本書法相〕** 本書以畜生道受制於本能業報、缺乏穩定思心所與自我反省機能，說明其受具障礙；此為本書會通，非律文對神經科學之判詞。", 1),
    (u"龍王・法律效力改不應受與滅擯", "F2",
     u"2. **法律效力宣告（自始無效與滅擯）**：" + CRLF + CRLF +
     u"佛當庭宣告該受戒行為自始不成就，依法執行「滅擯（除名遣返）」，令其回歸龍宮；",
     u"2. **法律效力宣告（不應受與滅擯）**：" + CRLF + CRLF +
     u"佛宣告畜生不應出家受具足戒；若已受，依律作滅擯，令其回歸龍宮；", 1),
]


def main():
    write = "--write" in sys.argv[1:]
    texts = {k: base.read_book(k) for k in ("F1", "F2")}
    if write:
        done = []
        for label, key, old, new, want in EDITS:
            already = texts[key].count(new) >= want if old in new else (
                texts[key].count(old) == 0 and texts[key].count(new) >= want)
            if already:
                done.append(label)
        if done:
            raise SystemExit(u"已有新文，拒絕重跑：" + u"、".join(done))
    planned = dict(texts)
    bad = []
    print(u"模式：%s｜補丁=%d" % (u"WRITE" if write else u"DRY-RUN", len(EDITS)))
    for label, key, old, new, want in EDITS:
        got = planned[key].count(old)
        print(u"%s %-30s %s 命中 %d／預期 %d" %
              (u"✓" if got == want else u"✗", label, key, got, want))
        if got != want:
            bad.append(label)
        else:
            planned[key] = planned[key].replace(old, new, want)
    if bad:
        raise SystemExit(2)
    if not write:
        print(u"乾跑完成；正本未動。")
        return
    os.makedirs(base.BACKUP, exist_ok=True)
    for key in ("F1", "F2"):
        dst = os.path.join(base.BACKUP, u"w118i_" + os.path.basename(base.PATHS[key]))
        if os.path.exists(dst):
            raise SystemExit(u"備份已存在，拒絕覆寫：%s" % dst)
        shutil.copy2(base.PATHS[key], dst)
        data = planned[key].encode("utf-8")
        if data.count(b"\n") != data.count(b"\r\n"):
            raise SystemExit(u"形制紅：%s 裸 LF" % key)
        with open(base.PATHS[key], "wb") as fh:
            fh.write(data)
        print(u"✓ %s｜%s｜%d 行｜備份 %s" %
              (key, hashlib.sha256(data).hexdigest()[:12],
               data.count(b"\r\n") + 1, os.path.basename(dst)))


if __name__ == "__main__":
    main()
