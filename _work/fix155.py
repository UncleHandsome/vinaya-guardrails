# -*- coding: utf-8 -*-
"""第 155 輪・寬管轄所漏之三句（三刀）。

來源：negchk 丙目以 DOM3×NEG3 取句，155 以寬表（域詞 38×否定語 40）覆掃全書散文，
     得其管轄之外尚有 21 句稱典據之有無；逐句向語料量之，得實病三：
   一、L5981 稱『邪定』『狂慧』『乾慧』三形在六典俱 0 見——邪定於根有卷三十二實有一見（餘二形俱 0，誠）；
   二、L768 稱『十二年』六見「分屬」四事——唯覆五見，第六見（重閣堂聽十二年經營）無著；
   三、L88 稱三形「在本書凡 0 見」——三形即見於本款自身（全書他處實 0 見），宣稱未除自舉。
餘十八句：屬書之自制形制（凡例・地圖之例）、屬他典自限（未及逐覆・原文未收）、或已在甲乙兩帳者，如實不取。
用法：python -X utf8 _work/fix155.py [--go]
"""
import io
import os
import sys
import hashlib

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, u"_work"))
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
import hulan_path as HP  # noqa: E402
import _simpdict as SD  # noqa: E402
try:
    import _simpmap as SM
except Exception:
    SM = None
MAP = dict(SD.MAP)
if SM is not None:
    MAP.update(SM.MAP)
EYEBALL = u"后台干里据托沉坚"  # 一簡多繁／字典盲點之盯形，命中即目驗（面・服屬正字，不列）
CR = chr(13) + chr(10)

CUTS = [
    (u"一・六典俱 0 見",
     u"『邪定』『狂慧』『乾慧』三形在本地六典語料俱 0 見",
     u"『狂慧』『乾慧』二形在本地六典語料俱 0 見，『邪定』唯根有卷三十二一見"
     u"（其文勸於諸有情常生悲愍、遠離邪定），與此處無戒之定無涉"),
    (u"二・十二年六見",
     u"（本律之『十二年』六見，分屬定光如來放光、婆羅門祠祀、長者婦與波羅殊提王之病，與結戒無涉）",
     u"（本律之『十二年』六見：定光如來放光一、二婆羅門之祠祀二、長者婦與波羅殊提王之久病二、"
     u"重閣堂聽之經營一，六者皆與結戒無涉）"),
    (u"三・凡例之自舉",
     u"（『研究顯示』『實驗證明』『統計顯示』諸形在本書凡 0 見）",
     u"（『研究顯示』『實驗證明』『統計顯示』諸形，除本款自舉之外全書 0 見）"),
]

GO = u"--go" in sys.argv[1:]
raw = io.open(HP.SRC, encoding="utf-8", newline=u"").read()
L = raw.split(CR)
N0 = len(L)
print(u"【起】%s 行・%d B・sha %s" % (N0, len(raw.encode("utf-8")),
                                    hashlib.sha256(raw.encode("utf-8")).hexdigest()[:12]))
touched = []
for tag, old, new in CUTS:
    idx = [i for i, l in enumerate(L) if old in l]
    assert len(idx) == 1, u"%s：錨非唯一 %s" % (tag, idx)
    L[idx[0]] = L[idx[0]].replace(old, new)
    touched.append(idx[0])
    print(u"【%s】L%d｜%d 字→%d 字" % (tag, idx[0] + 1, len(old), len(new)))
    print(u"      新：%s" % new)

out = CR.join(L)
assert out.count(chr(13)) == len(L) - 1 == out.count(chr(10)), u"CRLF 形制不合"
old0 = raw.split(CR)
bad = []
for i, l in enumerate(L):
    if i not in touched and l != old0[i]:
        bad.append(u"意外之改 L%d" % (i + 1))
for i in touched:
    if L[i].count(u"**") % 2:
        bad.append(u"粗體奇數 L%d" % (i + 1))
    for ch in sorted({c for c in L[i] if c in MAP or c in EYEBALL}):
        bad.append(u"簡形或盯形 U+%04X %s（L%d）" % (ord(ch), ch, i + 1))
    if u"︰" in L[i] or u"锟" in L[i]:
        bad.append(u"怪字符 L%d" % (i + 1))
print(u"【檢】病 %d 事｜%s" % (len(bad), u"・".join(bad) if bad else u"無"))
assert not bad
if not GO:
    print(u"（乾跑・未寫檔）")
    sys.exit(0)
BK = HP.bakpath(u"r155")
io.open(BK, "wb").write(raw.encode("utf-8"))
io.open(HP.SRC, "wb").write(out.encode("utf-8"))
assert io.open(HP.SRC, encoding="utf-8", newline=u"").read() == out
print(u"【入冊】備份 %s・%s 行・%d B・sha %s" % (
    os.path.basename(BK), len(L), len(out.encode("utf-8")),
    hashlib.sha256(out.encode("utf-8")).hexdigest()[:12]))
