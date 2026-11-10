# -*- coding: utf-8 -*-
"""第 161 輪・案外十二條收編（報告⑥・奉丁令）：尼戒兩章各增一案例（案例九）。

法：案外之條目原在第二節矩陣之下、第三節案例之前，今削其「案外」之名與自限之引語，
    取其六條戒文（原錄，不重打）移入第三節之末作為案例九，並补案發現場（俱向語料取因緣）、
    防禦靶點與雙因剖析。案數 125→127（其後單提拆案再→129，俟該輪）。
因緣之據（_p161.py 探得）：75 故二侍奉而瞋打・79 節會看戲・100 觀王宮畫堂・
    107/112 跋難陀二沙彌（耳・蜜）罷道入外道而施衣施食・99 律但記事相與三諫・
    129 離和上去而威儀乞食俱失・130 白二羯磨觀察堪能・138 安隱多度弟子・
    139 經宿方往比丘僧中而諸病毀辱眾僧・148 節會日先受請復受他食・171 周那絺羅國被擯不去。
用法：python -X utf8 _work/fix161.py [--go]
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
import hulan_path as HP  # noqa: E402
import _simpdict as SD  # noqa: E402
try:
    import _simpmap as SM
except Exception:
    SM = None
MAP = dict(SD.MAP)
if SM is not None:
    MAP.update(SM.MAP)
CR = chr(13) + chr(10)
GO = u"--go" in sys.argv[1:]

CASE15 = u"""#### 案例九：世俗遊觀、僧相尊嚴與界線之守（第75、79、99、100、107、112條）——從看戲到施衣的六個外部閥門
{rules}

* **【案發現場（制戒因緣）】：**
  * **供水扇而瞋打（第75條）：** 比丘食時，其故二（出家前之妻，今已為比丘尼）持水在前立、以扇扇之。比丘言：「小避去，我羞人，莫在我前立。」尼問何以羞我，彼促其速去；尼答：「我在前立便言可羞，本來作如是如是事，何以不羞？」遂瞋恚，以扇柄打、以水澆頭，捨入房。諸尼嫌責，佛呵而結戒。
  * **節會看戲（第79條）：** 羅閱祇耆闍崛山中，國人俗節會日伎樂嬉戲，六群比丘尼往看。居士譏嫌：「乃共看此種種戲事，與婬女、賊女何異！」
  * **觀王宮畫堂（第100條）：** 舍衛國，六群比丘尼往觀王宮文飾、畫堂、園林、浴池，居士譏嫌之辭與看戲同（「如賊女婬女無異」）。
  * **施衣與施食於罷道入外道者（第107、112條）：** 跋難陀釋子有二沙彌，一名耳、二名蜜，一人休道、一人著袈裟入外道眾。六群比丘尼以沙門衣施與休道者及入外道者（107），又持食與白衣入外道者（112）；諸尼呵責，佛因而結戒。
  * **親近居士共住（第99條）：** 律於此條但記「有比丘尼親近居士、居士兒共住作不隨順行」，餘尼三諫，堅持不捨者方結其罪；不別敘故事，其程序即在三諫之中。

* **【防禦靶點】：**【僧相尊嚴與世俗譏嫌（外因）】、【符號與資源之外流邊界】、【侍奉與親近之人際界線】。

* **【行為心理剖析】：**
  1. **先看外因：此六條大半是「息世譏嫌」之制。** 看戲（79）與觀宮（100）本身不是性罪，律之所以結罪，明記在居士那句「與婬女、賊女何異」——僧相一失，供養與信任隨之。這是社會合法性之維護，不是神經工程；凡例『雙因之讀』所謂外因，此其顯例。
  2. **符號與資源的邊界（107、112）。** 沙門衣是識別符號，食是僧團資源；把二者交給已罷道、已入外道的人，等於把僧團的識別與資源同時外流。律不禁布施，所禁的是**以僧團之符號與資源資益離去者**——與比丘端第90條「神聖符號公器專用」同一義，一在衣量，一在衣之流向。
  3. **侍奉之界線須由制度立，不靠情商（75、99）。** 75 之案表面是供水扇之小事，實質是親密關係出家後的界線重劃：故二以侍奉近身，比丘以「羞人」拒之，一言不合而瞋打。律把「誰可以近身侍奉」立為制度，正是因為當事人的自制不可恃。99 之三諫同理：先諫三次、不捨方結，制度給的是改正之機，不是即時的懲罰。
"""

CASE16 = u"""#### 案例九：依止、授戒、擯出與受請之信義（第129、130、138、139、148、171條）——程序閉環的最後六個閥門
{rules}

* **【案發現場（制戒因緣）】：**
  * **離和上去而失序（第129條）：** 諸比丘尼受具足已，離和上去，不被教授、不按威儀，著衣不齊整、乞食不如法、處處受不淨食，在小食大食上高聲大喚「如婆羅門聚會法」。佛因而制：須二歲隨和上尼。
  * **僧不聽而授戒（第130條）：** 律定授戒前須於尼眾中白二羯磨，觀察此人堪能教授、能與二歲學戒、能以二事（法與衣食）攝取；不堪者當語「妹止勿度人」。僧未聽而授人具足戒者，結罪。
  * **多度弟子不能教授（第138條）：** 安隱比丘尼多度弟子，不能一一教授，弟子之失序與第129條同（威儀、乞食、受食、高聲大喚）。律於此立「不滿一歲授人具足戒」之限，與第130條之「僧聽」同屬師資門檻。
  * **經宿方往比丘僧中（第139條）：** 諸尼於尼眾中授具足已，經宿方往比丘僧中求授；其間所度者「或得盲瞎癡聾跛躄及餘種種諸病，毀辱眾僧」。佛因而制不經宿即往。
  * **先受請而復受他食（第148條）：** 節會日，諸居士各持飯麨乾飯魚肉種種羹飯來詣僧伽藍；諸尼先已受他請而食，故少受。居士譏嫌：「云何先受我請已，復受他種種飯食，食已後方受我食！」
  * **被擯不去（第171條）：** 周那絺羅國，六群比丘尼被擯而不去，諸尼呵責，佛因而結戒。

