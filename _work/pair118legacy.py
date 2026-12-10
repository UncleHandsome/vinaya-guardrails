#!/usr/bin/env python3
"""第一百一十八波殘留驗收；基準逐項檢查，--neg 逐項把新文回植舊文驗尺。"""
import re
import sys

import pair118fix as fix
import pair118fix2 as fix2
import pair118fix3 as fix3
import pair118fix4 as fix4
import pair118fix5 as fix5
import pair118fix6 as fix6
import pair118fix7 as fix7
import pair118fix8 as fix8
import pair118fix9 as fix9
import pair118fix10 as fix10
import pair118fix11 as fix11
import pair118fix12 as fix12
import pair118fix13 as fix13
import pair118fix14 as fix14
import pair118fix15 as fix15
import pair118fix16 as fix16
import pair118fix17 as fix17
import pair118fix18 as fix18

CRLF = "\r\n"
ALL_EDITS = (fix.EDITS + fix2.EDITS + fix3.EDITS + fix4.EDITS + fix5.EDITS +
             fix6.EDITS + [e for e in fix7.EDITS if e[1] in ("F1", "F2")] +
             fix8.EDITS + fix9.EDITS + fix10.EDITS + fix11.EDITS + fix12.EDITS +
             fix13.EDITS + fix14.EDITS + fix15.EDITS + fix16.EDITS +
             [e for e in fix17.EDITS if e[1] == "F2"] + fix18.EDITS)
