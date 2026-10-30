# -*- coding: utf-8 -*-
"""化地部鏡像第八批（雙子星兩冊）：三項補遺。

甲・舉時重（卷二十一）➔ 卷一第十章第三節首（與本節末手不觸寶互照）
乙・十二年無主歸公（卷二十一）➔ 卷二第十六章【制度案卷 104】之後
丙・波羅夷羯磨（卷二十八）➔ 卷二第十二章第三節末（與學比丘）
附錄三第三節增二列（波羅夷羯磨・十二年歸公）。
用法：python -X utf8 _work/pair48mirror.py [--write]
"""
import io
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F1 = os.path.join(ROOT, u"起心動念：四分律的心智顯微鏡與唯識解剖.txt")
F2 = os.path.join(ROOT, u"如法推尋：僧伽憲政、法權審理與修復正義.txt")
BAK = os.path.join(ROOT, "_archive", u"備份", u"AI清理前")
WUF = os.path.join(ROOT, u"五分律")
WRITE = "--write" in sys.argv
NL = chr(13) + chr(10)
DISC = u"*（部派之鏡，不充本律逐字，不入百零二案之帳；引文已就本地語料覆核。）*"

MIRRORS = [
    dict(book=1,
         before=u"#### 【案卷 68】小牛涎沫似乳：審慎自疑自始不罰與法應爾聽飲",
         lines=[
             u"> **〔部派之鏡・舉時重不取〕** 《五分律》卷第二十一云：「**有比丘拾糞掃衣，到彼藏物處，見衣角出便取之。賊遙語言：『大德！莫取我物。』遭劫家聞，識是賊，縛送官中，官即殺之。……佛言：『若舉時重，不應取。』**」",
             u">",
             u"> 此為**「拾物」之物理界**：糞掃衣之拾，本為惜物；然舉之而重，其中或有他物，取之即入他人之訟。佛以「重」為界——**不是禁其拾糞掃，而是禁其伸手入他人之藏**。本節末【部派之鏡・手不觸寶】戒其觸，此戒其取；一防誣，一防牽，同為第三值之預防學處：**防的不是罪，是罪得以發生之緣**。" + DISC,
             u"",
         ],
         verify=[
             u"有比丘拾糞掃衣，到彼藏物處，見衣角出便取之。賊遙語言：「大德！莫取我物。」遭劫家聞，識是賊，縛送官中，官即殺之。",
             u"若舉時重，不應取。",
         ]),
    dict(book=2,
         before=u"### 【制度案卷 105】瞻病犍度：次第差看病與不肯者如法治",
         lines=[
             u"> **〔部派之鏡・十二年歸公〕** 《五分律》卷第二十一云：「**若比丘舉衣經十二年，不還取者，應集僧平價，作四方僧用。若彼比丘後還，以四方僧物償，若不受者善！**」",
             u">",
             u"> 此立**寄衣之時效**：十二年不取，則集僧估價，歸四方僧用；主若後還，則以四方僧物償之，不受者善。**不久寄以困僧，不永久以沒人**——時限、估價、補償三事俱備，方成公產之移轉。本節所論亡僧遺物與名義代持，皆可與此互照：**常住之物，取之必有其法，歸之必有其償**。" + DISC,
             u"",
         ],
         verify=[
             u"若比丘舉衣經十二年，不還取者，應集僧平價，作四方僧用。若彼比丘後還，以四方僧物償，若不受者善！",
         ]),
    dict(book=2,
         before=u"### 第四節　二十位清淨大僧阿浮呵那出罪大典",
         lines=[
             u"> **〔部派之鏡・波羅夷羯磨〕** 《五分律》卷第二十八云：「**聽僧與彼比丘作波羅夷白四羯磨。**」又云：「**彼比丘盡壽不得授大比丘食，而自從淨人受。若布薩、自恣，作諸羯磨時，若來者善；若不來，彼此無犯。**」",
             u">",
             u"> 此部之與學，與本律同其戒體之判，而於僧事之參與更寬：布薩、自恣、羯磨，來者善，不來無犯——**不強制其遠離，亦不許其濫位**。本節所論「不共說戒自恣」與「不計入法定人數」，於此得部派之參照：**其位不得充數，其來不必拒之**；一嚴其位，一寬其心，法之兩面也。" + DISC,
             u"",
         ],
         verify=[
             u"聽僧與彼比丘作波羅夷白四羯磨。",
             u"彼比丘盡壽不得授大比丘食，而自從淨人受。若布薩、自恣，作諸羯磨時，若來者善；若不來，彼此無犯。",
         ]),
]

