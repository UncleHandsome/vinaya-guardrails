# -*- coding: utf-8 -*-
"""裁決令乙部（護欄）落刀：B2・B3・B4・B6。B1・B5・B7・B9 為 no-op；B8 另判（見報告）。"""
import io
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BOOK = os.path.join(ROOT, u"佛陀的護欄 四分律比丘與比丘尼戒的行為心理學解析.txt")
BAK = os.path.join(ROOT, "_archive", u"備份", u"AI清理前")
NL = chr(13) + chr(10)
P = chr(10) + chr(10)
WRITE = "--write" in sys.argv

B2 = (u"> **〔本書之解・小小戒之真際〕** 佛許捨小小戒，非教人放逸，乃為正法預留呼吸之窗。"
      u"大迦葉於五百結集責阿難不問其目，非不知慈悲，乃憂末世凡夫藉口『微細』而蠶食性戒之體。"
      u"聖者一唱一和，一立綱紀、一存生機：不知小小戒之可捨，法必僵死；不守不可捨之底線，法必崩解。"
      u"規矩是鐵，慈悲是血，二者合而為活法。")
B3 = (u"〔本書之解・清規與戒律之分層〕 印度毘奈耶為千古不變之底層架構（內核不可減），"
      u"唐宋百丈清規為因時制宜之外圍插件（應物無窮）。以插件護內核，方有叢林千年之常青。")
B4 = (u"> **【研讀提撕：大醫視疾，直照心垢】** 此處律文直切生理細微，非涉猥褻，"
      u"乃如來破除隱蔽自欺之法刃。心存敬畏，不生獵奇，觀者當自護清淨。")
B6 = (u"**（案例條次之序）** 本書案例引述學處條號，依事件發動之因果時序為序，"
      u"不以條文序號之升冪為限。")


def main():
    lines = io.open(BOOK, "rb").read().decode("utf-8-sig").replace(NL, chr(10)).split(chr(10))
    # B2：立法辯證圖之後（該圖 fence 之閉柵之後）
    k = [i for i, l in enumerate(lines) if u"【佛陀與大迦葉的立法辯證模型】" in l]
    if len(k) != 1:
        raise SystemExit(u"✗ B2 錨 %d" % len(k))
    j = k[0]
    while not lines[j].startswith(u"```"):
        j += 1
    lines[j + 1:j + 1] = B2.split(chr(10)) + [u""]
    print(u"  B2 L%d（圖後）" % (j + 2))
    # B4：第十四章第一節之前
    k = [i for i, l in enumerate(lines) if l.startswith(u"### 一、 告別野性荒原")]
    if len(k) != 1:
        raise SystemExit(u"✗ B4 錨 %d" % len(k))
    lines[k[0]:k[0]] = B4.split(chr(10)) + [u""]
    print(u"  B4 L%d" % (k[0] + 1))
    # B3：百丈清規一段之後
    k = [i for i, l in enumerate(lines) if u"第二重輔助護欄" in l]
    if len(k) != 1:
        raise SystemExit(u"✗ B3 錨 %d" % len(k))
    lines[k[0] + 1:k[0] + 1] = [u""] + B3.split(chr(10))
    print(u"  B3 L%d" % (k[0] + 2))
    # B6：凡例用字一例之後
    k = [i for i, l in enumerate(lines) if l.startswith(u"**（用字一例）")]
    if len(k) != 1:
        raise SystemExit(u"✗ B6 錨 %d" % len(k))
    lines[k[0] + 1:k[0] + 1] = [u""] + B6.split(chr(10))
    print(u"  B6 L%d" % (k[0] + 2))
    if not WRITE:
        print(u"（試跑）")
        return
    bak = os.path.join(BAK, os.path.basename(BOOK) + u".aq3")
    if not os.path.exists(bak):
        io.open(bak, "wb").write(io.open(BOOK, "rb").read())
    data = NL.join(lines).encode("utf-8")
    assert data.count(b"\n") == data.count(b"\r\n"), u"裸 LF"
    io.open(BOOK, "wb").write(data)
    print(u"已落盤：%d 行" % len(lines))


main()
