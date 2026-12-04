#!/usr/bin/env python3
"""第一百一十八波第十八批補丁；備份前綴 w118r_。"""
import hashlib
import os
import shutil
import sys

import pair118fix as base

sys.stdout.reconfigure(encoding="utf-8")
CRLF = "\r\n"
EDITS = [
    (u"舍羅・十款改本律十款", "F2",
     u"#### 二、十不如法捉舍羅（法定廢票清單）",
     u"#### 二、十不如法捉舍羅（本律十款）", 1),
    (u"舍羅・不創逐票廢除法", "F2",
     u"律典窮盡列舉了十種「非法投出的選票」。凡符合下列情事之一者，其所捉之舍羅（選票）**在法律上定為絕對廢票，自始不計入有效表決票數**：",
     u"本律列十種不如法捉舍羅；其法律效果依羯磨整體判斷，本書不另創逐票廢除法則：", 1),
    (u"覆藏・器形標本書之解", "F2",
     u"#### 三、覆藏行舍羅（不記名秘密投票）之避險技術",
     u"#### 三、覆藏行舍羅（不記名秘密投票）之避險技術" + CRLF +
     u"> **〔本書之解〕** 下述布帛、秘密取籌與威權遮斷為本書操作推演；本律只明「應覆藏行舍羅」，不詳此器形。", 1),
    (u"舍羅・第二章圖示去事前禁籌", "F2",
     u"【三大表決形式】                                【投票安全閥與廢票清單】" + CRLF +
     u"· 顯露行舍羅（公開舉手）                        · ★ 知非法比丘多，絕對嚴禁發籌！" + CRLF +
     u"· 覆藏行舍羅（布帛覆箱·秘密投票）              · 十不如法廢票：知非法而投、" + CRLF +
     u"· 就耳語行舍羅（屏處一對一徵詢）                  欲令僧破而投、盲從師門而投自始無效！",
     u"【三大表決形式】                                【計票後如法少數之處置】" + CRLF +
     u"· 顯露行舍羅（公開舉手）                        · 作亂而起去，遣信求援" + CRLF +
     u"· 覆藏行舍羅（布帛覆箱·秘密投票）              · 十不如法＋現代風險擇要" + CRLF +
     u"· 就耳語行舍羅（屏處一對一徵詢）                  不依本律逐票創設廢除法", 1),
    (u"王子無畏・治病問答歸本律", "F2",
     u"> **〔文獻之界〕** 舊稿作「若為治病故，以男根著彼女人口中含，不犯耶？佛言：波羅夷」，此問答本地《四分律》六十卷無文，乃擬問；今改引本律王子無畏案。十誦律有「為治病故」出精仍結僧殘之文，可參，然非口行婬，不可混引。",
     u"> **〔文獻之界〕** 本律卷五十五調部實有「若為治病故，以男根著彼女人口中含，不犯耶？佛言：波羅夷」；王子無畏案亦明治病含之與病愈行婬為兩事。十誦律另有為治病出精結僧殘之文，非口行婬，不可混引。", 1),
    (u"專題13・標題改餘語與觸惱", "F2",
     u"#### 〔專題 13〕妄作異語惱他：以言語抗拒程序之獨立罪名",
     u"#### 〔專題 13〕餘語與觸惱：以言語抗拒程序之獨立罪名", 1),
    (u"專題13・先餘語後觸惱", "F2",
     u"* **事相要義**：闡陀比丘受僧白作「觸惱」之名後，仍作餘語——「汝向誰說？為說何事？為論何理？為我說為餘人說？我不見此罪！」——於布薩與公堂中藉言語打岔、否認與反咬，使羯磨不成。",
     u"* **事相要義**：闡陀比丘先作餘語——「汝向誰說？為說何事？為論何理？為我說為餘人說？我不見此罪！」；經僧白制後復觸惱眾僧——喚來不來、不喚來便來、應起不起、不應起便起、應語不語、不應語便語。兩階段先後有別，皆以言語抗拒程序。", 1),
    (u"專題13・文獻界改兩階段", "F2",
     u"> **〔文獻之界〕** 舊引「若比丘妄作異語惱他者，波逸提」，實為**比丘尼戒第十二條**之文（卷二十二）；比丘戒同條（卷十一至二十一·第十二條）正作「餘語」，以白前白後分結突吉羅、波逸提。二者條號同而文異，不可混引。",
     u"> **〔文獻之界〕** 本律卷十一至二十一卷段同一因緣先制「餘語」（白前突吉羅、白後波逸提），後制「妄作異語惱他」（觸惱，白前突吉羅、白後波逸提）；比丘尼戒同條另有同名戒，不可混引。", 1),
    (u"專題13・總表標題同步", "F2",
     u"| **〔專題 13〕餘語惱他** |",
     u"| **〔專題 13〕餘語與觸惱** |", 1),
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
    for key in ("F1", "F2"):
        dst = os.path.join(base.BACKUP, u"w118r_" + os.path.basename(base.PATHS[key]))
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
