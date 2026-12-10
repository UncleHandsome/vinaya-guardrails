# -*- coding: utf-8 -*-
"""第 180 輪・落地覆核（唯讀）：外路第五批十二〜十四節諸刀之今態，逐條「舊形須 0・新形須見」自證。

用法：python -X utf8 _work/verify180.py
"""
import os as _hp_os
import sys as _hp_sys

_ROOT = _hp_os.path.dirname(_hp_os.path.dirname(_hp_os.path.abspath(__file__)))
_hp_sys.path.insert(0, _ROOT)
_hp_sys.path.insert(1, _hp_os.path.join(_ROOT, u"_work"))
import hulan_path as HP
import io
import re
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
T = io.open(HP.SRC, encoding="utf-8-sig").read().replace(u"\r\n", u"\n")
L = T.split(u"\n")
ok = bad = 0


def chk(tag, gone=(), want=()):
    global ok, bad
    g = [x for x in gone if x in T]
    w = [x for x in want if x not in T]
    if g or w:
        bad += 1
        print(u"✗ %s｜舊形仍在 %s｜新形未見 %s" % (tag, g, w))
    else:
        ok += 1
        print(u"✓ %s" % tag)


# ══ 甲・露身浴因緣歸真 ═══════════════════════════════════════
chk(u"180 甲・恆河裸浴之腦補盡除",
    gone=[u"恆河岸邊的猥褻調戲", u"市井流氓", u"吹口哨大聲嘲笑調戲",
          u"跳入水中趁亂抓扯女僧的胸臀", u"比丘尼們狼狽逃竄、正法蒙羞",
          u"跳入水中撕扯女僧的衣服進行猥褻", u"外道青年與市井流氓"])
chk(u"180 甲・賊女婬女勸誘入冊（兩處）",
    want=[u"時有賊女婬女，往比丘尼所語言", u"如是二事俱得",
          u"其中年少者聞便生不樂心", u"而露身形在河泉池深水中浴，如婬女賊女無異"])
chk(u"180 甲・四事覆形之工程單入冊",
    want=[u"彼比丘尼應以四事覆形洗浴",
          u"若在流水岸側曲迴處，若復有樹蔭覆處，若復水覆障，若以衣障身",
          u"上三事不得相取與器物"])
chk(u"180 甲・浴衣與覆形分書（旧以雨浴衣冒尼端之制）",
    want=[u"爾時世尊聽比丘尼作浴衣"],
    gone=[u"洗澡必須著雨浴衣"])

# ══ 乙・假考據 ═══════════════════════════════════════════════
chk(u"180 乙・「只留五字」之說撤除",
    gone=[u"尼端此條只留五字", u"因其前文與比丘端同"])
chk(u"180 乙・尼端七日藥全文入冊",
    want=[u"若諸病比丘尼，畜藥、酥油、生酥、蜜、石蜜得食殘宿，乃至七日得服"])

# ══ 丙・重制戒文 ═════════════════════════════════════════════
chk(u"180 丙・比端30 重制入案例十八",
    want=[u"若比丘知是僧物，自求入己者，尼薩耆波逸提", u"若不知者不犯"])
chk(u"180 丙・尼端六條重制入卡",
    want=[u"【第157條 重制戒文】", u"【第158條 重制戒文】", u"【第159條 重制戒文】",
          u"【第161條 重制戒文】", u"【第162條 重制戒文】", u"【第163條 重制戒文】"])
_n_cz = len(re.findall(u"^> \\*\\*【第\\d+條 重制戒文】：\\*\\* ", T, re.M))
if _n_cz != 27:
    bad += 1
    print(u"✗ 180 丙・【第N條 重制戒文】須 27 行，實 %d" % _n_cz)
else:
    ok += 1
    print(u"✓ 180 丙・【第N條 重制戒文】恰 27 行（跨篇同號各按上下文驗）")
chk(u"180 丙・囑授為宵禁之法定出口",
    want=[u"一句囑授，就是三寶事與看病事的法定出口"])

# ══ 丁・編輯殘留 ═════════════════════════════════════════════
chk(u"180 丁・十五章結語歸九組",
    gone=[u"這八組"], want=[u"這九組"])
chk(u"180 丁・護欄之數依城防口徑",
    gone=[u"二百四十六條護欄"], want=[u"二百三十七條護欄"])
chk(u"180 丁・通數口徑標明（246 不廢，唯自陳其界）",
    want=[u"此處之數是「二百五十減四」的通數"])

# ══ 戊・凡例與附錄 ═══════════════════════════════════════════
chk(u"180 戊・凡例立（初制與重制）",
    want=[u"**（初制與重制）**", u"不以初制之嚴語冒充久定之制"])
chk(u"180 戊・附錄立對照表",
    want=[u"## 附·廣律初制重制對照", u"| 部 | 篇 | 號 | 初制（書中與附錄所引） | 重制（廣律後宣） | 本地檔 |"])
chk(u"180 戊・導言改諾（許而未辦之債清）",
    gone=[u"正文另標【重制戒文】以列定本，本表但錄初制原句，兩不相代"],
    want=[u"已識別而可明確配對之重制文全數具列於本篇末《廣律初制重制對照》一節"])
_n_tab = len([s for s in L if re.match(u"^\\| [比尼] \\| \\S+ \\| \\d+~?\\d* \\| 「", s)])
if _n_tab < 70:
    bad += 1
    print(u"✗ 180 戊・對照表宜 ≥70 列，實 %d" % _n_tab)
else:
    ok += 1
    print(u"✓ 180 戊・對照表 %d 列（本輪補全）" % _n_tab)

# ══ 形制（本輪自犯三類，留此為帳）═════════════════════════════
chk(u"180 形制・引號不重疊", gone=[u"「「", u"」」"])
chk(u"180 形制・中黑不上印面", gone=[u"・"])
for _w, _t in [(u"们", u"們"), (u"义", u"義"), (u"会", u"會"), (u"当", u"當"), (u"边", u"邊")]:
    if _w in T:
        bad += 1
        print(u"✗ 180 形制・簡形『%s』現形（宜『%s』）" % (_w, _t))
    else:
        ok += 1
        print(u"✓ 180 形制・簡形『%s』無見" % _w)
# 案例十八原行須完足（插刀鋸斷之債）
_c18 = [s for s in L if s.startswith(u"> （此從本地戒本之甲部；")]
if len(_c18) == 1 and _c18[0].rstrip().endswith(u"本書第十四章另論。）"):
    ok += 1
    print(u"✓ 180 形制・案例十八括注行完足未斷")
else:
    bad += 1
    print(u"✗ 180 形制・案例十八括注行：%s" % ([x[-24:] for x in _c18],))

print(u"\n== 第 180 輪落地覆核：%d 合・%d 不合" % (ok, bad))
print(u"全書 %d 行｜附錄起 L%d｜【第N條 重制戒文】%d 行" % (
    len(L), next(i for i, s in enumerate(L) if s.startswith(u"# 附錄")) + 1, _n_cz))
sys.exit(1 if bad else 0)
