#!/usr/bin/env python3
"""第一百一十八波第四批補丁；備份前綴 w118d_。"""
import hashlib
import os
import shutil
import sys

import pair118fix as base

sys.stdout.reconfigure(encoding="utf-8")
CRLF = "\r\n"
EDITS = [
    (u"三勸・光譜表三級標本書之解", "F1",
     u"**三勸 ──► 作不見罪舉**。",
     u"**〔本書之解〕三勸（非本律法定前置） ──► 作不見罪舉**。", 1),
    (u"三勸・光譜表四級回本律", "F1",
     u"**眾中呵諫 ──► 不懺悔舉**。",
     u"**一問一答後作不懺悔舉白四羯磨（白四三羯磨非三勸）**。", 1),
    (u"三勸・程序樹標題標本書之解", "F1",
     u"#### 一、私下三勸階梯 vs 白四羯磨眾中三諫程序樹",
     u"#### 一、〔本書之解〕私下三勸 vs 本律白四眾中三諫程序樹", 1),
    (u"三勸・程序樹導言分清本律", "F1",
     u"律典針對抗拒僧團管教之行為，設有兩套不同規格的勸諫階梯，審理者必須嚴格分軌：",
     u"本書為牧養與程序之分，設兩軌；本律原文中，不見罪舉與不懺悔舉於一次問答後即作白四，惡見不捨與不受諫另有眾中訶諫程序：", 1),
    (u"三勸・程序樹軌道A去優波離", "F1",
     u"【軌道 A：不見罪與不懺悔（優波離私下三勸）】",
     u"【軌道 A：不見罪與不懺悔（本書之解：私下三勸）】", 1),
    (u"三勸・軌道A正文去優波離", "F1",
     u"1. **軌道 A（優波離私下三勸）**：專用於尋常「犯而不見罪」或『見罪而不懺悔』之個案。行者犯了具體戒條，長老依序於私下、長老前、大眾代表前給予三次反省機會；三勸不從，方得召開大會作成舉羯磨；",
     u"1. **軌道 A（本書之解：私下三勸）**：專用於尋常「犯而不見罪」或『見罪而不懺悔』之個案。行者犯了具體戒條，長老依序於私下、長老前、大眾代表前給予三次反省機會；三勸不從，方得召開大會作成舉羯磨。**本律原文於一次問答後即得作白四舉；此三步為本書牧養設計，非本律法定前置。**", 1),
    (u"輕罪救濟・佛前自誓改本律通融", "F1",
     u"* **懺悔者之救濟**：行者得轉向界內第二位清淨比丘對首發露；若界內無第二位清淨僧、或無人敢受，行者得於佛前偏露右肩、合掌自誓責心：*『我某甲比丘犯某過，今向佛發露，若見清淨比丘當如法懺悔！』* 自誓已，**當下得預清淨眾數、得聽說戒**，絕不受私人私怨之死鎖；**然此為說戒時之臨時通融，罷坐後仍須如法對首懺悔，方為究竟清淨**——「若見清淨比丘當如法懺悔」一句，正是事後補懺之約，非一誓了事。",
     u"* **懺悔者之救濟〔本律卷三十六〕**：先向界內清淨比丘對首發露；說戒時恐語旁人擾亂不成說戒者，得心念：「須罷坐已，當如法懺。」作如是已，**得暫時聽說戒，非預清淨眾數、非得受他懺**；罷坐後仍須向清淨比丘如法懺悔。若四人皆犯罪而無清淨對首者，依「一切眾僧盡犯罪」法集僧作白共懺後說戒；異住處無客清淨僧者，差二三人詣比近清淨眾發露。", 1),
    (u"偷蘭遮・三品標外部科判", "F1",
     u"依法判定為偷盜前方便之中品或上品偷蘭遮罪",
     u"依法判定為偷盜前方便之〔宗派・外部訓詁未證〕中品或上品偷蘭遮罪", 1),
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
        print(u"%s %-28s %s 命中 %d／預期 %d" %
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
        dst = os.path.join(base.BACKUP, u"w118d_" + os.path.basename(base.PATHS[key]))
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
