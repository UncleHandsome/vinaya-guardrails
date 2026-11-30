# -*- coding: utf-8 -*-
"""第 194 輪・外路報告落地驗收（唯讀，可脫 scratch 復跑）。

管轄：急施衣、根本靶點、尼172、一歲／別住註、蒜戒框架、第八章圖、索引同步、
      初制重制全定位、meta-note、錯字與表格篇名。
負測皆在記憶體副本；產生器負測只暫減 SUPPLEMENT，隨即還原。
用法：python -X utf8 _work/verify193.py
"""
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
import chongzhi as CZ

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
NL = chr(13) + chr(10)
T = HP.text()
L = T.split(NL)
OK, BAD = [], []


def chk(tag, cond, detail=u""):
    (OK if cond else BAD).append(tag)
    print(u"  %s %s｜%s" % (u"✓" if cond else u"✗", tag, detail))


def issues(text):
    out = []
    required = [
        u"自恣前隨剩餘安居日數遞減", u"【防禦靶點之讀】", u"先求聽已然後問",
        u"距離前次授戒、依止、授學戒或度沙彌尼未滿十二月", u"同詞異義",
        u"案例一：身軀去性化與欲望邊界", u"第70條是無厭與知足的對照",
        u"【佛陀的微環境三重構工程】", u"微細生命與器具慈悲", u"少年半夜哭著要食",
        u"律中此次因緣始於跋難陀", u"覆瘡衣的體恤與尺寸", u"正文則於分析用到該條開緣處標【重制戒文】",
        u"本表由語料就地配對並補配算出", u"| 單提（波逸提） | 92 | 90 |",
    ]
    for q in required:
        if q not in text:
            out.append(u"缺：" + q[:24])
    forbidden = [u"命令其閉嘴", u"少年半夜哭著吃肉", u"斷子絕絕", u"推杯換藥",
                 u"舊按誤以為他典所傳", u"舊列於框而未及剖", u"外路第六批", u"_work/", u".py",
                 u"斷頭開除僧籍", u"開除僧籍！"]
    for q in forbidden:
        if q in text:
            out.append(u"仍有：" + q)
    return out


print(u"== 甲・形制與報告閉合 ==")
apx = hlpara.apx_of(L)
cen = hlpara.census(L, apx)
chk(u"形制", len(L) == HS.EXPECTED_LINES and apx + 1 == HS.EXPECTED_APX
    and len(L) - apx == HS.EXPECTED_APX_LINES and len(cen) == HS.EXPECTED_PARAS,
    u"%d 行・附錄 L%d／%d・段 %d" % (len(L), apx + 1, len(L) - apx, len(cen)))
probs = issues(T)
chk(u"報告硬傷閉合", not probs, u"%s" % probs)

print(u"\n== 乙・初制重制補漏 ==")
rows, acct = CZ.table()
chk(u"重制全定位", len(rows) >= 70 and acct[u"總配對"] == len(rows)
    and acct[u"附錄定位中"] == len(rows), u"%s" % acct)
keys = [u"若比丘犯不淨行行婬欲法", u"若比丘實無所知", u"若比丘，故弄陰失精",
        u"若比丘畜長衣者", u"若比丘，居士、居士婦欲為比丘辦衣價", u"若比丘畜長鉢",
        u"若比丘斷僧物而自入己者", u"若比丘尼，比丘食時供給水", u"若比丘尼問比丘義者"]
miss = [k for k in keys if not any(k in r[3] for r in rows)]
chk(u"報告點名九類俱入表", not miss, u"缺 %s" % miss)
sec = next(i for i, s in enumerate(L) if s.startswith(u"## 附·廣律初制重制對照"))
end = next((i for i in range(sec + 1, len(L)) if L[i].startswith(u"## ")), len(L))
printed = [s for s in L[sec:end] if re.match(u"^\\| (?:比|尼) \\|", s)]
chk(u"印面表與器同列", len(printed) == len(rows) and (u"右列%d條" % len(rows)) in T,
    u"%d 列" % len(printed))
i21 = next(i for i, s in enumerate(L) if u"【第21條 條文】：** **若比丘畜長鉢，尼薩耆波逸提。" in s)
chk(u"第21條初制＋重制", u"【第21條 重制戒文】" in L[i21 + 1] and u"不淨施得齊十日" in L[i21 + 1],
    u"L%d／L%d" % (i21 + 1, i21 + 2))

print(u"\n== 丙・附錄同齡 ==")
p = subprocess.run([sys.executable, u"-X", u"utf8", os.path.join(_R, "_work", "apxchk.py")],
                   capture_output=True, cwd=_R)
out = p.stdout.decode("utf-8", "replace")
chk(u"apxchk 同齡", p.returncode == 0 and u"書對器：合" in out and u"檔對器：同齡" in out,
    u"rc %d" % p.returncode)

print(u"\n== 負測（記憶體副本） ==")
bad = T.replace(u"先求聽已然後問", u"閉嘴")
chk(u"尼172舊句紅", any(u"缺：先求聽已然後問" in x or u"仍有：命令其閉嘴" in x for x in issues(bad)),
    u"重制字句被改")
bad = T.replace(u"少年半夜哭著要食", u"少年半夜哭著吃肉", 1)
chk(u"索引舊句紅", any(u"缺：少年半夜哭著要食" in x or u"仍有：少年半夜哭著吃肉" in x for x in issues(bad)),
    u"吃肉字句復活")
bad = T.replace(u"本表由語料就地配對並補配算出", u"本表由 `_work/chongzhi.py` 算出", 1)
chk(u"meta-note紅", any(u"_work/" in x or u".py" in x for x in issues(bad)), u"程式路徑外露")
saved = CZ.SUPPLEMENT
try:
    CZ.SUPPLEMENT = saved[:-1]
    fewer, _acct = CZ.table()
finally:
    CZ.SUPPLEMENT = saved
chk(u"補配漏一組紅", len(fewer) == len(rows) - 1
    and not any(u"若比丘尼問比丘義者" in r[3] for r in fewer),
    u"%d→%d，尼172消失" % (len(rows), len(fewer)))

print(u"\n== 第 194 輪外路報告落地：%d 合・%d 不合 ==" % (len(OK), len(BAD)))
if BAD:
    print(u"不合者：%s" % BAD)
sys.exit(1 if BAD else 0)
