# -*- coding: utf-8 -*-
"""第六十九波：附錄三第五節名相欄之巴利形，改掛本地《巴利律》六檔之實測。

   舊式：（Saṅghādisesa／梵 Saṅghāvaśeṣa）——學界通行之形，無本地可核。
   新式：（saṅghādisesa，513 見）——形與見次俱由語料自算，尺可覆核。
   口徑：以詞幹計（含諸格變形），故見次大於主格單數之實例；梵形不列（本地無梵本律藏）。
   用法：python -X utf8 _work/pair69pali.py [--write]
"""
import io
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F2 = os.path.join(ROOT, u"如法推尋：僧伽憲政、法權審理與修復正義.txt")
PALI_DIR = os.path.join(ROOT, u"巴利律")
PALI = u"\n".join(io.open(os.path.join(PALI_DIR, fn), encoding="utf-8",
                          errors="replace").read()
                  for fn in sorted(os.listdir(PALI_DIR)) if fn.endswith(u".txt"))

# 漢名 → 巴利詞幹
PAIRS = [(u"別住", u"parivāsa"), (u"摩那埵", u"mānatta"), (u"出罪", u"abbhāna"),
         (u"下意", u"paṭisāraṇīya"), (u"波羅夷", u"pārājika"), (u"僧殘", u"saṅghādisesa"),
         (u"偷蘭遮", u"thullaccaya"), (u"波逸提", u"pācittiya"), (u"突吉羅", u"dukkaṭa"),
         (u"布薩", u"uposatha"), (u"自恣", u"pavāraṇā"), (u"安居", u"vassa"),
         (u"羯磨", u"kamma")]
CNT = {han: PALI.count(pali) for han, pali in PAIRS}
miss = [(h, p) for h, p in PAIRS if CNT[h] < 1]
if miss:
    for h, p in miss:
        print(u"巴利語料未見：%s｜%s" % (h, p))
    raise SystemExit(1)
DICT = {h: u"%s，%d 見" % (p, CNT[h]) for h, p in PAIRS}

LS = io.open(F2, encoding="utf-8").read().replace(u"\r", u"").split(u"\n")
RX = re.compile(u"^\\| \\*\\*([^*]+)\\*\\*（[^）]*）( \\|.*)$")
out, done = [], []
for l in LS:
    m = RX.match(l)
    if m and m.group(1) in DICT:
        new = u"| **%s**（%s）%s" % (m.group(1), DICT[m.group(1)], m.group(2))
        done.append((m.group(1), new))
        out.append(new)
    else:
        out.append(l)
if len(done) != 13:
    for h, n in done:
        print(n[:96])
    raise SystemExit(u"改列 %d 行（須 13）——形制或與預期不合，不落刀" % len(done))

OLD_HDR = u"| 名相（巴／梵） | 四分 |"
NEW_HDR = u"| 名相（漢／巴利） | 四分 |"
OLD_INTRO = next((l for l in out if l.startswith(u"> 本表就本地五部語料所見之漢譯異名")), None)
NEW_INTRO = (u"> 本表就本地五部語料所見之漢譯異名，取十三組核心名相並列（今十三組）。"
             u"凡於其典實見、且確為本制之名者方列，同義之泛用語不列；未見者如實作「未見」，不以他部之文補之。"
             u"名相欄之巴利形與見次，俱依本地《巴利律》六檔自算（以詞幹計，含諸格變形，故見次大於主格之實例）；"
             u"梵形不列——本地無梵本律藏可核，不以通行之說充實證。")
OLD_NOTE = next((l for l in out if l.startswith(u"**說明**：一、四分「遮不至白衣家」")), None)
NEW_NOTE = (OLD_NOTE.rstrip(u"。")
            + u"；八、巴利形一欄乃本地律藏之實測，其見次含諸格變形，只證此形於巴利律如是行，不證其與漢譯同名同義之判釋。")

for i, l in enumerate(out):
    if l.startswith(u"| 名相（巴／梵）"):
        out[i] = l.replace(u"名相（巴／梵）", u"名相（漢／巴利）")
    elif l == OLD_INTRO:
        out[i] = NEW_INTRO
    elif l == OLD_NOTE:
        out[i] = NEW_NOTE
if sum(1 for l in out if l.startswith(u"| 名相（漢／巴利）")) != 1 \
        or out.count(NEW_INTRO) != 1 or out.count(NEW_NOTE) != 1:
    raise SystemExit(u"表頭／導言／說明之錨未各中一次")

for h, n in done:
    print(n[:100])
print(u"\n改 13 列＋表頭＋導言＋說明各一；見次俱自算")
if u"--write" not in sys.argv:
    print(u"（乾跑，未落刀）")
    raise SystemExit(0)
bak = os.path.join(ROOT, u"_archive", u"備份", u"AI清理前",
                   u"w69_如法推尋：僧伽憲政、法權審理與修復正義.txt")
io.open(bak, "w", encoding="utf-8", newline="").write(u"\r\n".join(LS))
txt = u"\r\n".join(out)
assert txt.count(u"\n") == txt.count(u"\r\n"), u"CRLF 之防破"
open(F2, "wb").write(txt.encode("utf-8"))
print(u"落刀：%d 行 → %d 行；備份 w69_" % (len(LS), len(out)))
