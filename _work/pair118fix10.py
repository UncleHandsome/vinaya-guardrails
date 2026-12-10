#!/usr/bin/env python3
"""第一百一十八波第十批補丁；備份前綴 w118j_。"""
import hashlib
import os
import shutil
import sys

import pair118fix as base

sys.stdout.reconfigure(encoding="utf-8")
CRLF = "\r\n"
EDITS = [
    (u"缺席・客僧脫管不得逕列二級", "F2",
     u"* **涉性罪既遂而畏罪潛逃出界者**：該逃逸行為定性為「以身業自絕於本界管轄」。本界僧團經**三次合法傳喚送達**（送達至其歸屬道場或公告留痕）而故不到場者，僧團得召開大眾會議，依排除合理懷疑之客觀鐵證作成**「缺席事實確認」**，通報十方僧伽列為**組織防衛隔離（二級，本書之解）**，並移送世俗；**除名滅擯俟國法判決定讞，依第五章二級分流辦理**，徹底阻斷惡意脫管逃避追責之路。",
     u"* **涉性罪既遂而畏罪潛逃出界者**：該逃逸行為定性為「以身業自絕於本界管轄」。本界僧團經**三次合法傳喚送達**（送達至其歸屬道場或公告留痕）而故不到場者，僧團得召開大眾會議，依排除合理懷疑之客觀鐵證作成**「缺席事實確認」**，通報十方僧伽及歸屬道場，並移送世俗；**缺席不等於已完成當庭質證或三度反詰，不得逕列二級隔離**，即不得通報十方僧伽列為**組織防衛隔離（二級，本書之解）**。若逃逸前已完成鐵證出示、質證及三度反詰，得續議二級；否則待歸案補足程序或國法定讞後再議。**除名滅擯仍俟國法判決定讞**，徹底阻斷惡意脫管逃避追責之路。", 1),
    (u"缺席・卷二二級段去自動同級", "F2",
     u"待定讞後，再依一級辦理。若世俗判決無罪確定，或鐵證經覆核推翻，立即解除隔離、恢復法權並更正紀錄；畏罪逃逸經三次合法傳喚不到者，同此二級。",
     u"待定讞或自白後，再依一級辦理。若世俗判決無罪確定，或鐵證經覆核推翻，立即解除隔離、恢復法權並更正紀錄；畏罪逃逸經三次合法傳喚不到者，不得逕作二級；先保全證據、通知歸屬道場並移送世俗，待歸案補足質證／反詰或定讞後再議。", 1),
    (u"缺席・卷一除名嚴限段同步", "F1",
     u"無定讞者，縱有排他鐵證，亦不得宣告波羅夷滅擯；畏罪逃逸經三次合法傳喚不到者同此——先隔離，俟定讞再除名。",
     u"不自白者，縱有排他鐵證，亦不得宣告波羅夷滅擯，終身二級隔離、不除名——此為自言治之代價，本書不諱；畏罪逃逸經三次合法傳喚不到者同此——不得逕作二級，先保全證據、通知歸屬道場並移送世俗，俟歸案補足質證／反詰或定讞後再議。", 1),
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
        dst = os.path.join(base.BACKUP, u"w118j_" + os.path.basename(base.PATHS[key]))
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
