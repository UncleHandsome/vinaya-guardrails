#!/usr/bin/env python3
"""第一百一十八波第十四批補丁；備份前綴 w118n_。"""
import hashlib
import os
import shutil
import sys

import pair118fix as base

sys.stdout.reconfigure(encoding="utf-8")
CRLF = "\r\n"
EDITS = [
    (u"指標・阿利吒三諫改第七章子案01", "F1",
     u"本冊第五章白四羯磨如法三諫",
     u"本冊第七章【子案01】白四羯磨如法三諫", 1),
    (u"指標・善意信賴改姊妹冊第一章", "F1",
     u"姊妹篇《如法推尋》第一篇第二章第二節『善意信賴保護與現前清淨擬制』",
     u"姊妹篇《如法推尋》第一章第二節『善意信賴保護與現前清淨擬制』", 1),
    (u"十三難・卷二導語標本書法相", "F2",
     u"「難」是指行者的生理、心理或歷史因緣存在客觀不可逆的障道重障，導致其**神識自始無法承載比丘清淨戒體**。《四分律》卷三十四列出十三種「難法」，凡具備其一者，屬於受戒準入的絕對硬底線。",
     u"「難」是指行者的生理、心理或歷史因緣存在客觀不可逆的障道重障，屬於受戒準入的硬底線。**〔本書法相〕** 本書以神識承載說明其障礙；律白文對十三難只明不應受與已受滅擯，不一概謂戒體自始不生。", 1),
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
        dst = os.path.join(base.BACKUP, u"w118n_" + os.path.basename(base.PATHS[key]))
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