SUPERSEDED = {
    label for i, (label, key, old, new, want) in enumerate(ALL_EDITS)
    if any(key == k2 and len(new) >= 20 and (old2 in new or new in old2) for _, k2, old2, _, _ in ALL_EDITS[i + 1:])
}
FINAL_EDITS = [edit for edit in ALL_EDITS if edit[0] not in SUPERSEDED]
EXTRA = [
    (u"附錄四・總數21條", "F2", "min", u"今表 **21 條**", 1),
    (u"附錄四・他部17條", "F2", "min", u"**他部經論 17 條**", 1),
    (u"第七階・28案29條目", "F2", "min", u"共 28 案；含分支共 29 條目", 1),
    (u"案例39・婦女同道行", "F2", "min", u"若比丘與婦女共期同一道行，乃至村間，波逸提。", 1),
    (u"跨冊・第五篇102清零", "F2", "max", u"第五篇 102", 0),
    (u"現前・合法受欲清零", "F2", "max", u"合法受欲", 0),
    (u"凡例・無標點誤標清零一", "F2", "max", u"原檔無標點，今依義斷句", 0),
    (u"凡例・無標點誤標清零二", "F2", "max", u"原檔無標點，今一仍其舊", 0),
    (u"覆鉢・反濫用偽律名清零", "F2", "max", u"覆鉢羯磨之反濫用條", 0),
    (u"案例101・西式引號清零", "F2", "max", u"‘還僧地", 0),
    (u"通報・重複句恰一", "F2", "eq", u"「除僧羯磨」所除者", 1),
    (u"覆藏・本書之解已標", "F2", "min", u"下述布帛、二受籌器與領投分立為現代防弊推演，非本律白文", 1),
    (u"心所・分析層已標", "F2", "min", u"限於法堂內之案件審析或個人觀心備忘", 1),
    (u"案52・誤飲增衍清零", "F1", "max", u"自恃降龍定力不知不覺", 0),
    (u"子案03・業習氣界說已立", "F1", "min", u"不能據此謂仍有業種受報", 1),
    (u"式叉二年・戒體無證斷言清零", "F2", "max", u"未滿二年輒受大戒者，自始不得戒", 0),
    (u"式叉二年・和上尼罪責已明", "F2", "min", u"和上尼於三羯磨竟犯波逸提", 1),
    (u"女性摩觸・第二僧殘已補", "F1", "min", u"縱未排精，亦依第二僧殘", 1),
    (u"殺戒・非自戕清零", "F1", "max", u"自殺（自手殺人，非自戕）", 0),
    (u"案70・神光增衍清零", "F1", "max", u"現慈悲神光令其肉瘡", 0),
    (u"案70・四查驗偽律名清零", "F1", "max", u"非時食肉四查驗", 0),
    (u"案70・發露增衍清零", "F1", "max", u"病僧當庭發露懺悔口腹之貪", 0),
    (u"案11・不憶神足已補", "F1", "min", u"蓮華色不憶，有神足後乃知", 1),
    (u"案11・血泊增衍清零", "F1", "max", u"昏死於血泊之中", 0),
    (u"案11・復明機制獨斷清零", "F1", "max", u"是信力自復，非佛以神通力為之", 0),
    (u"案11・禁令歸真", "F1", "min", u"比丘尼不應至阿蘭若處", 1),
    (u"案16・移座時辰增衍清零", "F1", "max", u"移座門板後屏處坐、露地對坐數時辰", 0),
    (u"案21・證果殘留清零", "F1", "max", u"最終證得無漏解脫", 0),
    (u"案21・乞解記事已補", "F1", "min", u"從僧乞解不見罪舉與不懺悔舉", 1),
    (u"案21・無界牽馬摘要清零一", "F1", "max", u"自恃伴佛牽馬之開創功勳", 0),
    (u"案21・無界牽馬摘要清零二", "F1", "max", u"它自恃早年伴佛牽馬的從龍之功", 0),
    (u"案21・無界牽馬照鏡清零", "F1", "max", u"牽過白馬的功勳", 0),
    (u"案89・三次枯樹清零", "F1", "max", u"三次道旁枯樹阻軍", 0),
    (u"心印・勤學無憂轉譯橋已立", "F1", "min", u"非謂原句在說罪咎消解或復權", 1),
    (u"戒數・卷一界說已立", "F1", "min", u"比丘尼別解脫戒三百四十八條另計", 1),
    (u"戒數・卷二界說已立", "F2", "min", u"比丘尼別解脫戒三百四十八條另計", 1),
    (u"戒數・佛制無本位清零", "F1", "max", u"佛制二百五十戒", 0),
    (u"戒數・聲聞總稱清零", "F2", "max", u"聲聞二百五十戒如地", 0),
    (u"45／82・同條主卡已標", "F1", "min", u"同出卷十二波逸提第二十一條", 1),
    (u"但意・無出處宣告清零一", "F1", "max", u"公堂恪守自制，宣告**「但意，無犯。而不應生如是意」**；", 0),
    (u"但意・無出處宣告清零二", "F1", "max", u"一律宣告**「但意，無犯。而不應生如是意」**；", 0),
    (u"舍羅・事前禁籌清零", "F2", "max", u"知非法比丘多，絕對不得發籌", 0),
    (u"舍羅・計票後求援已明", "F2", "min", u"即應作亂已便起去", 1),
    (u"捨墮・一概當眾捨清零", "F2", "max", u"須當眾捨與僧並對首發露悔過", 0),
    (u"捨墮・依戒交割已明", "F2", "min", u"須依各戒捨法交割", 1),
    (u"還俗・中途續行已補", "F2", "min", u"已行摩那埵日便止，未行日應還續行", 1),
    (u"還俗・模型三混軌清零", "F2", "max", u"六夜摩那埵服滿中途還俗者", 0),
    (u"兒少・實際接獲人通報已明", "F2", "min", u"實際知情之執事、長老或值日人員", 1),
    (u"阿難・五百年倒寫清零", "F2", "max", u"致正法減損五百年", 0),
    (u"阿難・先禮佛身誤稱清零", "F2", "max", u"聽女人先禮佛身之過", 0),
    (u"阿難・三辭款名歸真", "F2", "min", u"三辭佛請作「供養人」", 1),
    (u"索引・跨篇補名已立", "F2", "min", u"68、69、70、72 為藥／法犍度", 1),
    (u"索引・案例85同條註唯一", "F2", "eq", u"**〔同條之別〕** 此與〔案例 63〕同", 1),
    (u"名相・說明十三補全詞形", "F2", "min", u"『式叉摩那』與『式叉摩尼』", 1),
    (u"名相・摩那摩尼簡稱清零", "F2", "max", u"『摩那』與『摩尼』", 0),
    (u"破僧・依五逆滅擯清零", "F1", "max", u"首惡依五逆宣告滅擯除名", 0),
    (u"破僧・十三難滅擯已明", "F1", "min", u"首惡依十三難「破僧」事由宣告滅擯除名", 1),
    (u"破僧・戒體自壞斷言清零一", "F1", "max", u"犯五逆無間極刑，戒體當下崩解自壞", 0),
    (u"破僧・戒體自壞斷言清零二", "F1", "max", u"現職僧人犯五逆重罪，戒體崩解自壞", 0),
    (u"破僧・業道律制分層已立", "F1", "min", u"不得以「五逆」逕作律制罪名", 1),
    (u"性罪・不知戒過寬清零一", "F1", "max", u"性罪雖不知，仍不免", 0),
    (u"性罪・不知戒過寬清零二", "F1", "max", u"縱不自知做錯而具足染心事成者，同結波羅夷", 0),
    (u"性罪・想差增上慢界說已立", "F1", "min", u"客體想差及大妄語增上慢仍依各戒明文處斷", 1),
    (u"破僧・卷二五逆罪成清零", "F2", "max", u"五逆罪成", 0),
    (u"破僧・卷二首犯極刑清零", "F2", "max", u"首犯極刑滅擯", 0),
    (u"破僧・卷二僧殘要件已明", "F2", "min", u"卷四之第十、十一僧殘各依其要件成立", 1),
    (u"事諍・唯一法定滅法清零", "F2", "max", u"唯一法定滅法", 0),
    (u"事諍・隨所犯界說已立", "F2", "min", u"以一切滅滅，隨所犯", 1),
    (u"十三難・一概自始無效清零一", "F2", "max", u"受者自始未得戒體，發覺之當日", 0),
    (u"十三難・一概自始無效清零二", "F2", "max", u"和尚授戒自始無效", 0),
    (u"十三難・個別處理已明", "F2", "min", u"已授者依律個別處理", 1),
    (u"賊住・犯邊罪混入清零", "F2", "max", u"或受戒後犯波羅夷極刑，隱匿不報猶混在大眾中說戒受供者", 0),
    (u"賊住・自始無效斷言清零", "F2", "max", u"受戒後犯波羅夷隱藏不發露猶在眾中受供者。受戒自始無效", 0),
    (u"犯邊罪・自始無效斷言清零", "F2", "max", u"隱瞞前科再來乞戒者，受戒自始無效", 0),
    (u"通道二・循環方案清零", "F2", "max", u"或依通道一解界重結", 0),
    (u"通道二・重啟條件已明", "F2", "min", u"解界重結僅在杯葛解除", 1),
    (u"小界・舊圖題清零", "F2", "max", u"小界法定容量與事畢即解原則", 0),
    (u"小界・出罪戒場分流已明", "F2", "min", u"出罪戒場非小界，不套此即解原則", 1),
    (u"小界・小界出罪例清零", "F2", "max", u"在某寮房結小界出罪", 0),
    (u"與欲・多人受欲界說已立", "F2", "min", u"一人得受多人欲", 1),
    (u"與欲・全員在場舊稱清零", "F2", "max", u"清淨和合僧全員在場", 0),
    (u"81A・三次收鞘增衍清零", "F2", "max", u"三次拔劍、三次收劍入鞘", 0),
    (u"81A・自始阻卻清零", "F2", "max", u"自始阻卻殺人重罪", 0),
    (u"81A・前方便譬喻已立", "F2", "min", u"方便不殺，偷蘭遮", 1),
    (u"專題01・敘事佛判混句清零", "F2", "max", u"疑，佛言：一切波羅夷！", 0),
    (u"專題06・敘事佛判混句清零", "F2", "max", u"即便行婬，疑，佛言：汝犯波羅夷", 0),
    (u"專題15・敘事佛判混句清零", "F2", "max", u"比丘即為和合令懺悔，疑，佛言：為懺悔故無犯", 0),
    (u"十三難・總稱自始不可得清零", "F1", "max", u"凡具備者終身駁回，戒體自始不可得", 0),
    (u"十三難・已授個別處理已明", "F1", "min", u"已受者依律個別處理", 1),
    (u"十三難・五逆律文邊界已明", "F1", "min", u"律白文對五逆之處理", 1),
    (u"龍王・神識承載獨斷清零", "F2", "max", u"自始無法在法界中納受、維持金剛不壞之無作戒體", 0),
    (u"龍王・自始無效標題清零", "F2", "max", u"法律效力宣告（自始無效與滅擯）", 0),
    (u"龍王・不應受與滅擯已明", "F2", "min", u"佛宣告畜生不應出家受具足戒", 1),
    (u"缺席・自動列二級清零一", "F2", "max", u"，通報十方僧伽列為**組織防衛隔離（二級，本書之解）**", 0),
    (u"缺席・自動列二級清零二", "F2", "max", u"畏罪逃逸經三次合法傳喚不到者，同此二級", 0),
    (u"缺席・卷一先隔離清零", "F1", "max", u"先隔離，俟定讞再除名", 0),
    (u"缺席・卷二不得逕列已明", "F2", "min", u"不得逕列二級隔離", 1),
    (u"缺席・卷一不得逕作已明", "F1", "min", u"不得逕作二級", 1),
    (u"缺席・質證反詰界說已立", "F2", "min", u"缺席不等於已完成當庭質證或三度反詰", 1),
    (u"五逆・神識創傷舊標清零", "F2", "max", u"五逆無間重罪（五事·神識創傷）", 0),
    (u"五逆・五逆性罪戒體混句清零", "F2", "max", u"犯下五逆或性罪，其戒體於表業成辦之剎那已崩解自壞", 0),
    (u"五逆・極刑案舊題清零", "F2", "max", u"五逆無間極刑案", 0),
    (u"五逆・衝突性質極刑清零", "F2", "max", u"五逆無間極刑）", 0),
    (u"五逆・盲從阻卻極刑清零", "F2", "max", u"阻卻五逆極刑", 0),
    (u"五逆・卷首分層已立", "F2", "min", u"四根本性罪之戒體自壞與破僧之業道判定不混為一罪", 1),
    (u"五逆・判決業道已明", "F2", "min", u"本書判二事屬五逆業道", 1),
    (u"五逆・警告極刑修辭清零", "F1", "max", u"逕行扣以提婆達多之五逆極刑", 0),
    (u"式叉二年・卷一舊斷言清零", "F1", "max", u"若未滿二年輒受具者，受者自始不得大戒", 0),
    (u"式叉二年・卷一罪責已明", "F1", "min", u"和上尼於三羯磨竟犯波逸提", 1),
    (u"指標・阿利吒錯章清零", "F1", "max", u"本冊第五章白四羯磨如法三諫", 0),
    (u"指標・阿利吒正確章已明", "F1", "min", u"本冊第七章【子案01】白四羯磨如法三諫", 1),
    (u"指標・善意信賴錯章清零", "F1", "max", u"姊妹篇《如法推尋》第一篇第二章第二節", 0),
    (u"指標・善意信賴正確章已明", "F1", "min", u"姊妹篇《如法推尋》第一章第二節", 1),
    (u"十三難・卷二神識承載斷言清零", "F2", "max", u"導致其**神識自始無法承載比丘清淨戒體**", 0),
    (u"十三難・卷二白文界說已明", "F2", "min", u"律白文對十三難只明不應受與已受滅擯", 1),
    (u"矩陣・第六階舊標籤清零", "F2", "max", u"第六階：第三值教誡防護", 0),
    (u"矩陣・第六階非處分已明", "F2", "min", u"第六階：無犯教誡／因緣備查（非處分", 1),
    (u"保密・三條舊稱清零", "F2", "max", u"保密特權之法定排除（三條界線）", 0),
    (u"保密・四條新稱已立", "F2", "min", u"保密特權之法定排除（四條界線）", 1),
    (u"案例51・逃稅舊名清零", "F2", "max", u"私度關逃稅", 0),
    (u"案例51・賊伴道行新名已立", "F2", "min", u"〔案例 51〕與賊伴共期道行", 4),
    (u"案例36・罪處所誤掛清零", "F2", "max", u"僧團與之罪處所羯磨", 0),
    (u"案例48・屏處露地分支已補", "F2", "min", u"本卡錄「食家中有寶強安坐」", 1),
    (u"案例67・堅牢分支已補", "F2", "min", u"本卡錄「為守護故止宿」", 1),
    (u"癡軸・案例91舊條目清零", "F2", "max", u"〔案例 91〕高勝受託遺產裁量偏差、", 0),
    (u"癡軸・25案26條目已明", "F2", "min", u"共 25 案；含分支共 26 條目", 1),
    (u"81A・三還鞘摘要清零", "F2", "max", u"三拔劍三還鞘", 0),
    (u"鏡卡・產尼差伴舊稱清零", "F2", "max", u"部派之鏡・產尼差伴", 0),
    (u"鏡卡・產尼差伴新稱已立", "F2", "min", u"部派之卡・產尼差伴", 1),
    (u"正理五・出佛身血分流已明", "F2", "min", u"出佛身血另歸五逆業道", 1),
    (u"正理八・最高位階舊稱清零", "F2", "max", u"正理八（斷漏為的）之最高位階", 0),
    (u"二諦・真諦清白清零", "F2", "max", u"守住真諦清白", 0),
    (u"密室・二級四要件已補", "F2", "min", u"必須具備四要件", 1),
    (u"除名・舉不延長僧籍已明", "F2", "min", u"除名後不以此舉延長僧籍", 1),
    (u"大妄語・純妄語須自白已明", "F2", "min", u"純大妄語須自白", 1),
    (u"二級・未定讞自動隔離清零", "F2", "max", u"其未能取得有罪定讞者，依二級隔離處理", 0),
    (u"菩薩律儀・不另立審判軌已明", "F2", "min", u"菩薩律儀不另立審判軌", 1),
    (u"菩薩律儀・離此無別戒清零", "F2", "max", u"離此更無別菩薩戒", 0),
    (u"與學・破曉時限清零", "F2", "max", u"於當日破曉前主動奔赴僧前發露認咎", 0),
    (u"與學・三乞白四已明", "F2", "min", u"向僧三乞，經白四羯磨授予", 1),
    (u"與學・來不來無犯已明", "F2", "min", u"不來者彼此無犯", 1),
    (u"小界・人散即捨舊說清零", "F2", "max", u"人散即捨", 0),
    (u"小界・後續全體無效清零", "F2", "max", u"忘解小界則後續大界羯磨無效", 0),
    (u"覆藏・過明相即波逸提清零", "F2", "max", u"過一明相即結波逸提", 0),
    (u"象力・罪處所羯磨已恢復", "F2", "min", u"僧團並與罪處所白四羯磨", 1),
    (u"矩陣・第六階13案已明", "F2", "min", u"第六階：無犯教誡／因緣備查（非處分，共 13 案）", 1),
    (u"非染污・39案44條目已明", "F2", "min", u"共 39 案；含分支共 44 條目", 1),
    (u"問遮・十六遮十事舊稱清零", "F2", "max", u"十六遮之要，本節撮列十事", 0),
    (u"問遮·賊在逃舊條清零", "F2", "max", u"為賊而犯罪在逃者", 0),
    (u"問遮・本律九事已明", "F2", "min", u"本律問遮九事", 1),
    (u"四瑕疵・徵詢中斷歸羯磨如法", "F2", "min", u"徵詢中斷而未從頭重起，屬羯磨如法之瑕疵", 1),
    (u"指針・禁與欲第一章第二節已明", "F2", "min", u"結界、解界亦嚴禁與欲，見第一章第二節", 1),
    (u"舍羅・法定廢票舊標清零", "F2", "max", u"法定廢票清單", 0),
    (u"舍羅・逐票絕對廢除清零", "F2", "max", u"在法律上定為絕對廢票", 0),
    (u"舍羅・本律十款已明", "F2", "min", u"本律列十種不如法捉舍羅", 1),
    (u"覆藏・器形本書之解已明", "F2", "min", u"本律只明「應覆藏行舍羅」", 1),
    (u"舍羅・第二章事前禁籌清零", "F2", "max", u"知非法比丘多，絕對嚴禁發籌", 0),
    (u"王子無畏・治病問答本律已證", "F2", "min", u"本律卷五十五調部實有", 1),
    (u"王子無畏・本地無文舊說清零", "F2", "max", u"此問答本地《四分律》六十卷無文", 0),
    (u"專題13・餘語觸惱標題已同步", "F2", "min", u"〔專題 13〕餘語與觸惱", 2),
    (u"專題13・先觸惱後餘語舊序清零", "F2", "max", u"受僧白作「觸惱」之名後，仍作餘語", 0),
]


