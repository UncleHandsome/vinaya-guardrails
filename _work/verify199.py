# -*- coding: utf-8 -*-
"""第 199 輪・外路三批報告總驗收（唯讀）。

管轄：原典義理六案、覆蓋度四案、附錄算法四案、新增十一案；
      百眾學 100／100、初制重制 71 組、自撰登記 20 處、目錄與正文條文。
負測皆在記憶體副本；不寫正本、不重建 PDF。
用法：python -X utf8 _work/verify199.py
"""
import hashlib
import io
import os
import re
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

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
NL = chr(13) + chr(10)
raw = io.open(HP.SRC, u"rb").read()
T = raw.decode("utf-8")
L = T.split(NL)
OK, BAD = [], []


def chk(tag, cond, detail=u""):
    (OK if cond else BAD).append(tag)
    print(u"  %s %s｜%s" % (u"✓" if cond else u"✗", tag, detail))


def issues(text):
    required = [
        u"阿毘達磨（論藏，不是阿含部", u"本書據律史通說：",
        u"衣犍度之三、調部毘尼法之二", u"區別於第十一章案例十四",
        u"如迦葉佛時，有優婆塞以飲酒故", u"除餘時外洗澡半個月不能超過一次",
        u"餘時者，熱時、病時、作時、風雨時、道行時，此是餘時",
        u"捨墮第18條治「錢若金銀」", u"七日藥之有期限，本身就是殘宿食戒的限期豁免",
        u"一足在內一足在外，不以光線定罪", u"獨坐、他床與不別而去",
        u"十線共八十二行", u"公轉公、公轉私、私轉私、私轉公",
        u"100. 「人持蓋，不應為說法，除病，尸叉罽賴尼。」",
        u"全篇實有 100 個先後獨立的宣說單元", u"自稱自撰之辭 20 處",
        u"第121～124、125～126、127", u"獨行四事、染心受食與教人受食三戒",
    ]
    forbidden = [
        u"阿含部的論典", u"一家主依字面判", u"（雜犍度）……", u"（受戒犍度）……",
        u"誤飲烈酒", u"鄰家的一隻母雞", u"撿拾金銀", u"尼端多許「殘宿」",
        u"光線與門檻", u"共臥、他床", u"燒瓦屋傷蟲", u"把施主的指定撥回自己",
        u"故斷畜生命", u"獨行四事與染心受食二戒", u"第121～126、127",
        u"附·有文而未可繫號者", u"62～100. （律文合見前條，未別宣）",
        u"隨後高聲宣告", u"蛤蟆", u"蟾蜍",
    ]
    return [u"缺：" + q[:28] for q in required if q not in text] + [u"仍有：" + q for q in forbidden if q in text]


print(u"== 甲・形制與十一案閉合 ==")
apx = hlpara.apx_of(L)
cen = hlpara.census(L, apx)
ov = [(c, n) for c, n in cen if c > 320 and u"十一條如次" not in L[n - 1]]
chk(u"形制", len(L) == HS.EXPECTED_LINES and apx + 1 == HS.EXPECTED_APX
    and len(L) - apx == HS.EXPECTED_APX_LINES and len(cen) == HS.EXPECTED_PARAS and not ov,
    u"%d 行・附錄 L%d／%d・段 %d" % (len(L), apx + 1, len(L) - apx, len(cen)))
chk(u"CRLF", T.count(chr(13)) == T.count(chr(10)) == len(L) - 1,
    u"CR %d・LF %d" % (T.count(chr(13)), T.count(chr(10))))
probs = issues(T)
chk(u"十一案新句俱在・舊病除淨", not probs, u"%s" % probs)
bad = T.replace(u"阿毘達磨（論藏，不是阿含部", u"阿毘達磨（阿含部的論典", 1)
chk(u"負測・阿毘達磨舊病紅", any(u"仍有：阿含部的論典" in x for x in issues(bad)), u"記憶體副本")

