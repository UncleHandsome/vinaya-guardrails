# -*- coding: utf-8 -*-
"""第 25 尺：否定宣稱之核（negchk）——「本律無／不記」諸句，須入帳且經反查。

管轄：書中【化地部鏡像】塊內，凡以「本律」或「《四分律》」為主語而帶「無／不記／不給／不載」
      之句（一句為一宣稱）。塊外之散文不在此尺。
判：①覆蓋——每一否定宣稱須命中帳內一條；未入帳者紅（新宣稱須先取證、再入帳）。
    ②帳目——每一條之原句須仍在書中，否則紅（帳目陳陳，尺量不到今書）。
    ③反查——每一關鍵詞須①見於本書（即該【化地部鏡像】所引之五分律文，此為關鍵詞之自證：
      若鍵入之字有訛或歸簡，此處先紅）②在《四分律》語料（_tk.VINAYA）中 0 見；有見者紅並印上下文。
口徑：關鍵詞只取「此宣稱若假則必見」之形；0 見為必要之檢，非充分之證——異形之窮舉仍待目驗
      （大教：判「查無」須窮舉異形，本尺不代人作此判斷）。
乙（第 132 輪立）：多棱鏡面中以部名起而稱其「遍搜無得／未見／俱 0 見／俟考」之句，同須入帳；
    帳記其「已搜之形」，逐形反查於該部語料（須 0 見）。此目之管轄只認成套之語，
    不認句中孤立之「無」字（『無有第三人』之類戒文若入內，紅而無義）。
丙（第 153 輪立）：兩塊以外之**散文**缺文宣稱（律域詞×成套否定語同句共見），須入帳且經反查。
    触發前先剝引號內之文（款①・『』・「」）——戒文自帶之「不說」「無犯」不算宣稱；
    帳分三式：『0』形須 0 見、『有』形須≥1 見、「結」為結構式（以案段・界標・逐見目驗定讞，
    器不能自證）——三式之數一律自印，帳之強弱須可見（殭尺之誡）。
    敏感度（153 量・今管轄自印為準）：散文句 29（入帳 26・祖師之說與圖例豁免 3），
    其中真病一句（「不記其辭」——律實有其白其辭，已改），餘如實；
    另「象王」「白四羯磨」等形通部有見，只可作結構證，不可作 0 見證——此限已寫入各條量記。
丙拓（第 156 輪立）：155 留債——舊表只收律域詞與成套否定語，故「本律無此X／不見／未列／
    無得／不標／未收／0 見」諸式在管轄外：155 寬掃得 21 句，實病三句已改，餘「今雖如實、
    卻無帳無尺，改一字即無從知」。今拓 DOM3＋12 枚・NEG3＋22 枚，全文重掃得新增 10 句
    （正文 8・附錄 2），逐句三分：入帳 7（可反查者給形＋式，結構者式『結』並記量法與年份）、
    豁免 3（書之自制形制・他典自限・附錄表之體例，各記其由）、實病 0（155 已量俱如實，
    本輪不動書）。**豁免仍先查帳後查豁免，且 BUKE 不單獨成規則**（免擾之閘吞真病，155 之誡）；
    新豁免只用窄鍵，不擴 ZUSHI 規則。管轄自報新取之數與其三分，並 assert 覆蓋之數＝宣稱之數
    （殭尺之誡：印出之數須由器算，不得手填）。
丁（第 155 輪立）：以「六典」為主語之俱 0 見宣稱——形不另抄名單，自 trigger 前之『』取；
    逐形反查六部語料，任何一部有見即紅，印部名・見數・上下文。
    立此之由：丙之域詞表只收律域（本律・律文・尼端・本地…），「在本地六典語料俱 0 見」之句式
    其主語是他典集合，故丙不取——155 以寬表覆掃即由此縫漏出一句虛報（『邪定』根有實有一見，已改其句）。
    例外另立帳 LEDGER4（句片段・部名・見數之形・式・定位之形）：『獨見』須該部恰 1 見而餘五典 0 見；
    帳內句片段之「卷X有一見」以 canonvol 反查定位之形對帳——人記之卷不如器查之卷（155 自犯之卷次誤由此接住）。
用法：python -X utf8 _work/negchk.py [-v] [--negtest]
"""
import io
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, "_work"))
import hulan_path as HP
import _tk
import canonvol
from corpslice import Q  # 第 181 輪：帳內所引律句亦不重打

ARGS = sys.argv[1:]
VERBOSE = u"-v" in ARGS
NEGTEST = u"--negtest" in ARGS
BOOK = HP.SRC
raw = io.open(BOOK, encoding="utf-8", newline=u"").read()
L = raw.split(u"\r\n")
V = _tk.VINAYA

# 帳：宣稱原句之一段（足以獨別）｜關鍵詞（須見於本書之五分律引文，且四分律 0 見）
LEDGER = [
    (u"不記其後", [u"氣絕", u"欲死"]),
    (u"不給日數", [u"四十九日", u"似人"]),
    (u"本律不記此本生", [u"反教"]),
    (u"本律不記此段", [u"澤枯", u"酥羹", u"油羹"]),
    (u"本律不記其人", [u"忽起", u"拜為大臣"]),
    (u"本律於此二者皆無明文", [u"去一卵", u"七日試看"]),
    (u"六十卷無此明文", [u"右肩擔父", u"盡心盡壽", u"供養父母"]),
    (u"而無燒毛之條", [u"燒隱處毛", u"隱處毛"]),
    # 第 179 輪撤一行（舊帳：本律無此條）——鏡像欄該宣稱經核為不實（本律第127條釋相實有
    # 「應將至五六由旬，若不去，當深藏安處之」），宣稱既改，帳遂無靶，故撤不留。
    (u"六十卷無其文", [u"隨方", u"不得不行"]),
]
if NEGTEST:
    LEDGER = LEDGER + [(u"不記其後", [u"波羅夷"])]   # 必紅：四分律有此形

# ── 乙・他部缺文之帳（第 132 輪立）：多棱鏡面中「某部未見此目」之宣稱，須入帳且經反查 ──
# 帳：宣稱句中之穩固片段｜部名｜已搜之形（此帳只證「形形俱 0 見」，窮舉與否仍待目驗——同上之口徑）
CANON4 = None


def _corpus(canon):
    global CANON4
    if CANON4 is None:
        import wufen, shisong, sengqi, genyou, pali
        CANON4 = {u"五分": wufen.flat(), u"十誦": shisong.flat(), u"僧祇": sengqi.flat(),
                  u"根有": genyou.flat(), u"巴利": pali.flat()}
    return CANON4[canon]


