# -*- coding: utf-8 -*-
"""第 200 輪記事覆核（唯讀；--final 另查 git、待推數與 scratch 清場）。"""
import hashlib
import io
import os
import subprocess
import sys

_R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
for _p in (_R, os.path.join(_R, u"_work")):
    if _p not in sys.path:
        sys.path.insert(0, _p)
import hulan_path as HP
import hulan_shape as HS
import hlpara
import hlregister
import chongzhi as CZ
import gen_appendix as G
import ruleformchk as RF

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
NL = chr(13) + chr(10)
FINAL = u"--final" in sys.argv
MEM = r"C:\Users\lionc\.qoder\projects\C--Users-lionc-OneDrive-----------------\memory"
OK, BAD = [], []


def chk(tag, cond, detail=u""):
    (OK if cond else BAD).append(tag)
    print(u"  %s %s｜%s" % (u"✓" if cond else u"✗", tag, detail))


raw = io.open(HP.SRC, u"rb").read()
T = raw.decode("utf-8")
L = T.split(NL)
apx = hlpara.apx_of(L)
cen = hlpara.census(L, apx)
sha = hashlib.sha256(raw).hexdigest()
chk(u"正本形制", len(raw) == 921438 and sha.startswith(u"e7160d9dacd8")
    and len(L) == HS.EXPECTED_LINES and apx + 1 == HS.EXPECTED_APX
    and len(L) - apx == HS.EXPECTED_APX_LINES and len(cen) == HS.EXPECTED_PARAS,
    u"%d B・sha %s・%d 行・附錄 L%d／%d" % (len(raw), sha[:12], len(L), apx + 1, len(L) - apx))
xue = G.rules_of(G.corpus(u"11-21"), u"百眾學法", u"學法", 100)
rows, acct = CZ.table()
tj, zy = hlregister.scan(HP.SRC)
rf = RF.scan(L)
chk(u"四器今態", len(xue) == 100 and len(rows) == 73 and len(tj) == 11 and len(zy) == 20
    and len(rf) == 31 and not [r for r in rf if any(k in r[4] for k in (u"語料無據", u"重制漏標", u"其他律文"))],
    u"眾學 %d・重制 %d・題詞 %d・自撰 %d・條文 %d" % (len(xue), len(rows), len(tj), len(zy), len(rf)))
led = io.open(os.path.join(MEM, u"project-hulan-book-cases.md"), encoding="utf-8", newline="").read()
idx = io.open(os.path.join(MEM, u"MEMORY.md"), encoding="utf-8", newline="").read()
chk(u"記事今態", u"第 200 輪（2026-11-30）" in led and u"6,934 行・921,438 B" in led
    and u"verify200.py` 18/18" in led and u"二十單累計 471 目" in led, u"專案記事")
chk(u"索引今態", u"第 200 輪止（2026-11-30" in idx and u"6,934 行・921,438 B" in idx
    and u"二十單俱綠 471 目" in idx and u"待推四十八筆" in idx, u"索引")
for tag, f, nb, sh in [
    (u"影印", u"佛陀的護欄_四分律戒律之行為心理學解析_影印版.pdf", 7213579, u"56f91b7d92a5"),
    (u"螢幕", u"佛陀的護欄_四分律戒律之行為心理學解析_螢幕版.pdf", 7214428, u"d81ddf3d779c"),
]:
    data = io.open(os.path.join(_R, u"_print", f), u"rb").read()
    chk(u"%s PDF 未重建" % tag, len(data) == nb and hashlib.sha256(data).hexdigest().startswith(sh),
        u"%d B・sha %s" % (len(data), hashlib.sha256(data).hexdigest()[:12]))

if FINAL:
    g = subprocess.run([u"git", u"rev-list", u"--count", u"origin/main..HEAD"], capture_output=True, cwd=_R)
    npush = int(g.stdout.decode().strip() or u"-1")
    chk(u"待推 48", npush == 48, u"%d 筆" % npush)
    for f in (u"佛陀的護欄 四分律比丘與比丘尼戒的行為心理學解析.txt",
              u"_work/chongzhi.py", u"_work/chongchk.py", u"_work/hulan_shape.py",
              u"_work/ruleformchk.py", u"_work/hlbattery.py", u"_work/verify180.py",
              u"_work/verify192.py", u"_work/verify199.py", u"_work/verify200.py",
              u"_work/hl200memchk.py"):
        p = subprocess.run([u"git", u"ls-files", u"--error-unmatch", f], capture_output=True, cwd=_R)
        chk(u"已入 git %s" % os.path.basename(f), p.returncode == 0, u"rc %d" % p.returncode)
    scratch = [u"hl200probe.py", u"hlfix200.py"]
    left = [f for f in scratch if os.path.exists(os.path.join(_R, u"_work", f))]
    chk(u"scratch 已清", not left, u"%s" % left)

print(u"\n== 第 200 輪記事覆核：%d 合・%d 不合 ==" % (len(OK), len(BAD)))
if BAD:
    print(u"不合者：%s" % BAD)
sys.exit(1 if BAD else 0)