print(u"\n== 乙·百眾學與自撰登記 ==")
xue = G.rules_of(G.corpus(u"11-21"), u"百眾學法", u"學法", 100)
chk(u"百眾學 100／100", len(xue) == 100 and [n for n, _t in xue] == list(range(1, 101)),
    u"%d 條" % len(xue))
chk(u"百眾學首末與別名", xue[0][1].startswith(u"當齊整著涅槃僧")
    and xue[-1][1].startswith(u"人持蓋") and any(u"尸叉罽賴尼" in t for _n, t in xue),
    u"首 1・末 100・尸叉罽賴尼在冊")
chk(u"第41～61為結戒原句", all(any(term in t for term in (u"式叉迦羅尼", u"式叉伽羅尼", u"尸叉罽賴尼"))
    for n, t in xue if 41 <= n <= 61), u"21 條")
tj, zy = hlregister.scan(HP.SRC)
chk(u"自撰登記去重補全", len(tj) == 11 and hlregister.title_occurrences(HP.SRC) == 12 and len(zy) == 20,
    u"題詞 %d 種／%d 處・自撰 %d" % (len(tj), hlregister.title_occurrences(HP.SRC), len(zy)))
chk(u"如草覆地摘句圍繞標記", any(k == u"本書設喻" and u"乃本書設喻以明其效" in s for s, k in zy),
    u"標記所在句")

print(u"\n== 丙・初制重制與正文條文 ==")
rows, acct = CZ.table()
keys = [(r[3], r[4]) for r in rows]
chk(u"重制全定位且不重列", len(rows) >= 70 and acct[u"附錄定位中"] == len(rows)
    and len(keys) == len(set(keys)), u"%s" % acct)
for num in (7, 9, 56, 57, 61, 82):
    chk(u"單提第%d條入對照表" % num, any(r[0] == u"比" and r[1] == u"九十單提" and r[2] == str(num) for r in rows),
        u"第%d條" % num)
chk(u"正文條文回初制", u"若比丘比丘犯麁惡罪，向未受大戒人說，波逸提。" in T
    and u"若比丘斷畜生命者，波逸提。" in T
    and u"若比丘，為自炙故露地然火、若教人然，波逸提。" in T,
    u"7／61／57")
marked = re.findall(r"^> \*\*【第(\d+)條 重制戒文】：\*\*", T, re.M)
chk(u"正文重制標", len(marked) >= 22 and all(str(n) in marked for n in (7, 9, 56, 57, 61, 82)),
    u"%d 行" % len(marked))

print(u"\n== 丁・目錄與十線 ==")
i_mod = next(i for i, s in enumerate(L) if s.startswith(u"* **三層檢索模組"))
i_part = next(i for i, s in enumerate(L) if s == u"### **【第一部：總論——懸崖邊的護欄】**")
chk(u"三層模組目錄前置", i_mod < i_part, u"L%d < L%d" % (i_mod + 1, i_part + 1))
chk(u"目錄四個附錄 H2", all(any(q in s for s in L[:apx]) for q in (
    u"附·本書所稱現代著作之登記", u"附·本書題記與自撰之登記",
    u"附·廣律初制重制對照", u"部派律典對勘專題")), u"四項俱在")

print(u"\n== 戊・器與附錄同齡 ==")
for name, tag in ((u"chongchk.py", u"重制尺"), (u"apxchk.py", u"附錄尺"), (u"tocsync.py", u"目錄尺")):
    p = subprocess.run([sys.executable, u"-X", u"utf8", os.path.join(_R, u"_work", name)],
                       capture_output=True, cwd=_R)
    out = p.stdout.decode("utf-8", "replace")
    chk(tag, p.returncode == 0, u"rc %d" % p.returncode)

print(u"\n== 第 199 輪總驗收：%d 合・%d 不合 ==" % (len(OK), len(BAD)))
if BAD:
    print(u"不合者：%s" % BAD)
print(u"指紋｜%d B・sha %s" % (len(raw), hashlib.sha256(raw).hexdigest()))
sys.exit(1 if BAD else 0)