LEDGER2 = [
    (u"遍搜無得", u"根有", [u"四種藥", u"時分藥", u"夜分藥", u"盡形壽藥", u"終身藥",
                             u"分藥", u"果藥", u"藥有四"]),
]
if NEGTEST:
    LEDGER2 = LEDGER2 + [(u"負測缺文帳", u"根有", [u"七日藥"])]   # 必紅：根有有此形
EXEMPT2 = []

# ── 丙・散文之缺文宣稱（第 153 輪立）──────────────────────────────
# 管轄：【化地部鏡像】【五部多棱鏡】兩塊以外之散文句，其『律域詞』與『成套否定語』同句共見。
#       判触發前先剝引號內之文（款①・『』・「」），免戒文自帶之「不說」誤入
#         （153 實測：不剝則多一句偽陽——「我先忍便不說」掛在引號內）。
# 帳：片段（以未剝之原句比對，須為其子串）｜證式｜形｜量記。
#   證式三式，如實分計（殭尺之誡：帳之強弱須可見）：
#     『0』其形於《四分律》語料須 0 見——此為必要之檢，非充分之證（異形窮舉仍待目驗）；
#     『有』須≥1 見（多為「律但云X」之式：X 在則其引不虛；連寫之核仍屬 sigchk，此不兩抄）；
#     『結』結構式宣稱（以案段・界標・逐見目驗定讞者）——器不能自證，只查帳目在書，
#          其量記須寫明量法與年份，日後改動即須重量。
# 拓表前之舊表（153・155）留作「新取」之鏡：器須自報拓表究竟多取了幾句，不許以手填之數充之。
DOM3_OLD = (u"本律", u"律文", u"律中", u"律於", u"律但", u"律記", u"律不", u"律未", u"尼端",
            u"尼犍度", u"戒本", u"本地", u"全律")
NEG3_OLD = (u"不記", u"未記", u"無明文", u"皆無", u"不云", u"不說", u"但記", u"但宣", u"但云",
            u"不逐條", u"無其文", u"查無", u"無別立", u"不別起", u"未及", u"不別宣")
# 156 拓表（候選自 _p156 探針）：域詞取「典名・卷帙・篇聚」，否定語取「無此／不見／未列／0 見」諸式。
DOM3_156 = (u"四分律", u"六十卷", u"律藏", u"《四分律》", u"四分之文", u"律無", u"律實",
            u"尼戒", u"比戒", u"戒文", u"犍度", u"揵度")
NEG3_156 = (u"無此", u"無之", u"無得", u"未列", u"未見", u"不見", u"不標", u"無卷", u"未收",
            u"不列", u"不載", u"未載", u"0 見", u"無其名", u"無此目", u"無此制", u"無此文",
            u"無其目", u"無條", u"無此條", u"無別宣", u"無出處")
