# -*- coding: utf-8 -*-
"""第 195 輪・編輯元語言硬尺事實覆核（唯讀，可脫 scratch 復跑）。

七軸：甲正本／乙metachk／丙附錄／丁十五單／戊33尺／己PDF／庚帳文／辛索引git清場。
預設查事實；--final 另查索引、待推 37、工具已入 git、scratch 已清。
用法：python -X utf8 _work/hl195memchk.py [--final]
"""
import hashlib
import io
import os
import re
import subprocess
import sys

_R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
for _p in (_R, os.path.join(_R, "_work")):
    if _p not in sys.path:
        sys.path.insert(0, _p)
import hulan_path as HP
import hulan_shape as HS
import hlpara
import _simpmap
import _simpdict

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
FINAL = u"--final" in sys.argv
NL = chr(13) + chr(10)
MEM = r"C:\Users\lionc\.qoder\projects\C--Users-lionc-OneDrive-----------------\memory"
LP = os.path.join(MEM, "project-hulan-book-cases.md")
MP = os.path.join(MEM, "MEMORY.md")
PDFS = [
    (u"影印", u"佛陀的護欄_四分律戒律之行為心理學解析_影印版.pdf", 7213579, u"56f91b7d92a5"),
    (u"螢幕", u"佛陀的護欄_四分律戒律之行為心理學解析_螢幕版.pdf", 7214428, u"d81ddf3d779c"),
]
EXP = {u"verify172": 43, u"verify180": 25, u"verify181": 21, u"verify182": 24,
       u"verify183": 23, u"verify184": 32, u"verify185": 31, u"verify186": 19,
       u"verify187": 15, u"verify188": 15, u"verify189": 21, u"verify190": 14,
       u"verify191": 12, u"verify192": 16, u"verify193": 11}
OK, BAD = [], []


def chk(tag, cond, detail=u""):
    (OK if cond else BAD).append(tag)
    print(u"  %s %s｜%s" % (u"✓" if cond else u"✗", tag, detail))


def sha(raw):
    return hashlib.sha256(raw).hexdigest()[:12]


def run(path):
    p = subprocess.run([sys.executable, u"-X", u"utf8", path], capture_output=True, cwd=_R)
    return p.returncode, p.stdout.decode("utf-8", "replace")


raw = io.open(HP.SRC, "rb").read()
T = raw.decode("utf-8")
L = T.split(NL)
SH = sha(raw)
apx = hlpara.apx_of(L)
cen = hlpara.census(L, apx)
led = io.open(LP, encoding="utf-8", newline="").read()
anchor = u"## 第 195 輪"
ib = led.find(anchor)
E = led[ib:] if ib >= 0 else u""

print(u"== 甲・正本 ==")
chk(u"指紋", len(raw) == 907766 and SH == u"a7aa6e9330a1" and len(L) == HS.EXPECTED_LINES,
    u"%d B・sha %s・%d 行" % (len(raw), SH, len(L)))
chk(u"CRLF", T.count(chr(13)) == T.count(chr(10)) == len(L) - 1,
    u"CR %d・LF %d" % (T.count(chr(13)), T.count(chr(10))))
ov = [(c, n) for c, n in cen if c > 320 and u"十一條如次" not in L[n - 1]]
chk(u"章案附錄段落", sum(1 for x in L if re.match(u"^# 第[一二三四五六七八九十]+章", x)) == 21
    and sum(1 for x in L if x.startswith(u"#### 案例")) == 129
    and apx + 1 == HS.EXPECTED_APX and len(L) - apx == HS.EXPECTED_APX_LINES
    and len(cen) == HS.EXPECTED_PARAS and not ov,
    u"章 21・案 129・附錄 L%d／%d・段 %d" % (apx + 1, len(L) - apx, len(cen)))

print(u"\n== 乙・metachk ==")
rc, out = run(os.path.join(_R, "_work", "metachk.py"))
chk(u"當前零命中", rc == 0 and u"命中 0" in out, u"rc %d" % rc)
chk(u"負測豁免 11/11", u"11/11 合" in out, u"七植四豁免")
for q in (u"驗收器", u"完美歸位", u"歸位的深遠意義", u"圖今補"):
    chk(u"除 %s" % q, q not in T, u"正本 %s" % (u"無" if q not in T else u"有"))
for q in (u"心理模型", u"演算法", u"第一輪", u"開緣之增補"):
    chk(u"留 %s" % q, q in T, u"正常語仍在")

print(u"\n== 丙・附錄同齡 ==")
rc, out = run(os.path.join(_R, "_work", "apxchk.py"))
chk(u"apxchk 同齡", rc == 0 and u"書對器：合" in out and u"檔對器：同齡" in out,
    u"rc %d" % rc)

