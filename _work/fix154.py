# -*- coding: utf-8 -*-
"""第 154 輪・附錄落點之復（一刀一器一帳）。

假設實驗（_work/_r154_a.py）已證：產生器之書中索引只認『逐號列舉』，
「第1、3〜18條」與「第1條、第3條乃至第18條」皆不收——故 152 之標題簡寫一落，
尼三十捨墮第4〜17號在附錄即成『－』（書身自稱『此十八條之深解已全數備於第七章』，
今指無落點，是自相矛盾）。
本輪三事：
  一、L4543 標題改回逐號列舉（保留 152 之正：十七條在連誦之段、第二十七條別起）；
  二、gen_appendix 之通數句：『律於尼犍度多但云如前』→『律於尼端之文多但云如前』
      （152 已證其文在 22-30 檔尼端戒文，非犍度；153 曾試改而回退，此次連器同改）；
  三、negchk 丙帳之片段同改（帳與書須同辭，否則尺紅——紅得對）。
附錄入書另以 gen_appendix --go ＋ append_appendix --refresh --go 二器完成，不手打。
用法：python -X utf8 _work/fix154.py [--go]
"""
import io
import os
import re
import sys
import hashlib

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, u"_work"))
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
import hulan_path as HP
import _tk
import _simpdict as SD
try:
    import _simpmap as SM
except Exception:
    SM = None
MAP = dict(SD.MAP)
if SM is not None:
    MAP.update(SM.MAP)
CR = chr(13) + chr(10)

HEAD_OLD = u"#### （三） 十七條在連誦之段，第二十七條別起（尼捨墮第1、3〜18條）"
HEAD_NEW = (u"#### （三） 十七條在連誦之段，第二十七條別起（尼捨墮第1、3、4、5、6、7、"
            u"8、9、10、11條，第12、13、14、15、16、17、18條）")
GEN_OLD = u"此三者律於尼犍度多但云如前"
GEN_NEW = u"此三者律於尼端之文多但云如前"
LED_OLD = u"律於尼犍度多但云如前"
LED_NEW = u"律於尼端之文多但云如前"

GO = u"--go" in sys.argv[1:]
raw = io.open(HP.SRC, encoding="utf-8", newline=u"").read()
L = raw.split(CR)
N0 = len(L)
print(u"【起】%s 行・%d B・sha %s" % (N0, len(raw.encode("utf-8")),
                                     hashlib.sha256(raw.encode("utf-8")).hexdigest()[:12]))
idx = [i for i, l in enumerate(L) if HEAD_OLD in l]
assert len(idx) == 1, u"標題錨非唯一：%s" % idx
L[idx[0]] = HEAD_NEW
print(u"【一・標題】L%d 改逐號列舉（%d 字）" % (idx[0] + 1, len(HEAD_NEW)))

for rel, a, b, want in ((u"_work/gen_appendix.py", GEN_OLD, GEN_NEW, 1),
                        (u"_work/negchk.py", LED_OLD, LED_NEW, 1)):
    p = os.path.join(ROOT, rel.replace("/", os.sep))
    t = io.open(p, encoding="utf-8").read()
    c = t.count(a) + t.count(b)
    assert c == want, u"%s：錨見 %d 處（應 %d）" % (rel, c, want)
    if t.count(a):
        io.open(p, "wb").write(t.replace(a, b).encode("utf-8"))
        print(u"【二・器】%s｜已改" % rel)
    else:
        print(u"【二・器】%s｜已是新形（不重複改）" % rel)

out = (CR).join(L)
assert out.count(chr(13)) == len(L) - 1 == out.count(chr(10)), u"CRLF 形制不合"
newL = out.split(CR)
bad = []
for i, l in enumerate(newL, 1):
    if i <= N0 and l != L[i - 1] and i != idx[0] + 1:
        bad.append(u"意外之改 L%d" % i)
if newL[idx[0]].count(u"**") % 2:
    bad.append(u"粗體奇數")
for ch in sorted(set(c for c in HEAD_NEW if c in MAP)):
    bad.append(u"簡形 U+%04X %s" % (ord(ch), ch))
if u"\u30fb" in HEAD_NEW:
    bad.append(u"U+30FB")
print(u"【檢】病 %d 事｜%s" % (len(bad), u"・".join(bad) or u"無"))
assert not bad
if not GO:
    print(u"（乾跑・未寫檔）\n新標題：%s" % HEAD_NEW)
    sys.exit(0)
BK = HP.bakpath(u"r154")
io.open(BK, "wb").write(raw.encode("utf-8"))
io.open(HP.SRC, "wb").write(out.encode("utf-8"))
assert io.open(HP.SRC, encoding="utf-8", newline=u"").read() == out
print(u"【入冊】備份 %s・%s 行・%d B・sha %s" % (os.path.basename(BK), len(newL),
      len(out.encode("utf-8")), hashlib.sha256(out.encode("utf-8")).hexdigest()[:12]))
