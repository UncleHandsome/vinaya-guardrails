# -*- coding: utf-8 -*-
"""第 172 輪・落地覆核（唯讀）：165〜171 諸刀之今態，逐條以「舊形須 0・新形須見」自證。"""
import os as _hp_os, sys as _hp_sys; _hp_sys.path.insert(0, _hp_os.path.dirname(_hp_os.path.dirname(_hp_os.path.abspath(__file__)))); import hulan_path as HP  # hulan-path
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


chk(u"165 偽引五處盡刪",
    gone=[u"效古德語氣自為之文", u"效《城喻經》語氣自為之文", u"無戒之定，是邪定"])
chk(u"165 附記表歸位",
    gone=[u"| 部派對照與異文比較 | 十一 |", u"| 環境、器具與微觀慈悲 | 十 |"],
    want=[u"| 環境、器具與微觀慈悲 | 五 |", u"| 組織治理與人才制度 | 六、九、十 |",
          u"| 公共形象與信任資產 | 八 |", u"| 個人修持與身心管理 | 二、三、七 |"])
chk(u"166 腳本路徑不上印面", gone=[u"_work/gen_appendix.py", u"_work/hlregister.py"])
chk(u"166 附錄乙部三篇",
    want=[u"## 乙、比丘尼戒本：八提舍尼", u"## 乙、比丘尼戒本：百眾學法",
          u"## 乙、比丘尼戒本：七滅諍法", u"合 598 號"])
chk(u"167 兩章矩陣補案例九",
    want=[u"【板塊五：世俗遊觀與僧相界線】── 案例九", u"【防線五：依止授戒與程序信義】── 案例九",
          u"新版五大防護板塊矩陣", u"新版五大核心防線矩陣"])
chk(u"167 覓罪相指案例四", want=[u"5. 覓罪相　｜書中：第十章案例四"])
chk(u"168 未覆核不掛號", gone=[u"T22n1431"])
chk(u"168 題記補條次", want=[u"第四大妄語戒之初制，世尊呵責婆裘河邊安居比丘"])
chk(u"168 性遮兼具", want=[u"性遮不是黑白二分，僧殘尤其不可一刀切"])
chk(u"168 五部之名辨", want=[u"此「五部」乃欄目之名，非部數之限"])
chk(u"169 鏡像索引 23 面", want=[u"盡列書中諸鏡，凡23面", u"此23題皆取五分與本律可對者而列"])
chk(u"170 自序章號", gone=[u"本書第九章解剖過兩條相反而成的戒"],
    want=[u"本書第八章與第九章解剖過兩條相反而成的戒"])
chk(u"170 自序戒相部屬", gone=[u"在暗室中與異性單獨站立"],
    want=[u"與異性在屏處、露地獨坐"])
chk(u"170 八敬法之地", want=[u"釋翅瘦尼拘律園", u"為八敬法之第一條結成罰則"])
chk(u"170 梵巴體例", want=[u"（原典語音之標註）"],
    gone=[u"「提舍尼」在梵語中意為", u"迦羅比丘尼，梵語 Kālā"])
chk(u"170 偷蘭遮補位", want=[u"偷蘭遮不在五重之數，非謂律無此罪"])
chk(u"170 尼不別住", want=[u"又有一層須辨：尼不別住"])
chk(u"170 雙系統之辨", want=[u"所自動化者唯身口之形式，不是覺知本身"])
# 170 之「塔事在 2～8」原係依錯表所改，176 輪已正；此目隨之改判（驗收單不可存錯期望）
chk(u"176 百眾學號次歸正",
    want=[u"著衣與行止（第1～25條）", u"齊整著涅槃僧、齊整著三衣（第1、2條）",
          u"眾學法第49、50、51條", u"1. 「當齊整著涅槃僧，式叉迦羅尼。」",
          u"2. 「當齊整著三衣，式叉迦羅尼。」", u"100. 「人持蓋，不應為說法，除病，尸叉罽賴尼。」",
          u"全篇實有 100 個先後獨立的宣說單元"],
    gone=[u"第49～100條之威儀與開緣", u"塔事與行止穿衣", u"不依後人科判所編百法之次",
          u"附·有文而未可繫號者", u"62～100. （律文合見前條，未別宣）",
          u"1. （與前部共戒，律文但云義如上，不別宣）　｜書中：－"])