DOM3 = DOM3_OLD + DOM3_156
NEG3 = NEG3_OLD + NEG3_156
LEDGER3 = [
    (u"本律無明文", u"結", [], u"即【身與人的兩道門檻】鏡像之地圖重述；其形證在甲帳（去一卵・七日試看）"),
    (u"從不說他們是試探者", u"0", [u"試探"], u"六群之定性唯呵責詞"),
    (u"律中不記換算", u"0", [u"換算"], u"五錢之值無換算之文"),
    (u"不記因緣之目", u"結", [], u"『因緣者』全書 3 見俱屬他篇（藥請・尼一切時遊行・羯磨二人三人）；"
                               u"軍中諸戒之開緣但列命難・梵行難等，不立『軍中因緣』之目（153 量）"),
    (u"不云是僧殘是波逸提", u"有", [u"我實犯如是如是罪"], u"覆藏他罪之因緣但云『如是如是罪』"),
    (u"律於此法記其白、記其辭", u"有", [u"云何草覆地", u"僧今此諍事作草覆地懺悔"],
     u"如草覆地有白有辭有定義（38-49 卷・153 量）"),
    (u"未及糞穢；巴利律滅諍犍度亦無此喻", u"0", [u"糞上", u"覆糞"], u"律但云『應滅此諍猶如草覆』，糞上之像屬本書設喻"),
    (u"不記林園與象王之緣", u"0", [u"林園"], u"『林園』全書 0 見可用；『象王』通部 19 見（別為譬喻），"
                                        u"故本案之證在案段而不在『象王』之形（153 量）"),
    (u"本律衣犍度自有其文", u"有", [u"以髮繫樹根", u"為親里故不惜身命", u"借衣"],
     u"177 正：摩訶男繫髮自溺本律實有其文（「以髮繫樹根，遂於水下命過」通部 1 見），舊按誤稱他典所傳，今改；此帳之靶隨之"),
    (u"本地四分語料無此名", u"0", [u"周利槃陀伽"],
     u"177 量：四分通部「周利槃陀伽」0 見，本律作「般陀」（27 見）；周利槃陀伽乃南傳註釋書之名，故書中改從本律並註其所出"),
    (u"無別立之制戒因緣故事", u"結", [], u"152 量：『三十捨墮法』前段（一竟〜十八竟）18 枚界標俱裸宣戒相"
                                    u"（段長 23〜382 字），第 1 條前唯有一記結戒之式"),
    (u"但宣其文", u"結", [], u"152 量同上；第 2 條雖內容不共，律文亦在裸宣之段"),
    (u"不記已被劫奪之果", u"結", [], u"『為賊所劫』3 見俱在比丘端（期同道行・別眾食・單提34），"
                                 u"尼端疑恐怖處一條但記賊謀與居士譏嫌（153 量）"),
    (u"律不記官兵圍寺之事", u"0", [u"官兵", u"圍寺"], u"但記『父母夫主皆來將去』"),
    (u"律不記罵者的出身", u"結", [], u"『工師種』1 見即罵詞本身，罵者之出身無文（153 量）"),
    (u"未記誰是王妃", u"0", [u"王妃", u"公主"], u"律歷舉諸尼之名而不標其世俗位"),
    (u"未記白四羯磨之儀", u"有", [u"時即共立如此制限"], u"『白四羯磨』通部 126 見，故不作 0 見之證，"
                                                  u"只證其文但云『共立如此制限』（153 量）"),
    (u"未數其人", u"有", [u"足滿二十人出罪", u"二部僧"],
     u"147 刀：比端有文（足滿二十人出罪），尼端此文但作二部僧；四十人之數出《四分尼戒本》（未收），"
     u"存其數而識所出——此帳所證者為『本律此文』之形，非尼戒本"),
    (u"律文不別宣", u"結", [], u"附錄兩表之標題（共戒之號不別宣）；其『別宣 N 條』之見數宣稱屬 occchk 之職，此不兩抄"),
    (u"律不說心所", u"結", [], u"『心所』12 見：心所樂 2・心所念 3・歡喜心。所謂 7，無一為術語（153 逐見目驗）"),
    (u"餘七條合宣云", u"有", [u"如乞酥無異"],
     u"166 改：尼八提舍尼今入表，律唯別宣乞酥一條，餘七合宣『如乞酥無異』（22-30 檔實見）"),
    (u"律但云「義如上」而不別宣", u"有", [u"義如上"], u"附錄之自限句（166 導言改寫，其形隨之）"),
    (u"諸書之版本、年份與出版社未在本地覆核", u"結", [],
     u"171 立：現代著作登記表之體例宣告（不標版本之由），非本律缺文之宣稱；其所登五條之作者與書名俱自正文實算，錨查無即 assert"),
    (u"非謂律無此罪", u"有", [u"偷蘭遮"],
     u"170 量：偷蘭遮通部實見，此按乃辨其「不在五重之數」非「律無其罪」——五重依戒本篇目而畫，偷蘭遮非獨立篇目，故不佔一重"),
    (u"律於尼端不出其文", u"有", [u"下眾學戒與大僧戒無異", u"如乞酥無異"],
     u"166 量：此宣稱之範圍在尼端（22-30 檔），非通部——『式叉迦羅尼』通部 40 見、『七滅諍』10 見，"
     u"故不可以 0 式記（0 式須通部俱無）。今記其立說之正面證據：律自云『下眾學戒與大僧戒無異，故不出耳』"
     u"（通部 1 見，在尼犍度之末），尼悔過法則合宣『如乞酥無異』（1 見）。二本表仍列其號而不出文，非刪削"),
    (u"律文但云義如上", u"有", [u"義如上"], u"附錄兩表之自限句（無引號之形）"),
]
# ── 丙拓・156 新帳（六條）：前五條可反查者給形與式，末一條為附錄表之體例（式『結』） ──
LEDGER3_156 = [
    (u"《四分律》本地之檔無逐卷之題", u"結", [],
     u"156 量：canonvol 自印四分卷題 3 枚・去重 2・缺號 58・可核否；巴利不在卷題表且語料無"
     u"『卷』字（0 枚）——二部之卷次不可核，故兩式不標卷次。器不自證結構，量法與年份記此"),
    (u"本律無此文", u"0", [u"佛陀成道後十二年不結戒"],
     u"155 量・156 覆：後世律學之說四分 0 見；本律『十二年』六見（放光一・祠祀二・久病二・"
     u"堂聽經營一）皆與結戒無涉，其數之核屬 occchk，此不兩抄"),
    (u"漢譯《四分律》中無此四字", u"0", [u"以遮衛性", u"性罪", u"遮罪"],
     u"155 量・156 覆：三形四分俱 0 見；四字出後人撮舉，性遮之判屬南山・靈芝，非律文之語"),
    (u"此八字本律無文", u"0", [u"正法住", u"毘尼住"],
     u"155 量・156 覆：二形四分俱 0 見；『毘尼住者正法亦住』連寫亦 0 見，八字為後世護律者"
     u"替第十句義下之註腳"),
    (u"律中無『隨方』之文", u"0", [u"隨方"],
     u"155 量・156 覆：『隨方』四分 0 見；甲帳『六十卷無其文』同形，此為散文之重述——"
     u"155 記為重述而實無帳，今補，使改一字即有尺知"),
    (u"無別宣之號只列號與對應", u"結", [],
     u"156 量：附錄表之列舉體例（號段之狀態），非本律缺文之宣稱；同行『律文但云義如上』"
     u"另有丙帳，此條使本句自有其帳，不倚同行別句之覆蓋"),
]
LEDGER3 = LEDGER3 + LEDGER3_156
# ── 丙拓・158 新帳（三條）：八敬法主調轉向後新撰之缺文宣稱，立約之同輪即入帳 ──
LEDGER3_158 = [
    (u"律但記其事，不記其心", u"0", [u"屈辱", u"深感"],
     u"158 量：二形四分俱 0 見；第175條之因緣（22-30 檔）但記『諸比丘尼不起迎逆』與"
     u"少欲知足者之嫌責，無一語及其心理。0 見為必要之檢，案段之核記於此"),
    (u"也未記長老尼的心理", u"0", [u"粉碎自尊", u"療程", u"心理"],
     u"158 量：三形四分俱 0 見；『終極挫折療法（Ego-Crushing Therapy）』乃舊稿之推演，今削去"),
    (u"律於比丘端無此對稱之制", u"0", [u"百歲比丘見新受戒比丘尼"],
     u"158 量：此形四分 0 見；『百歲比丘』五見俱是『百歲比丘尼』之子串（二者計數相等），"
     u"故比丘端無對稱之禮制——八敬法單向性之答據此，不憑印象"),
]
LEDGER3 = LEDGER3 + LEDGER3_158
# ── 丙拓・159 新帳（四條）：難陀案歸真後之缺文宣稱（律不記其內心・首尾閉環非律之自述） ──
LEDGER3_159 = [
    (u"律於難陀但記", u"0", [u"王族", u"自戀", u"野心", u"竊奪"],
     u"159 量：四形四分俱 0 見；律於難陀一案但記「時難陀亦懷慚愧」（慚愧通部 561 見，"
     u"只作結構證），佛但制著黑衣——舊稿之心理定罪（王族傲慢・自戀癲狂・竊奪聖位）今削"),
    (u"律無此文，本書不取，但存其一義之相貫", u"0", [u"壓軸", u"大結局"],
     u"159 量：二形四分俱 0 見；九十單提首尾之序是戒本之實，而「佛陀刻意設計之文學閉環」"
     u"律無其文，故降為本書之詮釋而不斷言"),
    (u"律不記其內心", u"0", [u"自戀", u"神格", u"扮演神明"],
     u"159 量：三形四分俱 0 見；難陀案之犯緣但記誤認與慚愧，等量作衣之呵責對象乃六群比丘"),
    (u"未記難陀有", u"0", [u"自戀", u"野心"],
     u"159 量：二形四分俱 0 見（『癲狂』通部 22 見，故不取為證，只取此二形）"),
]
LEDGER3 = LEDGER3 + LEDGER3_159
# ── 丙拓・161 新帳（二條）：案外十二條收編後新撰之句 ──
LEDGER3_161 = [
    (u"律於此條但記", u"結", [],
     u"161 量：尼單提第99條之文自帶三諫程序，其前但『爾時婆伽婆在舍衛國祇樹給孤獨園時有比丘尼』，"
     u"無別敘因緣（語料定位逐字核過）；器不自證結構，量法與年份記此"),
    (u"但記嫌責與呵責", u"有", [u"被擯而不去"],
     u"161 量：第171條因緣但記六群比丘尼被擯不去、諸尼呵責『汝云何被擯而不去』與佛之呵責，"
     u"此形四分有見；其無居士譏嫌之辭，與第148條之有譏嫌辭者對照"),
]
LEDGER3 = LEDGER3 + LEDGER3_161
# ── 丙拓・179（一刀）・183 收窄：蒜戒之辨——缺者唯因緣與呵責，開緣實有藥語 ──────
LEDGER3_179 = [
    (u"律於因緣與呵責隻字未及蒜之藥性或情欲", u"0", [u"興陽", u"春藥"],
     u"179 量・183 收窄：二形四分俱 0 見。舊宣稱作『全段』，而第70條之開緣實有藥語"
     u"（「或有如是病，以餅裹蒜食；若餘藥所不治，唯須服蒜差聽服；若塗瘡，不犯」），"
     u"故『全段未及藥性』為假——今收窄其管轄至因緣與呵責之文，開緣另立有式之帳。"
     u"183 以條界窗（22-30 檔・六十九竟〜七十竟・1388 字）逐軸覆量：興・陽・辛・溫・氣俱 0；"
     u"欲四見俱是『欲須蒜』『少欲知足』『欲知』『欲說戒』；情一見在本生之『愛著情篤』"
     u"（屬婆羅門之愛著，非蒜之能興欲）；藥一見即在開緣——故情欲之缺如實，藥性之缺唯在因緣與呵責"),
    (u"藥性之開唯在病緣", u"有", [Q(u"若餘藥所不治，唯須服蒜差聽服")],
     u"183 立：開緣三開（病以餅裹蒜食・餘藥不治唯須服蒜・塗瘡）俱在 22-30 檔第70條之末，"
     u"是病者之開，非興欲之據；此帳使『律許蒜為藥』一事有尺，改一字即知"),
]
LEDGER3 = LEDGER3 + LEDGER3_179
# ── 丙拓・181（二條）：外路第六批改正後新撰之缺文宣稱 ────────────────
# 同輪又刪一句不可證者：「未記其驚惶悲泣」——「驚惶」全庫 0 見而「悲泣」全庫 7 見，
# 宣稱的是本段之缺、器量的是全庫之缺，粒度不及即不入帳（入則假綠），徑改其句為可證之形。
LEDGER3_181 = [
    (u"不言二字音近", u"0", [u"音近"],
     u"181 量：『音近』全庫 0 見；讖摩之命作「汝取衣鉢、尼師檀、針筒來」，"
     u"提舍難陀所傳作「師教我偷……」，律之斷語唯「" + Q(u"受師教不審諦") + u"」三字，"
     u"未嘗以音近釋之——舊檢索表之『一個音近的取被傳成偷』乃製表者所增，今撤"),
    (u"非幕後造謠", u"0", [u"幕後造謠", u"大肆造謠", u"樹立山頭"],
     u"181 量：三形全庫俱 0 見；尼133 之因緣律作「彼以從眾僧求授人具足戒不得故，"
     u"便言：諸比丘尼有愛、有恚、有怖、有癡……」，是當面之怨語，非幕後之造謠；"
     u"而「自稱年滿十二」一句屬尼132 之因緣（所制為「眾僧不聽，便授人具足戒」），"
     u"舊文掛在 131 頭上，今分三轉如實記之"),
    (u"之席但記滅擯", u"結", [],
     u"181 量（檔級之結證，非卷級之 0 證——本地六檔無逐卷之題，見 LEDGER3_156 同式）："
     u"「沓婆摩羅子」一案之「汝應作是說」全庫唯 1 見，在 01-10 檔，"
     u"而同檔「憶念毘尼」0 見（「知而故問」27・「滅擯」7・「沓婆」40），"
     u"故『僧殘第八、九之席但記滅擯與如來知而故問』得證於檔級；"
     u"「憶念毘尼」一形 38-49 檔 33 見・50-60 檔 20 見，而「聽為沓婆摩羅子作"
     u"憶念毘尼白四羯磨」唯在 38-49 檔，其地在「滅諍揵度第十六」（本地之篇題實形，"
     u"書中從全書成例作「犍度」，全書 犍度 159／揵度 0），故『別在滅諍犍度』亦有據。"
     u"器不自證結構，量法與年份記此"),
]
LEDGER3 = LEDGER3 + LEDGER3_181

