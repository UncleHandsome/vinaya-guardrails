# -*- coding: utf-8 -*-
"""第卅六波・作者交付稿三批九案之入冊器（卷一四卡・卷二五卡）。

法源＝`_work/_attach9.txt`（附件原檔逐字拷入，不重打——引文之病半在重打）。
本器只做三件事：① 解析附件之九卡；② 依兩冊成例改鑄形制並施加取證所得之改正；
③ 以唯一錨點（整行相等）插入兩冊。乾跑印全文目視，`--write` 始落盤。

【取證之改正】（細目見 `_work/pair9probe.py` 之輸出與本輪 SOP）
  甲・案號：蘇卑稿作『案卷 07A』——帳中【案例 70】蘇卑割肉以非因計因（卷四十二・藥犍度之一）即是此事，
            且 07 乃本冊【案卷 07】洗瘡案之號，兩誤相乘 ➔ 改 **【案卷 70A】**；
            長爪稿作『案卷 70A』——讓號於蘇卑，其法益承【案卷 69】看門相・預防性學處 ➔ **【案卷 69A】**。
  乙・卷次隨章次：卷二第四章三卡依序 106・107・108，第十六章之私分常住 ➔ 109（稿作 108／109 互倒）。
  丙・引文歸真三處（語料實形）：迦葉『此大沙門，有大威神，知我心中所念』；
      私分常住補『亦非僧所賣，非眾多人乃至一人所賣』並改『若僧、若眾多人、若一人』➔『若彼僧、眾多人、一人』；
      長生王『拘薩羅王顧見其子』➔『時王長生顧見其子』（『拘薩羅王』乃旁人之語）。
  丁・篇聚之名：本地與本冊成例俱作『犍度』，稿有『雜揵度』『房舍揵度』 改。
  戊・出處如實：迦葉段稿標『卷第三十一至三十七』（全檔之寬，不可用）➔ 依校準定『卷第三十二・受戒犍度』
      （同檔同段之伊羅鉢羅龍王，本冊已成例作卷三十二）。
  己・語言公約（作者第二・三令）：拉丁與西文術語剝淨——ab initio／Motivated Skepticism／
      Retributive Justice／Restorative Justice／Legal Personhood／Suppiyā／Dīghāvu／Thai Forest Tradition。
用法：python -X utf8 _work/pair46add.py            # 印新體九卡，不落盤
      python -X utf8 _work/pair46add.py --write    # 插入兩冊
"""
import io
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F1 = os.path.join(ROOT, u"起心動念：四分律的心智顯微鏡與唯識解剖.txt")
F2 = os.path.join(ROOT, u"如法推尋：僧伽憲政、法權審理與修復正義.txt")
ATT = os.path.join(ROOT, "_work", "_attach9.txt")
BAK = os.path.join(ROOT, "_archive", u"備份", u"AI清理前")
WRITE = "--write" in sys.argv
NL = chr(13) + chr(10)
LISTY = (u"* ", u"- ", u"1", u"2", u"3", u"4", u"5", u"6", u"7", u"8", u"9")

PLAN = {
    1: dict(book=1, num=u"82A", cite=u"卷第五十二・雜犍度之一（本地語料 50-60 檔段）",
            before=u"### 第四節　知識優越的逆轉：般陀一偈現大身"),
    2: dict(book=1, num=u"96A", cite=u"卷第三十二・受戒犍度（本地語料 31-37 檔段）",
            newsec=u"第五節　我慢的終極防禦：頑抗真理的自戀型人格",
            before=u"# 第十章　認知的盲區：差誤想與受暴非自願之自始無犯"),
    4: dict(book=1, num=u"70A", draft=u"07A", cite=u"卷第四十二・藥犍度之一（本地語料 38-49 檔段）",
            before=u"### 第二節　司法武器化：嫉妒投射與「異分取片」心理剪輯"),
    9: dict(book=1, num=u"69A", draft=u"70A", cite=u"卷第五十二・雜犍度之一（本地語料 50-60 檔段）",
            before=u"### 第四節　章末指針與林下留白：走出案卷迷宮，準備歸家"),
    6: dict(book=2, num=u"106", cite=u"卷第三十三至三十四・受戒犍度（本地語料 31-37 檔段）",
            name=u"負債逃奴將軍出家案",
            banner=u"（衝突性質：出世自治之庇護 ╳ 世俗債權刑典軍政之管轄 ╳ 僧團不為避罪之港）",
            before=u"### 【本章章末指針：門檻是慈悲的濾網】"),
    7: dict(book=2, num=u"107", cite=u"卷第三十三至三十四・受戒犍度（本地語料 31-37 檔段）",
            name=u"十七群童子半夜啼哭案",
            banner=u"（衝突性質：家長監護處分權 ╳ 未成年人身心健全 ╳ 僧格責任能力之門檻）",
            before=u"### 【本章章末指針：門檻是慈悲的濾網】"),
    8: dict(book=2, num=u"108", draft=u"109", cite=u"卷第三十四・受戒犍度之四（本地語料 31-37 檔段）",
            name=u"善現龍王化人受具案",
            banner=u"（衝突性質：眾生有佛性之普度 ╳ 異類不堪承載無作戒體 ╳ 十三難之報障排除）",
            before=u"### 【本章章末指針：門檻是慈悲的濾網】"),
    3: dict(book=2, num=u"109", draft=u"108", cite=u"卷第五十・房舍犍度初（本地語料 50-60 檔段）",
            name=u"羈連四比丘私分常住案",
            banner=u"（衝突性質：舊住元老之先占私權 ╳ 十方僧物之不可分割 ╳ 私分決議自始無效）",
            before=u"### 【本章章末指針：寸土不私，寸心不昧】"),
    5: dict(book=2, num=u"81A", cite=u"卷第四十三・拘睒彌犍度第九（本地語料 38-49 檔段）",
            name=u"長生王行刑場遺言與長王子三次拔刀案",
            banner=u"（衝突性質：代際血仇之報復私權 ╳ 行刑場遺言之熔斷 ╳ 以無怨除怨之法益位階）",
            before=u"### 【制度案卷 76】大迦葉五百結集舉阿難：王舍城立憲清算、聖者七度長跪與大悲自誓案"),
}
ORDER = [1, 2, 4, 9, 6, 7, 8, 3, 5]      # 卷一四卡先入，卷二依章次序入

