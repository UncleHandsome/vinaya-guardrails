# -*- coding: utf-8 -*-
"""裁決令甲部（雙子星）之落刀：A2・A3・A5・A6・A8・A9・A10。A1/A4/A7/A11 另判（見報告）。

A2 削機構化（→體制化）・合規正文六處（→如法）；對照表與世俗語境五處如實保留（另列於報告）。
A3 宣言三下補〔二諦借喻界說〕（作者標準字面）。
A5 兩冊凡例第八律加（一）（二）（三）三款之目，文句一字不動。
A6 『毒樹之果』加註「（譬喻，非律文之名）」。
A8 卡題「靈性妓女」→「靈性掮客」；照鏡層「與娼妓無異」→「便是販賣佛法的市井操弄」。
A9 附錄三補善現龍王・長生王・羈連二比丘三列（作者所示梵巴）。
A10 三處高密度清單加〔案頭備查・臨事對冊核驗，平日嚴禁默背〕。
用法：python -X utf8 _work/q2.py [--write]
"""
import io
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F1 = os.path.join(ROOT, u"起心動念：四分律的心智顯微鏡與唯識解剖.txt")
F2 = os.path.join(ROOT, u"如法推尋：僧伽憲政、法權審理與修復正義.txt")
BAK = os.path.join(ROOT, "_archive", u"備份", u"AI清理前")
NL = chr(13) + chr(10)
WRITE = "--write" in sys.argv

P = chr(10) + chr(10)
WRITE = "--write" in sys.argv
LBL = u"> 〔案頭備查・臨事對冊核驗，平日嚴禁默背〕"
LN = chr(10)
E1 = [
    (u"A2 合規", u"**表面合規合法，背後滴著毒汁。**", u"**表面如法合法，背後滴著毒汁。**"),
    (u"A5 款一", u"本冊另立七則子案——", P + u"**（一）子案之界定：** 本冊另立七則子案——"),
    (u"A5 款二", u"其號後之字母表其序次", P + u"**（二）號次之義與不入帳：** 其號後之字母表其序次"),
    (u"A5 款三", u"又諸子案之中，唯 19A", P + u"**（三）文獻之界與他冊之新增案：** 又諸子案之中，唯 19A"),
    (u"A8 卡題", u"：以神通博名利的「靈性妓女」之戒", u"：以神通博名利的「靈性掮客」之戒"),
    (u"A8 照鏡", u"拿佛法換掌聲，與娼妓無異。", u"拿佛法換掌聲，便是販賣佛法的市井操弄。"),
]
E2 = [
    (u"A2 如法運作", u"審理、調查、處分與合規運作的最高公理", u"審理、調查、處分與如法運作的最高公理"),
    (u"A2 體制化一", u"一切機構化合規要求", u"一切體制化如法要求"),
    (u"A2 體制化二", u"免除本篇全部機構化設置", u"免除本篇全部體制化設置"),
    (u"A2 如法事項", u"當重大合規事項因派系", u"當重大如法事項因派系"),
    (u"A2 如法重甲", u"僧伽公法的理論大廈與合規重甲", u"僧伽公法的理論大廈與如法重甲"),
    (u"A2 如法典範", u"是組織重大交接期的合規典範", u"是組織重大交接期的如法典範"),
    (u"A6 毒樹", u"「毒樹之果理論」", u"「毒樹之果理論」（譬喻，非律文之名）"),
    (u"A10 八事", u"### 第四節　別住有效宿數檢核——失宿八事與晨旦白眾", None),
    (u"A10 十五類", u"### 第五節　出罪二十人「非法足數十五類排除總清單」", None),
    (u"A10 十六項", u"### 第一節　執事開庭十六項一票否決檢綱（軌道甲·公堂對勘之目）", None),
    (u"A5 款一", u"姊妹篇《起心動念》另立七則子案——", P + u"**（一）子案之界定：** 姊妹篇《起心動念》另立七則子案——"),
    (u"A5 款二", u"又本冊今新立八案——", P + u"**（二）本冊新增之制度案：** 又本冊今新立八案——"),
    (u"A5 款三", u"其律據一依各卡所標之本地卷段", P + u"**（三）檢索與號次之約：** 其律據一依各卡所標之本地卷段"),
]
ROWS = (u"| **善現龍王** | 善現 | Sudarśana（梵）／Sudassana（巴） | 化人形求受具足，睡眠現巨身滿室；"
        u"佛斷『畜生者，於我法中無所長益』而滅擯，別授三歸（〔制度案卷 108〕卷第三十四・受戒犍度之四） |" + LN +
        u"| **長生王** | 王長生 | Dīghīti（巴）／Dīrghiti（梵） | 拘薩羅國王，為梵施王所滅，刑場三呼『以怨報怨，怨終不除』；"
        u"其子三拔劍三還鞘，二王終得和解（〔制度案卷 81A〕卷第四十三・拘睒彌犍度第九） |" + LN +
        u"| **阿濕婆・富那婆娑** | 阿濕鞞・不那婆娑 | Assaji-Punabbasukā（巴） | 羈連聚落二比丘，行污他家、邪命說法，"
        u"為舍利弗白四羯磨擯出（〔案例 22〕卷第五・十三僧殘法之四） |" + LN + u"| **般陀** |")
A3 = (u"〔二諦借喻界說〕 本公約借「二諦」之名，非對天台或中觀作形上教相判釋。世俗諦者，指人間自治之客觀表業、"
      u"程序秩序與國法底線；勝義諦者，指因果業道之相續與究竟發心。借名分域，旨在嚴防以理廢事，亦防以法傷人；"
      u"學者取其分疆之用，勿以義理相繩。")


def main():
    jobs = [(F1, E1), (F2, E2 + [(u"A3 界說", u"### 宣言四：", A3 + P + u"### 宣言四："),
                                 (u"A9 三列", u"| **般陀** |", ROWS)])]
    for path, edits in jobs:
        lines = io.open(path, "rb").read().decode("utf-8-sig").replace(NL, chr(10)).split(chr(10))
        print(u"■ " + os.path.basename(path)[:6])
        for nm, old, new in edits:
            hits = [i for i, l in enumerate(lines) if old in l]
            if len(hits) != 1:
                raise SystemExit(u"✗【%s】錨命中 %d" % (nm, len(hits)))
            i = hits[0]
            rep = lines[i].replace(old, (old + P + LBL) if new is None else new)
            lines[i:i + 1] = rep.split(chr(10))
            print(u"  %-12s L%d" % (nm, i + 1))
        if not WRITE:
            continue
        bak = os.path.join(BAK, os.path.basename(path) + u".aq2")
        if not os.path.exists(bak):
            io.open(bak, "wb").write(io.open(path, "rb").read())
        data = NL.join(lines).encode("utf-8")
        assert data.count(b"\n") == data.count(b"\r\n"), u"裸 LF"
        io.open(path, "wb").write(data)
        print(u"  已落盤：%d 行" % len(lines))


main()