* **【防禦靶點】：**【師資與依止之門檻】、【二部僧程序之時效】、【退場處分之執行力】、【受請之信義（外因）】。

* **【行為心理剖析】：**
  1. **准入之後還有依止。** 129、130、138 三條同指一事：度人不是發一紙身分，而是承擔教授與衣食之責。律的後果清單極具體（著衣不齊整、乞食不如法、受不淨食、高聲大喚如婆羅門聚會），可見其立法是從**可觀察的失序**反推師資之限——不是先驗地不信任女性，而是對「誰能承擔教授」立一道可核的門檻。
  2. **程序不只問有沒有做，也問何時做（139）。** 二部僧授戒，尼眾先授、比丘僧後授；若經宿方往，則在此窗口中發生盲瞎癡聾跛躄等諸病，遮難之審查已失其時。律立「不經宿」，是把審查與授戒之間的窗口壓到最短——這是程序正義的時間維度。
  3. **退場與信義，一內一外（171、148）。** 被擯而不去，則處分無執行力，組織的邊界成了空話；先受請而復受他食，則信義與供養秩序兩失。律於 148 明記居士譏嫌之辭（外因），於 171 但記嫌責與呵責（內部程序之維護）——兩條合起來，才是一個共同體「進得來、也出得去」的閉環。
"""


def collect(ch):
    """回（案外塊之起訖・戒文諸行・插入點）。"""
    a = [k for k, l in enumerate(L) if l.startswith(u"# " + ch)]
    assert len(a) == 1
    a = a[0]
    z = next(k for k in range(a + 1, len(L)) if L[k].startswith(u"# "))
    s = [k for k in range(a, z) if L[k].startswith(u"#### （一） 案外之條目")]
    assert len(s) == 1, (ch, s)
    s = s[0]
    e = next(k for k in range(s + 1, z) if L[k].startswith(u"### "))
    rules = [l for l in L[s:e] if re.match(u"^\\* [一二三四五六]、", l.strip())]
    assert len(rules) == 6, (ch, len(rules))
    #  插入點：第三節案例之末（案例八之後、次一 ### 之前）
    c8 = [k for k in range(a, z) if L[k].startswith(u"#### 案例八：")]
    assert len(c8) == 1
    ins = next(k for k in range(c8[0] + 1, z) if L[k].startswith(u"### "))
    return s, e, rules, ins


raw = io.open(HP.SRC, encoding="utf-8", newline=u"").read()
L = raw.split(CR)
N0 = len(L)
print(u"【起】%d 行・%d B・sha %s" % (N0, len(raw.encode("utf-8")),
                                    hashlib.sha256(raw.encode("utf-8")).hexdigest()[:12]))

#  由後（第十六章）而前，免索引位移
for ch, tpl in ((u"第十六章", CASE16), (u"第十五章", CASE15)):
    s, e, rules, ins = collect(ch)
    assert ins > e, u"插入點須在案外塊之後"
    body = tpl.format(rules=u"\n".join(rules)).split(u"\n")
    while body and not body[-1].strip():
        body.pop()
    L[ins:ins] = body + [u"", u"---", u""]
    del L[s:e]
    print(u"【%s】案外塊 L%d〜L%d（%d 行）削；案例九（%d 行）插於案例八之後" % (
        ch, s + 1, e, e - s, len(body)))

out = CR.join(L)
assert out.count(chr(13)) == len(L) - 1 == out.count(chr(10)), u"CRLF 形制不合"
bad = []
newtext = CASE15 + CASE16
for c in sorted({x for x in newtext if x in MAP}):
    bad.append(u"簡形 U+%04X %s" % (ord(c), c))
if chr(0x30FB) in newtext:
    bad.append(u"U+30FB")
for l in newtext.split(u"\n"):
    if l.count(u"**") % 2:
        bad.append(u"粗體奇數：%s" % l[:40])
n9 = sum(1 for l in L if l.startswith(u"#### 案例九：世俗遊觀") or l.startswith(u"#### 案例九：依止、授戒"))
if n9 != 2:
    bad.append(u"案例九之數 %d（宜 2）" % n9)
if any(u"案外之條目" in l for l in L):
    bad.append(u"案外之名猶在")
print(u"【檢】病 %d｜%s" % (len(bad), u"・".join(bad[:10]) if bad else u"無"))
assert not bad, bad
if not GO:
    print(u"（乾跑・未寫檔）%d 行→%d 行" % (N0, len(L)))
    sys.exit(0)
BK = HP.bakpath(u"r161")
io.open(BK, "wb").write(raw.encode("utf-8"))
io.open(HP.SRC, "wb").write(out.encode("utf-8"))
assert io.open(HP.SRC, encoding="utf-8", newline=u"").read() == out
print(u"【入冊】備份 %s・%d 行・%d B・sha %s" % (
    os.path.basename(BK), len(L), len(out.encode("utf-8")),
    hashlib.sha256(out.encode("utf-8")).hexdigest()[:12]))