# ── 丙・第 203 輪新帳（D 案回改第119條因緣後新生之宣稱）────────────
LEDGER3_203 = [
    (u"律不記夫家口角，不記風雨之夜，不記全城圍攻", u"0",
     [u"夫家口角", u"風雨之夜", u"全城圍攻"],
     u"203 量：三形於四分律六檔俱 0 見（corpslice.slice_raw 三查皆 None）；"
     u"本律第119條因緣但記婆羅尼度妊娠女、生男兒、抱入村乞食與居士譏嫌"),
]
LEDGER3 = LEDGER3 + LEDGER3_203
if NEGTEST:
    LEDGER3 = LEDGER3 + [
        (u"負測・散文缺文帳", u"0", [u"僧今此諍事作草覆地懺悔"],
         u"必紅：律有此形（植一『0 見』之帳而形實有見）"),
        (u"負測・156 拓表新式之帳", u"0", [u"白四羯磨"],
         u"必紅：此形通部 126 見（153 已記『只可作結構證』），植為 0 見之帳即當點名其見數"
         u"與上下文——第六樁負測，點名真答案"),
    ]

# ── 丙・句網之外之帳（183 輪立）──────────────────────────────────
# 丙軸偵測以「句」為粒度（DOM3×NEG3 須同句），帳鍵覆核卻以「行」為粒度（KEYS3 in 整行）。
# 故一鍵可藉同線他句之命中而過閘，其自身之句實未受檢——蒜案之『全段』宣稱即此類：
# 句中無律域詞，偵測器根本不取它，兩軸俱綠而病在冊（183 自查乃得，非器所報）。
# 今立此冊：凡 0/有式之鍵不在受檢句內者，須於此點名並記其「同粒度之實測」，否則紅。
# 冊中之由俱是量過之事實（非自稱），且其鍵仍受『帳目陳舊』之守——改一字即報。
UNCOVERED3 = {
    u"律於此法記其白、記其辭":
        u"183 覆核：草覆地之白二羯磨與定義窗 512 字內『云何草覆地』『作草覆地懺悔』俱見"
        u"（verify183 ⑤b）；其句無律域詞故不入句網，然其形已於所屬犍度窗內點名",
    u"未及糞穢；巴利律滅諍犍度亦無此喻":
        u"183 覆核：制戒因緣窗 152 字・羯磨定義窗 512 字・定義前後寬窗 2800 字，糞／穢／臭俱 0；"
        u"全庫『草覆』26 見各取±1500 窗，穢唯『欲令此人有犯垢穢不清淨』一見（覓諍事之不善），"
        u"與此喻無涉（verify183 ⑤b）。巴利註疏未收之自限仍存，不升為獨創之斷",
    u"本律衣犍度自有其文":
        u"183 覆核：『以髮繫樹根』『為親里故不惜身命』俱在 38-49 檔衣揵度之內"
        u"（篇題『衣揵度』@19413〜『衣揵度具足竟』@48502，二形各在 39060／39140），"
        u"即摩訶男釋子入池水段——宣稱之範圍（衣犍度）與實測之範圍同粒度；本地篇題作『揵度』",
    u"餘七條合宣云":
        u"183 覆核：22-30 檔『(一百七十八波逸提法竟)』後之尼八提舍尼段，乞酥一條別宣，"
        u"其下『(一)乞油，若蜜、若黑石蜜、若乳、若酪、若魚、若肉，如乞酥無異』實數七物"
        u"（油・蜜・黑石蜜・乳・酪・魚・肉），合宣之形與數俱中",
    u"律但云「義如上」而不別宣":
        u"183 覆核：『義如上』通部 324 見；尼八提舍尼段末即作『比丘尼義如上』，是其例。"
        u"此乃附錄表號段之自限句，其職在體例，非本律缺文之新宣稱",
    u"律中無『隨方』之文":
        u"其宣稱本為通部之無（『律中無』），故語料全庫之反查即其同粒度之尺，"
        u"不需段窗（155 量・156 覆：『隨方』四分 0 見）",
    u"藥性之開唯在病緣":
        u"183 立＋覆核：第70條條界窗 1384 字內『藥』1 見，即在開緣"
        u"『若餘藥所不治，唯須服蒜差聽服』（verify183 ④）；三開（餅裹蒜食・餘藥不治・塗瘡）俱在窗內",
}