FIX = [
    (u"迦葉念言：此大沙門知我心中所念", u"迦葉念言：『此大沙門，有大威神，知我心中所念。"),
    (u"不應賣買……若僧、若眾多人、若一人，自入己",
     u"不應賣買，亦非僧所賣，非眾多人乃至一人所賣。……若彼僧、眾多人、一人，自入己"),
    (u"拘薩羅王顧見其子", u"時王長生顧見其子"),
    (u"（ab initio）", u""), (u"(Motivated Skepticism)", u""), (u" (Motivated Skepticism)", u""),
    (u"（Retributive Justice）", u""), (u"（Restorative Justice）", u""),
    (u"（Legal Personhood）", u""), (u"（Suppiyā）", u""), (u"（Dīghāvu）", u""),
    (u"（Thai Forest Tradition）", u""),
    (u"精神醫學中最強烈、也最具風險的干預手段", u"對治中最強烈、也最具風險的一著"),
    (u"其三次主動將劍插回刀鞘", u"其三次主動還劍入鞘"),
    (u"雜揵度", u"雜犍度"), (u"房舍揵度", u"房舍犍度"),
]


def rd(p):
    return io.open(p, "rb").read().decode("utf-8-sig").replace(NL, chr(10)).split(chr(10))


def parse():
    raw = io.open(ATT, encoding="utf-8").read().replace(NL, chr(10))
    blocks = re.split(u"\n#### \\*\\*案例", raw)[1:]
    out = {}
    for k, blk in enumerate(blocks, 1):
        keep = []
        for ln in blk.split(chr(10)):
            s0 = ln.strip()
            if s0.startswith(u"### ") or s0 == u"***" or s0.startswith(u"這是為"):
                break                                  # 批次小結・總收攏表・交付客套＝脚手
            keep.append(ln)
        blk = chr(10).join(keep)
        m = re.search(u"【\\*\\*(?:案卷|制度案卷)\\s*([0-9]+[A-Z]?)\\*\\*】\\*\\*\\s*([^\\n]+)", blk)
        if not m:
            raise SystemExit(u"第%d案無案卷題" % k)
        title = m.group(2).strip().rstrip(u"*").strip()
        q = re.search(u"\n[ \t]*(「.+?」)[ \t]*\n", blk, re.S)
        if not q:
            raise SystemExit(u"第%d案無引文段" % k)
        sec = re.split(u"\n[ \t]*\\*\\*[一二三四五]、([^\\n]*?)\\*\\*[ \t]*", blk)
        parts = {}
        cn = u"一二三四五"
        for i in range(1, len(sec) - 1, 2):
            parts[cn[(i - 1) // 2]] = (sec[i], sec[i + 1].strip())
        if sorted(parts) != sorted(cn):
            raise SystemExit(u"第%d案之層數非五：%d（層題：%s）"
                             % (k, len(parts), u"・".join(x[0] for x in parts.values())))
        out[k] = dict(idx=k, num=m.group(1), title=title,
                      quote=q.group(1).replace("\n", "").strip(), parts=parts)
    return out


def paras(s):
    """內文 ➔ 段落清單：列點相鄰者同一塊，其餘一行一段。"""
    out, buf = [], []
    for ln in (x.rstrip() for x in s.strip("\n").split("\n")):
        if ln.strip() in (u"---", u"***", u"___"):
            continue                                   # 交付稿之分隔線＝脚手，不入冊
        if not ln.strip():
            if buf:
                out.append("\n".join(buf))
                buf = []
            continue
        t = re.sub(u"^\\*   +", u"* ", ln.strip())
        t = re.sub(u"^(\\d+\\.)  +", u"\\1 ", t)
        if t.startswith(LISTY):
            buf.append(t)
        else:
            if buf:
                out.append("\n".join(buf))
                buf = []
            out.append(t)
    if buf:
        out.append("\n".join(buf))
    return out


def emit_body(p, hlevel):
    out = []
    for order in (u"一", u"二", u"三", u"四", u"五"):
        head, body = p["parts"][order]
        head = head.replace(u"現代治理啟示", u"現代治理會通與制度啟示")
        out += [u"%s %s、%s" % (hlevel, order, head), u""]
        if order == u"五" and p["idx"] in (1, 2, 4, 9):
            out += mirror(body)
        else:
            for g in paras(body):
                out += g.split(chr(10))                 # 列點之行相續同塊，段末補空行
                out.append(u"")
    return out


def mirror(body):
    """照鏡層 ➔ 夜半觀心自察題之引言塊（每行末二空格＝硬斷）。"""
    ls = [y.strip() for x in paras(body) for y in x.split(chr(10))]
    flat = []
    for x in ls:
        x = re.sub(u"^【夜半觀心自察題】", u"", x).strip()
        if x:
            flat.append(x)
    out = [u"> **【夜半觀心自察題】**  "]
    for x in flat:
        if x.startswith(u"警報"):
            out.append(u"> " + x + u"  " if u"**" in x else u"> **" + x + u"**  ")
        else:
            out.append(u"> " + x + u"  ")
    return out + [u""]


def card(p):
    pl = PLAN[p["idx"]]
    if pl["book"] == 1:
        out = [u"#### 【案卷 %s】%s" % (pl["num"], p["title"]), u"",
               u"> **%s**  " % p["quote"], u"> ——《四分律》%s" % pl["cite"], u""]
        out += emit_body(p, u"#####")
        out += [u"---", u""]
        return out
    bar = u"=" * 80
    out = [u"### 【制度案卷 %s】%s" % (pl["num"], p["title"]), u"",
           u"```text", bar, u"【制度案卷 %s】%s" % (pl["num"], pl["name"]), pl["banner"],
           u"· 典籍定位：《四分律》%s" % pl["cite"], bar, u"```", u"",
           u"> **%s**  " % p["quote"], u"> ——《四分律》%s" % pl["cite"], u""]
    out += emit_body(p, u"####")
    out += [u"---", u""]
    return out


def main():
    cards = parse()
    if len(cards) != 9:
        raise SystemExit(u"附件只解析得 %d 卡（應 9）" % len(cards))
    body = {1: rd(F1), 2: rd(F2)}
    for idx in ORDER:
        p = cards[idx]
        pl = PLAN[idx]
        if p["num"] != pl.get("draft", pl["num"]):
            raise SystemExit(u"第%d案之稿號與本器所記不合：稿 %s／記 %s"
                              % (idx, p["num"], pl.get("draft", pl["num"])))
        new = card(p)
        for i, x in enumerate(new):
            new[i] = fixline(x)
        lines = body[pl["book"]]
        hit = [i for i, l in enumerate(lines) if l == pl["before"]]
        if len(hit) != 1:
            raise SystemExit(u"✗ 第%d案錨命中 %d：%s" % (idx, len(hit), pl["before"][:44]))
        i = hit[0]
        if pl.get("newsec"):
            new = [u"# " + pl["newsec"], u""] + new
        body[pl["book"]][i:i] = new
        print(u"■ 第%d案 ➔ 卷%s【%s】插於 L%d 前・%d 行"
              % (idx, pl["book"], pl["num"], i + 1, len(new)))
    if not WRITE:
        for idx in ORDER:
            print(u"\n%s\n■ 第%d案・卷%s【%s】新體全文目視\n%s"
                  % (u"=" * 72, idx, PLAN[idx]["book"], PLAN[idx]["num"],
                     "\n".join(card(cards[idx]))))
        print(u"\n（試跑：以上未落盤）")
        return
    for bk, path in ((1, F1), (2, F2)):
        tag = u"a46f%d" % bk
        dst = os.path.join(BAK, os.path.basename(path) + u"." + tag)
        if not os.path.exists(dst):
            io.open(dst, "wb").write(io.open(path, "rb").read())
        out = NL.join(body[bk]).encode("utf-8")
        assert out.count(b"\n") == out.count(b"\r\n"), u"裸 LF"
        io.open(path, "wb").write(out)
        print(u"已落盤：%s・%d 行（備份 %s）" % (os.path.basename(path), len(body[bk]), tag))


def fixline(x):
    for a, b in FIX:
        x = x.replace(a, b)
    return x


main()
