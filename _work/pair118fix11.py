#!/usr/bin/env python3
"""第一百一十八波第十一批補丁；備份前綴 w118k_。"""
import hashlib
import os
import shutil
import sys

import pair118fix as base

sys.stdout.reconfigure(encoding="utf-8")
CRLF = "\r\n"
EDITS = [
    (u"五逆・卷首宣言四分層", "F2",
     u"淫行、奪命、重盜滿五錢離處、大妄語四根本性罪既遂，及佛世破法輪僧顛覆法統之極限逆反，**構成不可動搖之客觀結果防線（正理五）**。此等重罪對僧團出世體質與世間信心造成不可逆毀滅，**一律排除慈悲利他動機與緊急避險抗辯，戒體於法界當場崩解自壞**。過往之建廟功勛不相抵銷，修行證量不予折抵，僧團依法召開白四羯磨確認事實，除名滅擯。（業道五逆與律制四波羅夷／僧殘，分層而判；破法輪僧不列為第五波羅夷。）",
     u"淫行、奪命、重盜滿五錢離處、大妄語四根本性罪既遂，**構成不可動搖之客觀結果防線（正理五）**；佛世破僧之五逆業道亦屬不可逆底線，但其律制罪名與身分處分依十三難及卷四僧殘分別處理，不列第五波羅夷。四根本性罪之戒體自壞與破僧之業道判定不混為一罪；慈悲利他動機與緊急避險抗辯仍受正理五限制。過往之建廟功勛不相抵銷，修行證量不予折抵；僧團依各該律制召開羯磨處理。", 1),
    (u"五逆・十三難節標改業道", "F2",
     u"#### 一、五逆無間重罪（五事·神識創傷）",
     u"#### 一、五逆無間重罪（五事·業道判定）", 1),
    (u"五逆・現職情境分流", "F2",
     u"* **情境 B（現職僧人違犯·二級分流）**：現職比丘若於出家期間犯下五逆或性罪，其戒體於表業成辦之剎那已崩解自壞；然僧團**不得自判其罪**，唯分二級處置——",
     u"* **情境 B（現職僧人違犯·二級分流）**：現職比丘若犯四波羅夷，本書判其戒體自壞；另犯五逆者，本書判其業道無間，身分處分依相應律制，二者不混。然僧團**不得自判其罪**，唯分二級處置——", 1),
    (u"五逆・章導案名分層", "F2",
     u"> 一為佛世提婆達多五法破僧五逆極刑案；  ",
     u"> 一為佛世提婆達多五法破僧之五逆業道與律制分層案；  ", 1),
    (u"五逆・制度案卷標題分層", "F2",
     u"### 【制度案卷 23】提婆達多五法破僧：極端苦行口號下的政治叛亂與五逆無間極刑案",
     u"### 【制度案卷 23】提婆達多五法破僧：極端苦行口號下的政治叛亂與五逆業道分層案", 1),
    (u"五逆・案卡衝突性質改業道", "F2",
     u"（衝突性質：意識形態民粹 ╳ 另立說法統攝 ╳ 五逆無間極刑）",
     u"（衝突性質：意識形態民粹 ╳ 另立說法統攝 ╳ 五逆業道）", 1),
    (u"五逆・盲從者阻卻語歸真", "F2",
     u"阻卻五逆極刑。",
     u"阻卻五逆業道。", 1),
    (u"五逆・判決主文分層", "F2",
     u"宣告提婆達多犯出佛身血、破法輪僧二重大無間罪，戒體自壞，**執行宣告性滅擯除名，永不共住**；",
     u"宣告提婆達多犯出佛身血、破僧，本書判二事屬五逆業道；律制上依十三難破僧，**執行宣告性滅擯除名，永不共住**；", 1),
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
        dst = os.path.join(base.BACKUP, u"w118k_" + os.path.basename(base.PATHS[key]))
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