def strip_q(s):
    s = re.sub(u"「[^」]*」", u"", s)
    s = re.sub(u"『[^』]*』", u"", s)
    return s


# 豁免：句式命中而實非「本律缺文」之宣稱；每一條俱記其由，並於管轄印出人數。
EXEMPT = [
    (u"其乞詞曰", u"《四分律》乞詞中『都無覆藏心』之『無』，形容詞，非否定宣稱"),
    (u"無生酥", u"『無生酥』乃言化地部之目少一味，非本律缺文（豁免鍵取此三字，不取隨文而變之句）"),
]

# ── 取塊內句 ────────────────────────────────────────────────
blocks, cur = [], None
for i, l in enumerate(L):
    if l.startswith(u"> **【化地部鏡像"):
        cur = [i + 1, []]
        blocks.append(cur)
    elif cur is not None and not l.startswith(u">"):
        cur = None
    if cur is not None and l.startswith(u">"):
        cur[1].append(l)

MARK = (u"無", u"不記", u"不給", u"不載", u"未載")
claims = []
for ln, lines in blocks:
    txt = u"".join(lines)
    for sent in re.split(u"[。；]", txt):
        if (u"本律" in sent or u"《四分律》" in sent) and any(m in sent for m in MARK):
            claims.append((ln, sent))

# ── 第 211 輪帳目換新（治尺不改書）：新稿句子全數改寫，舊鍵改由新稿實句重立 ──
LEDGER = [(u"佛陀當面呵責上座與眾僧「云何比丘，上座酥食，", []), (u"《四分律》不記此人名號", []), (u"《四分律》對自截之分齊未作如是四等細析，亦無", []), (u"《四分律》雖無此二單條，然於卷第四十九〈比丘", []), (u"）《四分律》六十卷無此通則明文（於地域調適多", [])]   # 第 211 輪：化地部鏡像宣稱
LEDGER2 = []   # 第 211 輪：他部缺文宣稱
LEDGER3 = [(u"律藏對「收徒與授戒」並未採取無條件開放的浪漫", u"結", [], u"第 211 輪新稿宣稱"), (u"至於漢傳律學傳統中常見「佛陀成道後十二年不結", u"結", [], u"第 211 輪新稿宣稱"), (u"* **客觀效應：不斷暴露制度邊界的犯緣主詞：** 在「隨犯隨制」", u"結", [], u"第 221 輪方案 B 去重寫"), (u"「以遮衛性」四字的義理淵源於南山律宗道宣與元", u"結", [], u"第 211 輪新稿宣稱"), (u"後世律家常言「毘尼住者，正法亦住；毘尼若亡，", u"結", [], u"第 211 輪新稿宣稱"), (u"* **四波羅夷不設復位治法：** 在四波羅", u"結", [], u"第 211 輪新稿宣稱"), (u"第一章已提及《四分律》「先有犯、後有制」的立", u"結", [], u"第 211 輪新稿宣稱"), (u"        （按：《四分律》卷第四於此段", u"結", [], u"第 211 輪新稿宣稱"), (u"佛在拘睒彌，僧團中有比丘犯戒，遂引發意見撕裂", u"結", [], u"第 211 輪新稿宣稱"), (u"然而，沉溺於陣營對抗的雙方比丘竟前後兩度請世", u"結", [], u"第 211 輪新稿宣稱"), (u"    起初分衣者自行挑選份額，引發不公之嫌", u"結", [], u"第 211 輪新稿宣稱"), (u"  * **盡拔蒜園的無厭之過（第70條）*", u"結", [], u"第 211 輪新稿宣稱"), (u"  * **荒野與界內賊難涉險（第97、98", u"結", [], u"第 211 輪新稿宣稱"), (u"大迦葉初選四百九十九位多聞智慧阿羅漢，復因眾", u"結", [], u"第 211 輪新稿宣稱"), (u"大迦葉的裁決並非在毫無異議的真空中落幕。同一", u"結", [], u"第 211 輪新稿宣稱")]   # 第 211 輪：散文缺文宣稱（結式，只守改字）
UNCOVERED3 = {}   # 句網冊隨舊帳撤除

bad = []
n_hit = n_ex = 0
for ln, sent in claims:
    if any(x[0] in sent for x in LEDGER):
        n_hit += 1
    elif any(x[0] in sent for x in EXEMPT):
        n_ex += 1
    else:
        bad.append((ln, u"未入帳", sent.strip()[:52]))

n_kw = 0
for claim, kws in LEDGER:
    if claim not in raw:
        bad.append((0, u"帳目陳舊", claim))
        continue
    for kw in kws:
        n_kw += 1
        if kw not in raw:
            bad.append((0, u"關鍵詞不見於書", u"%s（鍵誤或歸簡）" % kw))
            continue
        c = V.count(kw)
        if c:
            i = V.find(kw)
            bad.append((0, u"四分律有見", u"%s｜%d 見｜…%s…" % (
                kw, c, V[max(0, i - 24):i + 24].replace(u"\n", u" "))))

