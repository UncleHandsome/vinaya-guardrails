# -*- coding: utf-8 -*-
"""第 203 輪 F 案（補 B 漏網）：四處貶抑詞。

用法：python -X utf8 _work/hl203fix_f.py [--go]
"""
import io
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
import hulan_path as HP  # noqa: E402

GO = u"--go" in sys.argv
L = io.open(HP.SRC, encoding="utf-8", newline="").read().split(u"\r\n")

E = [
    (4426, u"世俗淺薄之人常以為", u"輕率言之者常以為"),
    (4456, u"所有平庸誤讀", u"常見誤解"),
    (4753, u"有些人讀到此處，會產生狹隘的道德潔癖，甚至心生輕蔑，認為這些條文繁瑣不堪。**這恰恰暴露了世俗道德家的虛偽與軟弱。**",
     u"有些人讀到此處，會產生狹隘的道德潔癖，甚至心生輕蔑，認為這些條文繁瑣不堪。**這種讀法忽略了戒條背後的制意與護生考量。**"),
    (6034, u"既可笑，又可悲。", u"既不切實際，也無助於調心。"),
]

bad = []
for ln, old, new in E:
    s = L[ln - 1]
    base = s.rstrip(u" ")
    c = base.count(old) if old == base else s.count(old)
    if c != 1:
        bad.append((ln, u"錨點 %d 見：%s" % (c, old[:44])))
if bad:
    print(u"✗ 錨點不合 %d 處：" % len(bad))
    for x in bad:
        print(u"  L%s｜%s" % x)
    sys.exit(1)

print(u"F 案 %d 處｜乾跑：" % len(E))
for ln, old, new in E:
    print(u"L%-5d 舊｜%s" % (ln, old[:70]))
    print(u"      新｜%s" % new[:70])
if not GO:
    print(u"（未加 --go，未寫檔）")
    sys.exit(0)

bak = HP.bakpath("203f")
io.open(bak, "wb").write(io.open(HP.SRC, "rb").read())
for ln, old, new in E:
    s = L[ln - 1]
    base = s.rstrip(u" ")
    L[ln - 1] = (new + s[len(base):]) if old == base else s.replace(old, new, 1)
out = u"\r\n".join(L)
assert out.count(u"\r") == len(L) - 1 == out.count(u"\n"), u"形制不合"
io.open(HP.SRC, "wb").write(out.encode("utf-8"))
print(u"✓ 已寫入 %d 處｜備份 %s" % (len(E), bak))
print(u"形制｜行 %d・CR %d・LF %d" % (len(L), out.count(u"\r"), out.count(u"\n")))
