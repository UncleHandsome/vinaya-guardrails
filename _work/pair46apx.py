# -*- coding: utf-8 -*-
"""第卅六波・附錄三人名表之隨動（補兩列・改一列）。

公約：本表之梵巴欄須有據始得掛——善現龍王・長生王・羈連四比丘三名，本地律文唯漢譯，
梵巴無據，故不虛掛（其卡文自在正文，檢索有徑）；今唯補『蘇卑』與『欝鞞羅迦葉』兩列
（巴利之形乃律藏通例），並就『賓頭盧』一行補其現神足之新卡。
用法：python -X utf8 _work/pair46apx.py [--write]
"""
import io
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F2 = os.path.join(ROOT, u"如法推尋：僧伽憲政、法權審理與修復正義.txt")
BAK = os.path.join(ROOT, "_archive", u"備份", u"AI清理前")
NL = chr(13) + chr(10)
WRITE = "--write" in sys.argv

OLD_PIN = (u"| **賓頭盧** | 賓頭盧頗羅墮 | Piṇḍola Bhāradvāja | "
           u"獅子吼第一；為救國王免墮無間地獄起迎失位之聖者 |")
NEW_PIN = (u"| **賓頭盧** | 賓頭盧頗羅墮 | Piṇḍola Bhāradvāja | "
           u"獅子吼第一；為救國王免墮無間地獄起迎失位之聖者，"
           u"又合石騰空取旃檀鉢、於白衣前現神足而被呵（〔案例 87〕〔案卷 82A〕） |")
ROWS = [
    (u"| **般陀** |", [
        u"| **蘇卑** | 蘇卑優婆私 | Suppiyā | 虔信之女居士；恐病比丘失肉退道，自割髀肉令婢煮供，"
        u"佛呵『不自苦痛，亦不惱彼』，因立食人肉之禁（〔案例 70〕〔案卷 70A〕） |",
        u"| **欝鞞羅迦葉** | 優留頻螺迦葉 | Uruvelā-Kassapa | 拜火教主，自謂得阿羅漢；"
        u"佛於其石室累現神異而彼屢起『不如我得阿羅漢』之念，終當面戳破慢心，率五百弟子投誠（〔案卷 96A〕） |",
    ]),
]


def main():
    s = io.open(F2, "rb").read().decode("utf-8-sig").replace(NL, chr(10))
    if s.count(OLD_PIN) != 1:
        raise SystemExit(u"✗ 賓頭盧行之錨命中 %d" % s.count(OLD_PIN))
    s = s.replace(OLD_PIN, NEW_PIN)
    print(u"  改 賓頭盧 一行 ✓")
    for anchor, adds in ROWS:
        n = s.count(anchor)
        if n != 1:
            raise SystemExit(u"✗ 插入錨 %s 命中 %d" % (anchor, n))
        head = [x for x in s.split(chr(10)) if x.startswith(anchor)][0]
        s = s.replace(head + chr(10), head + chr(10) + chr(10).join(adds) + chr(10))
        print(u"  補 %d 列（於 %s 之前）✓" % (len(adds), anchor))
    if not WRITE:
        print(u"（試跑）")
        return
    dst = os.path.join(BAK, os.path.basename(F2) + u".a46apx")
    if not os.path.exists(dst):
        io.open(dst, "wb").write(io.open(F2, "rb").read())
    lines = s.split(chr(10))
    out = NL.join(lines).encode("utf-8")
    assert out.count(b"\n") == out.count(b"\r\n"), u"裸 LF"
    io.open(F2, "wb").write(out)
    print(u"已落盤：%d 行" % len(lines))


main()