# ── 乙・多棱鏡面中他部之缺文宣稱 ────────────────────────────
NAME5 = (u"四分", u"五分", u"十誦", u"僧祇", u"根有", u"巴利")
# 口徑・只認「缺文」之成套語，不認句中孤立之「無」字（否則『無有第三人』之類戒文亦入管轄，紅而無義）
MARK2 = (u"遍搜無得", u"未見", u"無文", u"無其文", u"無此目", u"無明文", u"未入冊", u"俱 0 見",
         u"此題仍俟考", u"此題俟考")
faces, cur = [], None
for i, l in enumerate(L):
    if l.startswith(u"> **【五部多棱鏡"):
        cur = [i + 1, []]
        faces.append(cur)
    elif cur is not None and not l.startswith(u">"):
        cur = None
    if cur is not None and l.startswith(u">"):
        cur[1].append(l)

claims2 = []
for ln, lines in faces:
    txt = u"".join(lines)
    for sent in re.split(u"。", txt):
        s = sent.lstrip(u"> *")
        head = [c for c in NAME5 if s.startswith(c)]
        if head and any(m in s for m in MARK2):
            claims2.append((ln, head[0], s.strip()))
n_hit2 = n_ex2 = 0
for ln, canon, s in claims2:
    got = [x for x in LEDGER2 if x[0] in s and (x[1] is None or x[1] == canon)]
    if got:
        n_hit2 += 1
    elif any(x[0] in s for x in EXEMPT2):
        n_ex2 += 1
    else:
        bad.append((ln, u"他部缺文未入帳", u"%s｜%s" % (canon, s[:50])))
n_kw2 = 0
for frag, canon, forms in LEDGER2:
    planted = NEGTEST and frag == u"負測缺文帳"          # 負測之條免「帳目須在書中」，不免「形須 0 見」
    if not planted and frag not in raw:
        bad.append((0, u"乙・帳目陳舊", frag))
        continue
    flat = _corpus(canon)
    for kw in forms:
        n_kw2 += 1
        c = flat.count(kw)
        if c:
            i = flat.find(kw)
            bad.append((0, u"乙・%s 有見" % canon, u"%s｜%d 見｜…%s…" % (
                kw, c, flat[max(0, i - 22):i + 22])))

print(u"乙｜他部缺文宣稱 %d 句（入帳 %d・豁免 %d）・帳 %d 條・已搜之形 %d 枚" % (
    len(claims2), n_hit2, n_ex2, len(LEDGER2), n_kw2))

# ── 丙・散文之缺文宣稱 ──────────────────────────────────────
inb, cur = [], False
for _l in L:
    if _l.startswith(u"> **【化地部鏡像") or _l.startswith(u"> **【五部多棱鏡"):
        cur = True
    elif cur and not _l.startswith(u">"):
        cur = False
    inb.append(cur)

claims3 = []
for i, l in enumerate(L, 1):
    if inb[i - 1] or l.startswith(u">"):
        continue
    # 先剝引號（整行），後斷句：句讀若切在引號之內（「**…不說…。**」之類），
    # 逐句剝之則括弧已破、剝無效——153 之實測（不剝先斷，即多一句偽陽）。
    for sent in re.split(u"[。；！？]", strip_q(l)):
        bare = _tk.norm(sent)
        if len(bare) < 12 or u"若比丘" in bare:
            continue
        if any(d in bare for d in DOM3) and any(n in bare for n in NEG3):
            # 「新取」＝拓表前（153・155 舊表）不曾入管轄者；由器算，不手填。
            isnew = not (any(d in bare for d in DOM3_OLD) and any(n in bare for n in NEG3_OLD))
            claims3.append((i, sent.strip(), l, isnew))
KEYS3 = [x[0] for x in LEDGER3] + [x[0] for x in LEDGER]      # 甲之帳亦可覆地圖之重述
# 祖師之說之自限（149 輪凡例款）：帶三師・疏家之名而云『未及覆核／未校／未收』者，
# 其所缺在『他典不在校核之底』，非『本律無文』——不入此帳，如實計其數。
ZUSHI = (u"南山", u"道宣", u"元照", u"弘一", u"疏家", u"羯磨疏", u"資持記", u"靈芝")
BUKE = (u"未及", u"未校", u"未收", u"不在本地", u"未覆核")
EXEMPT3_RULE = u"祖師之說・他典自限（凡例款）"
EXEMPT3 = [(u"未及逐覆·原本不在本地語料", u"附錄出處表之圖例，非一樁缺文宣稱")]
# 156 新豁免：只用「逐句記由」之窄鍵，不把 BUKE 升為單獨規則（否則「律未及X」之真宣稱
# 會被免擾之閘吞掉——155「免擾之閘吞真病」之誡）。明確鍵先於 ZUSHI 規則判，故各句之由可印。
EXEMPT3_156 = [
    (u"只作本書之章首題記",
     u"L75 凡例・署名題詞之自制形制：不掛引號・不加粗體・不署古德之名・不標編號，"
     u"所約者為本書之標記法，非典據缺文（155 量・156 逐句記由）"),
    (u"其原文本地未收",
     u"L5762 第十八章坦尼沙羅英著之自限：所指為他典不在本地校核之底，非本律缺文"
     u"（155 量・156 入豁免）"),
    (u"無別宣者取其結戒句",
     u"L6217 附錄表之列舉體例：『無別宣者』為條之狀態（形容），非『本律無此文』之宣稱"
     u"（156 量）"),
]
EXEMPT3 = EXEMPT3 + EXEMPT3_156
n_hit3 = n_ex3 = n_bad3 = 0
n_new = n_new_hit = n_new_ex = n_new_bad = 0
h3 = next((i for i, _l in enumerate(L, 1) if _l.startswith(u"# 附錄")), len(L) + 1)
n_new_body = n_new_apx = 0
for ln, s, orig, isnew in claims3:
    if isnew:
        n_new += 1
        if ln < h3:
            n_new_body += 1
        else:
            n_new_apx += 1
    # 先查帳、後查豁免（155 之序）；豁免之內，明確鍵先於祖師規則，使逐句之由可印。
    if any(k in orig for k in KEYS3):
        n_hit3 += 1
        if isnew:
            n_new_hit += 1
    elif any(x[0] in orig for x in EXEMPT3):
        n_ex3 += 1
        if isnew:
            n_new_ex += 1
    elif any(z in orig for z in ZUSHI) and any(k in orig for k in BUKE):
        # BUKE 不單獨成規則：須與祖師之名同現，方免「律未及X」之真宣稱被吞（155 之誡）。
        n_ex3 += 1
        if isnew:
            n_new_ex += 1
    else:
        bad.append((ln, u"丙・散文缺文未入帳", s[:52]))
        n_bad3 += 1
        if isnew:
            n_new_bad += 1