def census_errors(texts):
    errors = []
    lines = texts["F2"].replace("\r\n", "\n").split("\n")
    for i, line in enumerate(lines):
        if line.lstrip().startswith(u"*   **第七階：清淨開許"):
            ids = re.findall(u"〔案例 (\\d{2,3})〕", lines[i + 1])
            if len(set(ids)) != 28 or len(ids) != 29:
                errors.append(u"第七階・實際案條數不合")
            break
    start = next((i for i, line in enumerate(lines) if line.startswith(u"## 附錄四")), None)
    if start is not None:
        rows = 0
        for line in lines[start:]:
            if line.startswith(u"> **【表後校勘記】**"):
                break
            if line.startswith(u"| **"):
                rows += 1
        if rows != 21:
            errors.append(u"附錄四・實際資料列數不合")
    start = next((i for i, line in enumerate(lines)
                  if line.startswith(u"#### 3. 【癡心所】")), None)
    end = next((i for i, line in enumerate(lines)
                if line.startswith(u"#### 4. 【慢心所】")), None)
    if start is not None and end is not None:
        ids = []
        for line in lines[start + 1:end]:
            ids.extend(re.findall(u"〔案例 (\\d{2,3})〕", line))
        if len(ids) != 23 or len(set(ids)) != 22:
            errors.append(u"癡軸・實際案條數不合")
    start = next((i for i, line in enumerate(lines)
                  if line.startswith(u"*   **第六階：")), None)
    end = next((i for i, line in enumerate(lines)
                if line.startswith(u"*   **第七階：")), None)
    if start is not None and end is not None:
        ids = []
        for line in lines[start + 1:end]:
            ids.extend(re.findall(u"〔案例 (\\d{2,3})〕", line))
        if len(ids) != 15 or len(set(ids)) != 15:
            errors.append(u"第六階・實際案數不合")
    start = next((i for i, line in enumerate(lines)
                  if line.startswith(u"#### 9. 【非染污端】")), None)
    end = next((i for i in range(start + 1, len(lines))
                if lines[i].startswith(u"### ")), None) if start is not None else None
    if start is not None and end is not None:
        ids = []
        for line in lines[start + 1:end]:
            ids.extend(re.findall(u"〔案例 (\\d{2,3})〕", line))
        if len(ids) != 44 or len(set(ids)) != 40:
            errors.append(u"非染污端・實際案條數不合")
    return errors