chk(u"170 尼捨墮27校註", want=[u"校註：第27條之歸屬須辨"])
chk(u"172 日式中黑盡除", gone=[chr(0x30FB)])
chk(u"171 現代著作登記",
    want=[u"## 附·本書所稱現代著作之登記", u"| 理查·塞勒、卡斯·桑斯坦 | 助推 | Nudge |",
          u"| 坦尼沙羅尊者 | 佛教僧伽法典 | The Buddhist Monastic Code |"])

chk(u"173 舊稿論戰痕跡盡除", gone=[u"舊稿", u"今削去"])
chk(u"173 驗孕棒之喻已刪", gone=[u"驗孕棒"])
chk(u"173 無邊最高級收限", gone=[u"人類歷史上最頂級"])
chk(u"173 天魔存否之自限", want=[u"律記天魔，本書不斷其有無"])
chk(u"173 二法之現代風險", want=[u"此二法移植於今，各有其險"])
chk(u"173 淨人異化之辨", want=[u"然此制亦有其異化，須併記之"])
chk(u"173 十六遮之階級妥協", want=[u"此遮亦有一層歷史的妥協"])
chk(u"173 自恣之法律風險", want=[u"再有一層是法律的，尤須提醒"])
chk(u"173 奧德修斯連捨戒開緣", want=[u"聽捨戒還家**」，其後欲復出家者仍聽度之"])
chk(u"173 對勘偏重自註", want=[u"（對勘之偏重，須自陳）"])
chk(u"174 導讀矩陣數歸五大", gone=[u"各立四大防護之矩陣表"],
    want=[u"各立五大防護板塊之矩陣表"])
chk(u"174 草覆糞喻不敢斷獨創", want=[u"不敢斷為獨創"])
chk(u"174 校核之底補五分律", want=[u"彌沙塞部（化地部）《五分律》（大正藏 T22n1421，三十卷）"])
chk(u"174 梵巴不混於同段", gone=[u"Duṣkṛta"], want=[u"Dukkaṭa", u"程序之名（別住 Parivāsa、摩那埵 Mānatta）"])
chk(u"174 微型道場四人前置", want=[u"連服刑之資格亦無從合法開啟"])
chk(u"174 一事不二罰辨階梯", want=[u"然此非謂處分永不升級"])
chk(u"174 五錢守比例", want=[u"乃**死刑之線**，非今日公訴之起訴線"])
chk(u"174 十二歲兩面讀", want=[u"然此制須兩面讀"])
chk(u"174 受眾收周延", want=[u"此書主要是寫給未受戒的人看的"])
chk(u"174 十一章題記中性標記", want=[u"（本書題記，非經律逐字之文）"])
_n_mark = T.count(u"（本書題記，非經律逐字之文）")
if _n_mark != 11:
    bad += 1
    print(u"✗ 174 題記標記須 11 處，實 %d" % _n_mark)
else:
    ok += 1
    print(u"✓ 174 題記標記 11 處")

print(u"\n== 落地覆核：%d 合・%d 不合" % (ok, bad))
A = next(i for i, s in enumerate(L) if s.startswith(u"# 附錄"))
print(u"全書 %d 行｜附錄起 L%d｜案例 %d｜章 %d"
      % (len(L), A + 1, sum(1 for s in L[:A] if s.startswith(u"#### 案例")),
         sum(1 for s in L[:A] if re.match(u"^# 第[一二三四五六七八九十]+章", s))))
sys.exit(1 if bad else 0)