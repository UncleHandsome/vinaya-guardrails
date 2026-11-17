# -*- coding: utf-8 -*-
"""第 182 輪・修刀丁二：動線之自報數歸實（法源＝mapchk 自口，不由我猜）。

刀丁補兩卡後，導言宣稱「十線共八十一行，點名五十八案」已舊；mapchk「導言行案宣稱」軸当场紅。
數不手打：本刀跑 `_work/mapchk.py`，取其自印之「實 N 行・M 案」回填正文——一有改表，尺驚，刀亦只搬尺之數。
"""
import os as _hp_os
import sys as _hp_sys

_ROOT = _hp_os.path.dirname(_hp_os.path.dirname(_hp_os.path.abspath(__file__)))
_hp_sys.path.insert(0, _ROOT)
_hp_sys.path.insert(1, _hp_os.path.join(_ROOT, "_work"))
import hulan_path as HP
import io
import os
import re
import sys
import hashlib
import subprocess

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
GO = u"--go" in sys.argv
NL = u"\r\n"
CN = u"零一二三四五六七八九"


def cnum(n):
    """阿拉伯→漢字（百以內，與正文成例同：八十三・五十九）。"""
    if n < 10:
        return CN[n]
    if n < 20:
        return u"十" + (CN[n - 10] if n > 10 else u"")
    h, r = divmod(n, 10)
    return CN[h] + u"十" + (CN[r] if r else u"")


out = subprocess.run([sys.executable, u"-X", u"utf8",
                      os.path.join(_ROOT, u"_work", u"mapchk.py")],
                     capture_output=True, text=True, encoding=u"utf-8", errors=u"replace")
m = re.search(u"稱 (\\d+) 行・(\\d+) 案｜實 (\\d+) 行・(\\d+) 案", out.stdout)
if not m:
    print(u"mapchk 今無不符（或口徑變）｜其末行：%s" % (out.stdout.strip().split(chr(10))[-1:]))
    for ln in out.stdout.split(chr(10)):
        if u"管轄" in ln:
            print(u"   %s" % ln[:160])
    raise SystemExit(u"不再紅則不必改——先核是否已有人改過")
rows, cases = int(m.group(3)), int(m.group(4))
print(u"尺口｜稱 %s 行・%s 案 → 實 %s 行・%s 案" % (m.group(1), m.group(2), rows, cases))

raw = io.open(HP.SRC, "rb").read()
txt = raw.decode("utf-8-sig")
CUTS = [(u"丁二・十線自報之數由尺回填",
         u"十線共%s行，點名%s案" % (cnum(int(m.group(1))), cnum(int(m.group(2)))),
         u"十線共%s行，點名%s案" % (cnum(rows), cnum(cases)))]
bad = 0
for tag, a, _b in CUTS:
    n = txt.count(a)
    if n != 1:
        bad += 1
    print(u"【%s】命中 %d" % (tag, n))
assert bad == 0, u"有刀不中，未寫檔"
if not GO:
    print(u"（試跑，未寫檔）")
    sys.exit(0)
bk = HP.bakpath(u"r182d2")
io.open(bk, "wb").write(raw)
for tag, a, b in CUTS:
    txt = txt.replace(a, b, 1)
L2 = txt.split(NL)
assert txt.count(u"\r") == len(L2) - 1 == txt.count(u"\n"), u"CRLF 自證失敗"
body = txt.encode("utf-8")
if raw.startswith(b"\xef\xbb\xbf"):
    body = b"\xef\xbb\xbf" + body
io.open(HP.SRC, "wb").write(body)
assert io.open(HP.SRC, "rb").read() == body, u"回讀不合"
print(u"【書】%d 行｜%d B｜sha %s｜備檔 %s" % (
    len(L2), len(body), hashlib.sha256(body).hexdigest()[:12], os.path.basename(bk)))
chk = subprocess.run([sys.executable, u"-X", u"utf8",
                      os.path.join(_ROOT, u"_work", u"mapchk.py")],
                     capture_output=True, text=True, encoding=u"utf-8", errors=u"replace")
tail = [s for s in chk.stdout.split(chr(10)) if u"判" in s][-2:]
print(u"覆量｜mapchk：%s" % u" ／ ".join(x[:120] for x in tail))
print(u"      rc=%d" % chk.returncode)