APX_ANCHOR = u"| **產尼差伴** | 卷二十九 | 「**聽白二羯磨差一比丘尼伴之**」——產子比丘尼之照護差遣，洗浴乳哺而不失次第。 |"
APX_ROWS = [
    u"| **波羅夷羯磨** | 卷二十八 | 「**聽僧與彼比丘作波羅夷白四羯磨**」——與學比丘之出罪程序；盡壽不得授大比丘食，布薩自恣來與不來皆無犯。 |",
    u"| **十二年歸公** | 卷二十一 | 「**若比丘舉衣經十二年，不還取者，應集僧平價，作四方僧用**」——寄衣之時效、估價與補償。 |",
]


def norm_corpus():
    out = []
    for fn in sorted(os.listdir(WUF)):
        if fn.endswith(".txt"):
            t = io.open(os.path.join(WUF, fn), encoding="utf-8", errors="replace").read()
            out.append(t.replace(u"\r", u"").replace(u"\n", u"").replace(u"||", u""))
    return u"".join(out)


def main():
    corpus = norm_corpus()
    body = {1: io.open(F1, encoding="utf-8", newline="").read().replace(NL, u"\n"),
            2: io.open(F2, encoding="utf-8", newline="").read().replace(NL, u"\n")}
    ok = True
    for m in MIRRORS:
        for q in m["verify"]:
            qq = q.replace(u"『", u"「").replace(u"』", u"」")
            if qq not in corpus:
                print(u"✗ 語料未見：%s" % qq[:60])
                ok = False
        if body[m["book"]].count(m["before"]) != 1:
            print(u"✗ 錨見 %d：%s" % (body[m["book"]].count(m["before"]), m["before"]))
            ok = False
    if body[2].count(APX_ANCHOR) != 1:
        print(u"✗ 附錄錨見 %d" % body[2].count(APX_ANCHOR))
        ok = False
    if not ok:
        raise SystemExit(u"乾跑不通過，未落盤")
    for m in MIRRORS:
        L = body[m["book"]].split(u"\n")
        i = [k for k, l in enumerate(L) if l == m["before"]][0]
        L[i:i] = m["lines"]
        body[m["book"]] = u"\n".join(L)
        print(u"■ 卷%d：插「%s」於 L%d 前・%d 行"
              % (m["book"], m["lines"][0][:26], i + 1, len(m["lines"])))
    L = body[2].split(u"\n")
    i = L.index(APX_ANCHOR)
    L[i + 1:i + 1] = APX_ROWS
    body[2] = u"\n".join(L)
    print(u"■ 卷二附錄三增二列")
    if not WRITE:
        print(u"\n（乾跑：未落盤）")
        for m in MIRRORS:
            print(u"\n" + u"=" * 72)
            print(u"\n".join(m["lines"]))
        return
    for bk, path in ((1, F1), (2, F2)):
        dst = os.path.join(BAK, os.path.basename(path) + u".a48m%d" % bk)
        if not os.path.exists(dst):
            io.open(dst, "wb").write(io.open(path, "rb").read())
        out = body[bk].replace(u"\n", NL).encode("utf-8")
        assert out.count(b"\n") == out.count(b"\r\n"), u"裸 LF"
        io.open(path, "wb").write(out)
        print(u"已落盤：%s・%d 行（備份 %s）"
              % (os.path.basename(path), len(body[bk].split(u"\n")), os.path.basename(dst)))


main()
