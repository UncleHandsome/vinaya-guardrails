# -*- coding: utf-8 -*-
"""第 132 輪：四藥面「根有俟考」如實記其範圍（並與 negchk 新立之乙帳對合）。

通讀所得（本輪）：根有之藥類已窮舉義淨可能的譯語——四種藥・時分藥・夜分藥・盡形壽藥・終身藥・
形命藥・分藥・果藥・藥有四・聽有四種・蒲闍尼・佉闍耶 凡二十六形，本地七十卷（毘奈耶五十＋尼二十）
之中俱無四名並列之句；唯「七日藥」之名見於攝頌。故面上之「俟考」須記明搜索之範圍與語料之邊界，
不令讀者誤以為已遍校一切根有文獻。
用法：python -X utf8 _work/fix132.py [--go]
"""
import io
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _simpmap
import _simpdict

import hulan_path as HP
import genyou
import propernames as PN

GO = u"--go" in sys.argv
NL = chr(13) + chr(10)
BOOK = HP.SRC
raw0 = io.open(BOOK, encoding="utf-8", newline=u"").read()
raw = raw0
LOG = []
MAP = {}
MAP.update(getattr(_simpdict, "MAP", {}))
MAP.update(getattr(_simpmap, "MAP", {}))

OLD = u"根有於本地之文未見四名並列之句，此題俟考。"
NEW = (u"根有但見「七日藥」一名，四名並列之目則於本地所收七十卷中遍搜無得——"
       u"「四種藥」「時分藥」「夜分藥」「盡形壽藥」俱 0 見；其餘部文（如《雜事》）今未入冊，"
       u"無從知其有無，故此題仍俟考。")
n = raw.count(OLD)
assert n == 1, u"錨命中 %d（宜 1）" % n

# 落刀前自證：所稱之四形，在根有語料（含尼律）須俱 0 見；「七日藥」須有見
Y = genyou.flat()
for k in [u"四種藥", u"時分藥", u"夜分藥", u"盡形壽藥", u"終身藥", u"分藥", u"果藥", u"藥有四"]:
    assert Y.count(k) == 0, u"根有有見：%s（%d 見）" % (k, Y.count(k))
assert Y.count(u"七日藥") == 7, u"七日藥之數非 7：%d" % Y.count(u"七日藥")
print(u"根有｜四形俱 0 見・七日藥 7 見・全典 %d 字" % len(Y))

raw = raw.replace(OLD, NEW)
LOG.append(u"甲・四藥面記俟考之範圍")

# 帳目對合：negchk 乙帳之片段須即新句所有之片段（兩處不可各說一套）
sys.path.insert(0, os.path.join(HP.ROOT, u"_work"))
nb = io.open(os.path.join(HP.ROOT, u"_work", "negchk.py"), encoding="utf-8", newline="\n").read()
assert u"遍搜無得" in NEW and u"遍搜無得" in nb, u"刀與帳之片段不合"

L = raw.split(NL)
line = [l for l in L if l.startswith(u"> **【五部多棱鏡·四藥")]
assert len(line) == 1
txt = line[0]
bare = re.sub(u"『[^』]*』", u"", txt)
for w in (u"raho", u"paṭicchanne", u"Manussaviggaho", u"yāvakālikaṁ", u"yāvakāle", u"nidahitvā",
          u"bhuñjati", u"sattāhakālikaṁ", u"sattāhaṁ", u"pañcamāsakaṁ", u"atirekapañcamāsakaṁ",
          u"agghanakaṁ", u"adinnaṁ"):
    bare = bare.replace(w, u"")
lat = sorted(set(re.findall(u"[A-Za-z]", bare)))
simp = sorted({c for c in txt if c in MAP})
n2, miss, un = PN.cooccur(u"巴利", txt, [])
print(u"自查｜拉丁 %s｜簡形 %s｜U+30FB %d｜專名窗 %s（未置 %d）" % (
    lat or u"無", simp or u"無", raw.count(chr(0x30FB)), miss or u"無事", un))
assert not lat and not simp and raw.count(chr(0x30FB)) == 0 and not miss

print(u"—— 目視 ——")
print(txt)
L0 = raw0.split(NL)
print(u"行 %d → %d｜B %d → %d" % (len(L0), len(L), len(raw0.encode("utf-8")), len(raw.encode("utf-8"))))
print(u"共 %d 刀" % len(LOG))
if not GO:
    print(u"（乾跑：未寫檔）")
    sys.exit(0)
bk = HP.bakpath(u"132")
io.open(bk, "wb").write(raw0.encode("utf-8"))
io.open(BOOK, "wb").write(raw.encode("utf-8"))
assert io.open(BOOK, "rb").read().decode("utf-8") == raw
print(u"已入冊｜備份 %s｜回讀全等" % os.path.relpath(bk, HP.ROOT))
