# -*- coding: utf-8 -*-
"""第卅六波・補九案之隨動帳（宣稱與凡例，俱自丁軸之今量算出）。

丁軸（`pairclose`）於插卡之後立即點名三處宣稱之債，此器即還其債，並改兩冊凡例第八律
之子案與新增案戶口（七則子案／八案新增），末立『號次依入冊之序，不與章次相繫』之約
——第四章之三卡號在 103～105 之後，若不言明，讀者必以號次推前後而疑其錯。
用法：python -X utf8 _work/pair46face.py          # 試跑
      python -X utf8 _work/pair46face.py --write
"""
import io
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F1 = os.path.join(ROOT, u"起心動念：四分律的心智顯微鏡與唯識解剖.txt")
F2 = os.path.join(ROOT, u"如法推尋：僧伽憲政、法權審理與修復正義.txt")
BAK = os.path.join(ROOT, "_archive", u"備份", u"AI清理前")
NL = chr(13) + chr(10)
WRITE = "--write" in sys.argv
D = u"零一二三四五六七八九"


def i2cn(n):
    if n < 10:
        return D[n]
    if n < 20:
        return u"十" + (D[n % 10] if n % 10 else u"")
    return D[n // 10] + u"十" + (D[n % 10] if n % 10 else u"")


def census():
    lines = io.open(F1, "rb").read().decode("utf-8-sig").replace(NL, chr(10)).split(chr(10))
    nums = []
    for l in lines:
        if re.match(u"^#{1,6}.*【案卷", l):
            nums.append(set(int(x) for x in re.findall(r"\d+", l.split(u"】")[0])))
    return len(nums), len(set().union(*nums))


CARDS, UNIO = census()
SUBS = (u"【案卷 03A】阿利吒起惡見不捨・【案卷 19A】偷羅難陀之嫉・【案卷 37A】畢陵伽婆蹉呼『小婢』"
        u"・【案卷 82A】賓頭盧合石騰空取鉢・【案卷 96A】欝鞞羅迦葉石室毒龍"
        u"・【案卷 70A】蘇卑割股肉供僧・【案卷 69A】長爪比丘遭誣")
NEW8 = (u"【制度案卷 103】畢陵伽婆蹉受五百守園人・【104】亡僧遺物分流・【105】瞻病次第差"
        u"・【106】負債逃奴將軍出家・【107】十七群童子半夜啼哭・【108】善現龍王化人受具"
        u"・【109】羈連四比丘私分常住・【81A】長生王行刑場遺言")

E1 = [
    (u"^至此，第三篇【案卷——起心動念臨床全息解剖】的",
     lambda l: re.sub(u"的二十七張案卷（去重共涵蓋二十七個案號）",
                      u"的%s張案卷（去重共涵蓋%s個案號）" % (i2cn(CARDS), i2cn(UNIO)), l)),
    (u"^這二十七張案卷",
     lambda l: l.replace(u"這二十七張案卷", u"這%s張案卷" % i2cn(CARDS))),
    (u"^8\\. \\*\\*子案與新增案之號\\*\\*：本冊另立三則子案",
     lambda l: u"8. **子案與新增案之號**：本冊另立七則子案——" + SUBS +
     u"，俱是新增之獨立案卷，**不在百零二案之帳內**；其號後之字母表其序次，不表同案之分支，"
     u"故行文引『〔案03〕』之類仍當索百零二案之帳於姊妹篇附錄二，不得指此諸卡為其原案。"
     u"又諸子案之中，唯 19A・37A 兩卡之情節出律藏相傳、本地無文（其卡首各立〔文獻之界〕如實標明，不掛逐字之式樣），"
     u"其餘五卡之引文俱就地覆核於本地語料。另：姊妹篇《如法推尋》今亦新立八案——" + NEW8 +
     u"，號過百二者（81A 例外，乃附於其案之深描）同不入其附錄二之帳，檢索勿向彼冊索引求之；"
     u"其號依入冊之次為序，不與章次相繫，讀者勿以號次推其前後。"),
]
E2 = [
    (u"^7\\. \\*\\*跨冊案號之索\\*\\*",
     lambda l: l.replace(u"之【案卷】卡（今二十七卡）", u"之【案卷】卡（今%s卡）" % i2cn(CARDS))),
    (u"^8\\. \\*\\*子案與新增案之號\\*\\*：姊妹篇《起心動念》另立三則子案",
     lambda l: u"8. **子案與新增案之號**：姊妹篇《起心動念》另立七則子案——" + SUBS +
     u"，俱是該冊新增之獨立案卷，**不入本冊百零二案之帳**，故本冊附錄二《判例原典逐條回查索引》不載其目。"
     u"又本冊今新立八案——第十五章第四節立【制度案卷 103】畢陵伽婆蹉受五百守園人・"
     u"第十六章立【104】亡僧遺物分流與【105】瞻病次第差、又立【109】羈連四比丘私分常住・"
     u"第四章末立【106】負債逃奴將軍出家、【107】十七群童子半夜啼哭與【108】善現龍王化人受具・"
     u"第十八章立【81A】長生王行刑場遺言（附於【制度案卷 77 & 81】拘睒彌雙聯案之後），"
     u"號過百二者是本冊新增之憲政法權大案，其 81A 則附案之深描，**俱不入百零二案之帳**，故附錄二亦不載其目；"
     u"其律據一依各卡所標之本地卷段，行文引『〔案例 NN〕』之數仍一以百零二案為準。"
     u"又新增諸案之號依入冊之次為序，不與章次相繫（第四章之三卡反在 103～105 之後），讀者勿以號次推其前後。"),
]


def apply(path, edits, tag):
    lines = io.open(path, "rb").read().decode("utf-8-sig").replace(NL, chr(10)).split(chr(10))
    for pat, fn in edits:
        hits = [i for i, l in enumerate(lines) if re.match(pat, l)]
        if len(hits) != 1:
            raise SystemExit(u"✗ %s 錨命中 %d：%s" % (tag, len(hits), pat[:34]))
        i = hits[0]
        new = fn(lines[i])
        if new == lines[i]:
            raise SystemExit(u"✗ %s 改了個寂寞：%s" % (tag, pat[:30]))
        print(u"  L%-5d %s" % (i + 1, new[:88]))
        lines[i] = new
    if not WRITE:
        print(u"  （試跑）")
        return
    dst = os.path.join(BAK, os.path.basename(path) + u"." + tag)
    if not os.path.exists(dst):
        io.open(dst, "wb").write(io.open(path, "rb").read())
    out = NL.join(lines).encode("utf-8")
    assert out.count(b"\n") == out.count(b"\r\n"), u"裸 LF"
    io.open(path, "wb").write(out)
    print(u"  已落盤（備份 %s）" % tag)


print(u"■ 今量：卷一卡 %d・案號去重 %d" % (CARDS, UNIO))
apply(F1, E1, u"a46face1")
apply(F2, E2, u"a46face2")