def edit_failed(text, old, new, want):
    return text.count(new) < want or (old not in new and text.count(old) > 0)


def extra_failed(text, kind, needle, want):
    got = text.count(needle)
    if kind == "min":
        return got < want
    if kind == "max":
        return got > want
    return got != want


def audit(texts):
    errors = []
    for label, key, old, new, want in FINAL_EDITS:
        if edit_failed(texts[key], old, new, want):
            errors.append(label)
    for label, key, kind, needle, want in EXTRA:
        if extra_failed(texts[key], kind, needle, want):
            errors.append(label)
    return errors + census_errors(texts)


def main():
    texts = {k: fix.read_book(k) for k in ("F1", "F2")}
    errors = audit(texts)
    if errors:
        for e in errors:
            print(u"✗ " + e)
        raise SystemExit(1)
    print(u"✓ 基準：%d 項全合" % (len(FINAL_EDITS) + len(EXTRA) + 5))
    if "--neg" not in sys.argv[1:]:
        return
    missed = []
    for label, key, old, new, want in FINAL_EDITS:
        trial = dict(texts)
        trial[key] = trial[key].replace(new, old)
        if not edit_failed(trial[key], old, new, want):
            missed.append(label)
    for label, key, kind, needle, want in EXTRA:
        trial = dict(texts)
        if kind == "min":
            trial[key] = trial[key].replace(needle, u"")
        elif kind == "max":
            trial[key] = needle + trial[key]
        else:
            trial[key] = trial[key].replace(needle, needle + needle)
        if not extra_failed(trial[key], kind, needle, want):
            missed.append(label)
    trial = dict(texts)
    trial["F2"] = trial["F2"].replace(
        u"〔案例 40〕羅睺羅廁夜救幼（佛許共二宿／三宿明相前避去）、", u"")
    if u"第七階・實際案條數不合" not in census_errors(trial):
        missed.append(u"第七階・實際案條數不合")
    trial = dict(texts)
    trial["F2"] = trial["F2"].replace(
        u"| **菩薩律儀·恭敬專精不違犯** | 《瑜伽師地論·菩薩地》（本地檔《瑜珈菩薩戒》） | 「是諸菩薩，從他正受戒律儀已，由善清淨求學意樂、菩提意樂、饒益一切有情意樂，生起最極尊重恭敬，從初專精，不應違犯。」 | 確立菩薩於所受律儀應尊重恭敬、專精修學，不以大乘心戒廢棄身口戒相。 |" + CRLF, u"")
    if u"附錄四・實際資料列數不合" not in census_errors(trial):
        missed.append(u"附錄四・實際資料列數不合")
    trial = dict(texts)
    trial["F2"] = trial["F2"].replace(
        u"〔案例 62〕聽諍彈指、〔案例 101〕僧地入己。",
        u"〔案例 62〕聽諍彈指、〔案例 91〕高勝受託遺產裁量偏差、〔案例 101〕僧地入己。")
    if u"癡軸・實際案條數不合" not in census_errors(trial):
        missed.append(u"癡軸・實際案條數不合")
    trial = dict(texts)
    trial["F2"] = trial["F2"].replace(u"〔案例 97〕金布祇園、", u"")
    if u"第六階・實際案數不合" not in census_errors(trial):
        missed.append(u"第六階・實際案數不合")
    trial = dict(texts)
    trial["F2"] = trial["F2"].replace(
        u"〔案例 46〕〔案例 39〕", u"〔案例 46〕〔案例 46〕〔案例 39〕")
    if u"非染污端・實際案條數不合" not in census_errors(trial):
        missed.append(u"非染污端・實際案條數不合")
    if missed:
        for label in missed:
            print(u"✗ 未逮：" + label)
        raise SystemExit(1)
    total = len(FINAL_EDITS) + len(EXTRA) + 5
    print(u"牙列：針 %d・逮 %d・欠 0" % (total, total))


if __name__ == "__main__":
    main()