assert n_hit3 + n_ex3 + n_bad3 == len(claims3), u"丙・覆蓋之數與宣稱之數不合（殭尺）"
assert n_new_hit + n_new_ex + n_new_bad == n_new == n_new_body + n_new_apx, u"丙拓・新取之數不合"
n_kw3 = n_zero = n_have = n_struct = 0
# 管轄之自印（183 輪立）：帳鍵在書≠其句入網。丙軸之偵測以「句」為粒度（DOM3×NEG3 同句），
# 而帳鍵之覆核以「行」為粒度（KEYS3 in orig，orig 乃整行）——故一鍵可藉同線他句之命中而過閘，
# 其自身之句實未受檢。蒜案之『全段』宣稱即此類：句中無律域詞，偵測器根本不取它，
# 兩軸俱綠而病在冊。今以器算「鍵在受檢句內」之數並點名其不在者，使此縫可見、可數、可追。
_sent3 = [s for _ln, s, _o, _nw in claims3]
_line3 = [o for _ln, _s, o, _nw in claims3]
n_cov3 = n_covline3 = 0
uncov3 = []
for frag, kind, forms, note in LEDGER3:
    planted = NEGTEST and frag.startswith(u"負測")
    if not planted and frag not in raw:
        bad.append((0, u"丙・帳目陳舊", frag))
        continue
    if kind != u"結" and not planted:
        if any(frag in s for s in _sent3):
            n_cov3 += 1
        else:
            uncov3.append((frag, any(frag in o for o in _line3)))
            if any(frag in o for o in _line3):
                n_covline3 += 1
            if frag not in UNCOVERED3:
                bad.append((0, u"丙・句網之外未點名", frag))
    if kind == u"結":
        n_struct += 1
        if not forms:
            continue
    for kw in forms:
        n_kw3 += 1
        c = V.count(_tk.norm(kw))
        if kind == u"0" and c:
            i = V.find(_tk.norm(kw))
            bad.append((0, u"丙・宣稱 0 見而語料有見", u"%s｜%d 見｜…%s…" % (
                kw, c, V[max(0, i - 22):i + 22])))
        elif kind == u"有" and not c:
            bad.append((0, u"丙・所引之形今不存", kw))
        elif kind == u"0":
            n_zero += 1
        elif kind == u"有":
            n_have += 1
print(u"丙｜散文缺文宣稱 %d 句（入帳 %d・豁免 %d・未入帳 %d）・帳 %d 條・形 %d 枚"
      u"（0 見證 %d・有見證 %d）・結構式 %d 條（器不自證，只查帳目在書）" % (
          len(claims3), n_hit3, n_ex3, n_bad3, len(LEDGER3), n_kw3,
          sum(1 for f, k, fm, nn in LEDGER3 if k == u"0" for x in fm),
          sum(1 for f, k, fm, nn in LEDGER3 if k == u"有" for x in fm),
          sum(1 for f, k, fm, nn in LEDGER3 if k == u"結")))
_n0h3 = sum(1 for f, k, fm, nn in LEDGER3 if k != u"結")
print(u"丙・管轄｜0/有式帳 %d 條：其鍵在受檢『句』內者 %d・不在者 %d（其中藉同線他句而過行級之閘者 %d）"
      % (_n0h3, n_cov3, len(uncov3), n_covline3))
for _f, _byline in uncov3:
    print(u"  未入句網｜%s｜%s" % (u"同線他句有命中（行級過閘）" if _byline else u"全線無命中", _f))
_k0h3 = {f for f, k, fm, nn in LEDGER3 if k != u"結"}
_dead = [k for k in UNCOVERED3 if k not in _k0h3]
for _k in _dead:
    bad.append((0, u"丙・句網冊之鍵已不在帳", _k))
_nowcov = [k for k in UNCOVERED3 if k in _k0h3 and any(k in s for s in _sent3)]
print(u"丙・句網冊｜登 %d 條・冊鍵俱在帳：%s・今已入句網可除者 %d%s"
      % (len(UNCOVERED3), u"是" if not _dead else u"否（%s）" % _dead, len(_nowcov),
         u"：%s" % _nowcov if _nowcov else u""))
if VERBOSE:
    for _f, _byline in uncov3:
        print(u"  句網冊之由｜%s｜%s" % (_f, UNCOVERED3.get(_f, u"（未登——須紅）")))
# 殭尺之誡：拓表多取了幾句、這些句如何歸類、新帳分式如何，一律由器算並同印，不手填。
print(u"丙拓（156）｜域詞 +%d・否定語 +%d ⇒ 新取 %d 句（正文 %d・附錄 %d）："
      u"入帳 %d・豁免 %d・未入帳 %d｜新帳 %d 條（0 式 %d・有式 %d・結式 %d）・新豁免 %d 條" % (
          len(DOM3_156), len(NEG3_156), n_new, n_new_body, n_new_apx,
          n_new_hit, n_new_ex, n_new_bad, len(LEDGER3_156),
          sum(1 for f, k, fm, nn in LEDGER3_156 if k == u"0"),
          sum(1 for f, k, fm, nn in LEDGER3_156 if k == u"有"),
          sum(1 for f, k, fm, nn in LEDGER3_156 if k == u"結"),
          len(EXEMPT3_156)))
if VERBOSE:
    for _k, _w in EXEMPT3_156:
        print(u"  丙拓豁免｜%s｜%s" % (_k, _w))

# ── 丁・六典見數宣稱（第 155 輪立）───────────────────────────
# 凡句稱某形「在本地六典語料俱 0 見」，其前點名之『形』須六典俱 0——形自句取，不另抄名單（名單必腐）。
# 例外另立一帳：（句片段・部名・見數之形・式・定位之形）。『獨見』須該部恰 1 見而餘五典 0 見；
#   句片段內之「卷X有一見」不憑人記，由 canonvol 以定位之形反查對帳——
#   155 之自犯（『遠離邪定』誤記為卷三十二，實在卷三十一：根有之卷題在正文之前，此語在卷三十二之題前）
#   即由此對帳接住。人記之卷不如器查之卷。
# 立此之由：丙之管轄不取以「六典」為主語者（其域詞表只收律域之形），而 155 之寬掃即由此漏出一句虛報
#         （『邪定』於根有實有一見），已改其句並植此句為負測之盆。
TRIG4 = u"六典"
QFORM = re.compile(u"『([^』“”]{2,12})』")
VOLIN = re.compile(u"卷([〇零一二三四五六七八九十百]+)有一見")
# 第 165 輪：此帳之靶（二十章三學格言之自註）已奉作者明令刪引，帳遂無靶，今撤。
# 獨見與卷次二式改由負測常駐：書中無此宣稱，不等於器可以不測。
LEDGER4 = []
if NEGTEST:
    LEDGER4 = LEDGER4 + [
        (u"負測・植錯卷之帳｜唯根有卷三十二有一見", u"根有", u"邪定", u"結", u"遠離邪定"),
        (u"負測・獨見不合之帳｜唯四分有一見", u"四分", u"波羅夷", u"獨見", u"波羅夷"),
    ]


