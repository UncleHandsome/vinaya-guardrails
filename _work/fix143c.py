# -*- coding: utf-8 -*-
"""第 143 輪・刀四〜七：平『科學之語』之約的反面——書中三處「證實／無可辯駁」之斷語。

自犯之自查：K1 立『全書不引研究、不報數據』之約甫落刀，即覆讀全書，逮三句與之正面相衝
     （L5821「以實驗數據……無可辯駁的科學註腳」・L5890「最新研究成果……全面證實」・L5758「向全人類證實」），
     又「生物學與心理學鐵則」一句以定律自居（L6026）。約既立於前，反面之語必平——
     立約而不清其反面，即成第二樁『半實半虛之宣稱』（133 輪舊例）。
"""
import io
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, "_work"))
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
import hulan_path as HP
import _simpmap as SM
import _simpdict as SD

MAP = dict(SD.MAP)
MAP.update(SM.MAP)

CUTS = [
    (u"K4・科學註腳",
     u"* 而**現代西方行為科學與認知神經科學**，則在千百年後，以實驗數據為這套古代系統提供了無可辯駁的科學註腳。",
     u"* 而**現代西方行為科學與認知神經科學**，則在千百年後為這套古代系統提供了可相參照的說法——其說有力，"
     u"卻仍是假說與實驗中的學說，不是律的證據（說詳凡例『科學之語』條）。"),
    (u"K5・全面證實",
     u"現代神經科學與認知心理學的最新研究成果，以極其驚人的方式，全面證實了佛陀兩千五百年前在律藏中所揭示的心靈運作規律：",
     u"現代神經科學與認知心理學近來的說法，與佛陀兩千五百年前在律藏中所揭示的心靈運作規律大致相合。"
     u"此下列的是**兩造的對照**，不是以實驗為律作證——律之根據，始終在律本身："),
    (u"K6・向全人類證實",
     u"森林派的現代傳奇向全人類證實：佛陀這套古代防禦體系，歷經兩千五百年風霜，其心理學功效在現代工業社會中依然精準無比、銳不可當。",
     u"森林派的現代傳奇示人一樁事實：佛陀這套古代防禦體系，歷經兩千五百年風霜，在現代工業社會中依然可用。"
     u"『可用』是現見的見證，不是一項實驗的結論。"),
    (u"K7・心理學鐵則",
     u"* **凡夫的心念見到外境誘惑就隨之奔騰，同樣是阿賴耶識種子遇緣現行的生物學與心理學鐵則！**",
     u"* **凡夫的心念見到外境誘惑就隨之奔騰，在舊說為『阿賴耶識種子遇緣現行』，在本書則讀作一條行為的規律——是緣起之法，不是實驗室之則！**"),
]

raw = io.open(HP.SRC, "rb").read()
txt = raw.decode("utf-8-sig").replace("\r\n", "\n")
bad = []
for who, a, b in CUTS:
    n = txt.count(a)
    print(u"%-14s｜錨命中 %d｜段長 %d→%d" % (who, n, len(a), len(b)))
    if n != 1:
        bad.append((who, n))
NEW = u"".join(b for _w, _a, b in CUTS)
dots = NEW.count(u"\u30fb")
simp = sorted({c for c in NEW if c in MAP})
print(u"禁形｜U+30FB %d・簡形 %d 枚：%s" % (dots, len(simp), u"".join(simp) or u"無"))
if dots or simp:
    bad.append((u"字形", u"%d/%d" % (dots, len(simp))))
for k in (u"無可辯駁", u"全面證實", u"向全人類證實", u"心理學鐵則"):
    print(u"反面掃『%s』｜未落刀前今 %d 見（落刀後須 0）" % (k, txt.count(k)))
if bad:
    print(u"校目｜病：%s，停刀" % bad)
    sys.exit(1)
print(u"校目｜俱中%s" % (u"（乾跑）" if u"--go" not in sys.argv else u""))
if u"--go" in sys.argv:
    t2 = txt
    for _w, a, b in CUTS:
        t2 = t2.replace(a, b, 1)
    left = [k for k in (u"無可辯駁的科學註腳", u"全面證實", u"向全人類證實", u"心理學鐵則") if k in t2]
    assert not left, u"反面未平：%s" % left
    out = t2.replace("\n", "\r\n").encode("utf-8")
    io.open(HP.bakpath(u"r143c"), "wb").write(raw)
    io.open(HP.SRC, "wb").write(out)
    assert io.open(HP.SRC, "rb").read() == out, u"復讀不合"
    print(u"落刀｜行 %d→%d・位元組 %d→%d" % (raw.count(b"\r\n") + 1, out.count(b"\r\n") + 1, len(raw), len(out)))