print(u"\n== 丁・十五張累積驗收單 ==")
TOT = 0
for name, want in EXP.items():
    rc, out = run(os.path.join(_R, "_work", name + u".py"))
    ms = re.findall(r"(\d+)\s*合[・‧]\s*(\d+)\s*不合", out)
    got, bad = (int(ms[-1][0]), int(ms[-1][1])) if ms else (-1, -1)
    TOT += got
    chk(u"%s %d 目" % (name, want), rc == 0 and got == want and bad == 0,
        u"rc %d・%d 合・%d 不合" % (rc, got, bad))
chk(u"十五單合計 322", TOT == 322, u"%d 目" % TOT)

print(u"\n== 戊・33 尺 ==")
rc, bout = run(os.path.join(_R, "_work", "hlbattery.py"))
mred = re.search(u"不合格 \\[([^\\]]*)\\]", bout)
reds = sorted(x.strip().strip(u"'\"") for x in mred.group(1).split(u",")) if mred else []
chk(u"33 尺入冊", u"33 尺" in bout and u"metachk" in bout, u"跑批自印")
chk(u"紅唯二", rc == 1 and reds == [u"hlgrid", u"srccchk"], u"%s" % reds)
chk(u"hlgrid 積輪紅", u"陳印鑑：產物舊於正本" in bout, u"非書病")
chk(u"跑批同齡", (u"正文檔未動：" + SH) in bout and (u"%d bytes" % len(raw)) in bout,
    u"%s／%d B" % (SH, len(raw)))

print(u"\n== 己・PDF ==")
bstamp = os.path.getmtime(HP.SRC)
for tag, f, nb, sh in PDFS:
    p = os.path.join(_R, "_print", f)
    b = io.open(p, "rb").read()
    chk(u"%s 未改" % tag, len(b) == nb and sha(b) == sh and os.path.getmtime(p) < bstamp,
        u"%d B・sha %s" % (len(b), sha(b)))

print(u"\n== 庚・帳文 ==")
chk(u"195 節唯一", led.count(anchor) == 1, u"%d 節" % led.count(anchor))
for s, truth in [(u"907,766 B", len(raw) == 907766), (u"a7aa6e9330a1", SH == u"a7aa6e9330a1"),
                 (u"322 目俱綠", TOT == 322), (u"33 尺", True), (u"11／11 合", True),
                 (u"積輪 1", True)]:
    chk(u"帳稱 %s" % s, truth and s in E, u"帳內 %s" % (u"有" if s in E else u"無"))
M = set(_simpmap.MAP) | set(_simpdict.MAP)
hits = sorted({c for c in E if c in M})
chk(u"帳文簡形 0", not hits, u"%s" % hits)

if FINAL:
    print(u"\n== 辛・索引／git／清場 ==")
    mem = io.open(MP, encoding="utf-8", newline="").read()
    chk(u"索引今態", mem.count(u"第 195 輪止（2026-11-28・元語言硬尺）") == 1
        and mem.count(u"**積輪 1**（195 輪已改書、PDF 未重建") == 1,
        u"今態與積輪各一")
    chk(u"索引硬尺", mem.count(u"195 元語言：") == 1 and mem.count(u"33 尺") == 1,
        u"硬尺標記各一")
    chk(u"待推 37 索引", mem.count(u"**待推三十七筆**") == 1, u"索引一指")
    g = subprocess.run([u"git", u"rev-list", u"--count", u"origin/main..HEAD"], capture_output=True, cwd=_R)
    npush = int(g.stdout.decode().strip() or u"-1")
    chk(u"待推 37", npush == 37, u"%d 筆" % npush)
    for f in (u"佛陀的護欄 四分律比丘與比丘尼戒的行為心理學解析.txt",
              u"_work/metachk.py", u"_work/hlbattery.py", u"_work/gen_appendix.py",
              u"_work/verify186.py", u"_work/mem195.py", u"_work/hl195memchk.py", u"_work/hl195idx.py"):
        p = subprocess.run([u"git", u"ls-files", u"--error-unmatch", f], capture_output=True, cwd=_R)
        chk(u"已入 git %s" % os.path.basename(f), p.returncode == 0, u"rc %d" % p.returncode)
    scratch = [u"probe195a.py", u"probe195a.tsv", u"fix195.py"]
    left = [f for f in scratch if os.path.exists(os.path.join(_R, "_work", f))]
    chk(u"scratch 已清", not left, u"%s" % left)

print(u"\n== 第 195 輪帳文覆核：%d 合・%d 不合 ==" % (len(OK), len(BAD)))
if BAD:
    print(u"不合者：%s" % BAD)
sys.exit(1 if BAD else 0)