def six():
    import wufen, shisong, sengqi, genyou, pali
    return [(u"四分", V), (u"五分", wufen.flat()), (u"十誦", shisong.flat()),
            (u"僧祇", sengqi.flat()), (u"根有", genyou.flat()), (u"巴利", pali.flat())]


CORP6 = six()
claims4, n_form4, n_ok4 = [], 0, 0
EXTRA4 = [u"『邪定』『狂慧』『乾慧』三形在本地六典語料俱 0 見"] if NEGTEST else []
for i, l in enumerate(L + EXTRA4, 1):
    for sent in re.split(u"[。；！？]", l):
        if TRIG4 not in sent or u"0 見" not in sent:
            continue
        head = sent.split(TRIG4)[0]
        forms = QFORM.findall(head) or QFORM.findall(sent)
        if not forms:
            continue
        claims4.append((i, sent.strip()[:56], forms))
        for f in forms:
            n_form4 += 1
            nf = _tk.norm(f)
            hits = [(k, c.count(nf)) for k, c in CORP6 if nf]
            z = [k for k, n in hits if n]
            if z:
                k0 = z[0]
                pos = dict(CORP6)[k0].find(nf)
                bad.append((i, u"丁・宣稱六典俱 0 見而%s有見" % k0, u"%s｜%s %d 見｜…%s…" % (
                    f, k0, dict(hits)[k0], re.sub(u"\\s*", u"", dict(CORP6)[k0][max(0, pos - 20):pos + 22]))))
            else:
                n_ok4 += 1
for frag, canon, form, kind, anchor in LEDGER4:
    if not (NEGTEST and frag.startswith(u"負測")) and frag not in raw:
        bad.append((0, u"丁・帳目陳舊", frag))
        continue
    nf = _tk.norm(form)
    cnts = {k: c.count(nf) for k, c in CORP6}
    if kind == u"獨見":
        if cnts[canon] != 1 or sum(cnts.values()) != 1:
            bad.append((0, u"丁・獨見之宣稱不合", u"%s｜%s 見數 %s" % (form, canon, cnts)))
    mv = VOLIN.search(frag)
    if mv:
        want = mv.group(1)
        got = canonvol.vols(canon, anchor)
        wantn = canonvol.cn2int(want)
        if got != [wantn]:
            bad.append((0, u"丁・帳內之卷次不合器查", u"%s｜句作卷%s(%d)・%s 實在 %s" % (
                anchor, want, wantn, canon, u"・".join(canonvol.label(canon, v) for v in got) or u"查無")))

print(u"丁｜六典俱 0 見之宣稱 %d 句・形 %d 枚（俱 0 見 %d）・例外之帳 %d 條" % (
    len(claims4), n_form4, n_ok4, len(LEDGER4)))

print(u"管轄｜否定宣稱 %d 句（入帳 %d・豁免 %d）・帳 %d 條・關鍵詞 %d 枚" % (
    len(claims), n_hit, n_ex, len(LEDGER), n_kw))
if VERBOSE:
    for _k, _w in EXEMPT:
        print(u"  豁免｜%s｜%s" % (_k, _w))
if NEGTEST:
    caught = any(b[1] == u"四分律有見" for b in bad)
    caught2 = any(b[1].startswith(u"乙・") and u"有見" in b[1] for b in bad)
    caught3 = any(b[1].startswith(u"丙・") and u"有見" in b[1] for b in bad)
    caught4 = any(b[1].startswith(u"丁・宣稱六典") for b in bad)
    caught6 = any(b[1].startswith(u"丁・帳內之卷次不合器查") for b in bad)
    caught8 = any(b[1] == u"丁・獨見之宣稱不合" for b in bad)
    hit7 = [b[2] for b in bad if b[1] == u"丙・宣稱 0 見而語料有見" and u"白四羯磨" in b[2]]
    caught7 = bool(hit7)
    print(u"負測｜植『波羅夷』於四分帳，逮 %s（宜逮）" % (u"有" if caught else u"未逮"))
    print(u"負測・乙｜植『七日藥』於根有帳（此形本典 7 見），逮 %s（宜逮）" % (
        u"有" if caught2 else u"未逮"))
    print(u"負測・丙｜植『草覆地之白』為『0 見』之帳（律實有此形），逮 %s（宜逮）" % (
        u"有" if caught3 else u"未逮"))
    print(u"負測・丁｜植改版前之句『邪定・狂慧・乾慧三形六典俱 0 見』（邪定根有有見），逮 %s（宜逮）" % (
        u"有" if caught4 else u"未逮"))
    print(u"負測・丁卷｜帳植『卷三十二』（器查實在三十一），逮 %s（宜逮）" % (
        u"有" if caught6 else u"未逮"))
    print(u"負測・丁獨見｜帳植『波羅夷唯四分有一見』（四分實多見），逮 %s（宜逮）" % (
        u"有" if caught8 else u"未逮"))
    print(u"負測・丙拓（156）｜植『白四羯磨』為 0 見之新帳（四分通部 126 見），逮 %s（宜逮）"
          u"｜真答案：%s" % (u"有" if caught7 else u"未逮",
                          hit7[0][:96] if hit7 else u"—（未逮則無答案可點名）"))
    sys.exit(0 if (caught and caught2 and caught3 and caught4 and caught6 and caught7 and caught8) else 1)
print(u"判：否定宣稱俱入帳、俱經反查（四分・他部・散文・六典四帳）" if not bad else u"判：%d 事病" % len(bad))
for x in bad:
    print(u"  %s｜%s" % (x[1], x[2]))
if VERBOSE:
    for ln, sent in claims:
        print(u"  L%-5d %s" % (ln, sent.strip()[:64]))
    for ln, canon, s in claims2:
        print(u"  L%-5d 乙・%s｜%s" % (ln, canon, s[:58]))
    for ln, s, _o, _nw in claims3:
        got = [k for k in KEYS3 if k in _o]
        ex = [x[0] for x in EXEMPT3 if x[0] in _o]
        if got:
            tag = got[0]
        elif ex:
            tag = ex[0]
        elif any(z in _o for z in ZUSHI) and any(k in _o for k in BUKE):
            tag = u"祖師自限"
        else:
            tag = u"未入帳"
        print(u"  L%-5d 丙・%s %-8s｜%s" % (ln, u"新" if _nw else u"舊", tag[:8], s[:56]))
    for ln, s, fs in claims4:
        print(u"  L%-5d 丁・形 %s｜%s" % (ln, u"、".join(fs), s[:48]))
sys.exit(1 if bad else 0)
