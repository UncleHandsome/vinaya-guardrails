#!/usr/bin/env python3
"""第一百一十八波第十五批補丁；備份前綴 w118o_。"""
import hashlib
import os
import shutil
import sys

import pair118fix as base

sys.stdout.reconfigure(encoding="utf-8")
CRLF = "\r\n"
EDITS = [
    (u"矩陣・第六階改非處分備查", "F2",
     u"* **第六階：第三值教誡防護（無犯而不應作·備查存檔，共 12 案）**：  ",
     u"* **第六階：無犯教誡／因緣備查（非處分，共 12 案）**：  ", 1),
    (u"算定・三步順序歸正", "F2",
     u"第一步　定本罪：以最長之罪為底（同罪以本罪），不併加。" + CRLF +
     u"第三步　減已服：行治中已服之清淨日，依修合折抵；遇本日治則清零重起。" + CRLF +
     u"第二步　加覆藏：每跨一次明相未發露，加一日；發露即止。",
     u"第一步　定本罪：以最長之罪為底（同罪以本罪），不併加。" + CRLF +
     u"第二步　加覆藏：每跨一次明相未發露，加一日；發露即止。" + CRLF +
     u"第三步　減已服：行治中已服之清淨日，依修合折抵；遇本日治則清零重起。", 1),
    (u"保密・三條改四條", "F2",
     u"* **保密特權之法定排除（三條界線）**：為免保密之制淪為包庇現在進行式傷害之自蔽之窟，特設三條剛性例外：",
     u"* **保密特權之法定排除（四條界線）**：為免保密之制淪為包庇現在進行式傷害之自蔽之窟，特設四條剛性例外：", 1),
    (u"案例51・四載體正名賊伴道行", "F2",
     u"〔案例 51〕私度關逃稅",
     u"〔案例 51〕與賊伴共期道行", 4),
    (u"案例36・罪處所改故妄語", "F2",
     u"僧團與之罪處所羯磨；『推定不得創極刑』之標竿被告",
     u"犯故妄語，波逸提；『推定不得創極刑』之標竿被告", 1),
    (u"案例48・補屏處露地分支", "F2",
     u"若比丘，在食家中有寶強安坐者，波逸提。』」 |",
     u"若比丘，在食家中有寶強安坐者，波逸提。』」<br>**〔同案分支〕** 本卡錄「食家中有寶強安坐」；附錄一另列「屏處坐」與「露地坐」，同出迦留陀夷系列，分支不另增案號。 |", 1),
    (u"案例67・補堅牢分支", "F2",
     u"除為守護故，尸叉罽賴尼。』」 |",
     u"除為守護故，尸叉罽賴尼。』」<br>**〔同案二支〕** 本卡錄「為守護故止宿」；附錄一另列「為堅牢故藏財物」，同案兩支。 |", 1),
    (u"癡軸・案例91移出並改實數", "F2",
     u"##### 3. 【癡心所】（無明、散亂、放逸、盲從、事實差誤，共 26 案；含分支共 27 條目）",
     u"##### 3. 【癡心所】（無明、散亂、放逸、盲從、事實差誤，共 25 案；含分支共 26 條目）", 1),
    (u"癡軸・刪案例91不犯例", "F2",
     u"〔案例 91〕高勝受託遺產裁量偏差、",
     u"", 1),
    (u"81A・名相摘要改前二還鞘", "F2",
     u"其子三拔劍三還鞘，二王終得和解",
     u"其子三拔劍，前二還鞘，第三未落刀，二王終得和解", 1),
    (u"鏡卡・產尼差伴正名部派之卡", "F2",
     u"#### 【部派之鏡・產尼差伴】",
     u"#### 【部派之卡・產尼差伴】", 1),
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
        dst = os.path.join(base.BACKUP, u"w118o_" + os.path.basename(base.PATHS[key]))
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
