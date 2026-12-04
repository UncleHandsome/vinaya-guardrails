#!/usr/bin/env python3
"""第一百一十八波第十七批補丁；備份前綴 w118q_。"""
import hashlib
import os
import shutil
import sys

import pair118fix as base

sys.stdout.reconfigure(encoding="utf-8")
CRLF = "\r\n"
BUILD = os.path.join(base.ROOT, u"_print", u"build_pair.py")
PATHS = {"F2": base.PATHS["F2"], "BUILD": BUILD}
EDITS = [
    (u"問遮・十六遮改本律九事", "F2",
     u"《四分律》卷三十四確立的「遮法（十六遮之要，本節撮列十事）」",
     u"《四分律》卷三十四確立的「遮法（本律問遮九事，本節據此撮列）」", 1),
    (u"問遮・刪世俗賊在逃", "F2",
     u"奴僕身分未獲解放者、**為賊而犯罪在逃者**（此「賊」指世俗盜罪在逃，非「賊住」之難法）；",
     u"奴僕身分未獲解放者；", 1),
    (u"問遮・名目界改南山科判", "F2",
     u"> **〔名目之界〕** 十六遮之名目，諸部廣略不一；本節撮其要者十事，餘俟核，不強補。",
     u"> **〔名目之界〕** 本律問遮九事；十六遮為南山科判，本地未收南山疏，諸部廣略不作本律實測。", 1),
    (u"四瑕疵・徵詢中斷移羯磨如法", "F2",
     u"· 與欲違法（受戒出罪代舉手）                    · 徵詢中斷未從頭重起" + CRLF + u"```" + CRLF + CRLF + u"##### 1. 四瑕疵的法律效力：自始無效與不受拘束",
     u"· 與欲違法（受戒出罪代舉手）" + CRLF + u"```" + CRLF + CRLF +
     u"> **〔羯磨如法之界〕** 徵詢中斷而未從頭重起，屬羯磨如法之瑕疵，不屬白瑕疵。" + CRLF + CRLF +
     u"##### 1. 四瑕疵的法律效力：自始無效與不受拘束", 1),
    (u"指針・禁與欲改第一章第二節", "F2",
     u"結界、解界亦嚴禁與欲，見第一章第三節",
     u"結界、解界亦嚴禁與欲，見第一章第二節", 1),
    (u"產器・折行續行補label", "BUILD",
     u"out = ['<p class=\"%s toc-cont\"><span class=\"t\">%s</span></p>' % (cls, x.replace(\"&\", \"&amp;\"))",
     u"out = ['<p class=\"%s toc-cont\"><span class=\"t\">%s</span></p>' % (cls, (label + x).replace(\"&\", \"&amp;\"))", 1),
    (u"產器・折行末行補label", "BUILD",
     u"% (cls, last.replace(\"&\", \"&amp;\"), \".\" * dots, pg))",
     u"% (cls, (label + last).replace(\"&\", \"&amp;\"), \".\" * dots, pg))", 1),
]


def read_text(path):
    return open(path, "rb").read().decode("utf-8")


def main():
    write = "--write" in sys.argv[1:]
    texts = {k: read_text(p) for k, p in PATHS.items()}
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
        print(u"%s %-32s %s 命中 %d／預期 %d" %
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
    for key, path in PATHS.items():
        dst = os.path.join(base.BACKUP, u"w118q_" + os.path.basename(path))
        if os.path.exists(dst):
            raise SystemExit(u"備份已存在，拒絕覆寫：%s" % dst)
        shutil.copy2(path, dst)
        data = planned[key].encode("utf-8")
        if data.count(b"\n") != data.count(b"\r\n"):
            raise SystemExit(u"形制紅：%s 裸 LF" % key)
        with open(path, "wb") as fh:
            fh.write(data)
        print(u"✓ %s｜%s｜%d 行｜備份 %s" %
              (key, hashlib.sha256(data).hexdigest()[:12],
               data.count(b"\r\n") + 1, os.path.basename(dst)))


if __name__ == "__main__":
    main()
