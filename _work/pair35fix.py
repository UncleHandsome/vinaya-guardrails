# -*- coding: utf-8 -*-
"""第三十五波・外路第三十五報告之七刀：
  A 巍然無暇 ➔ 巍然無瑕（錯字）
  B Aviññatti-sīla ➔ Avijñapti-śīla（並注明北傳有部／南山之法相；南傳無此名目）
  C 四種諍（Catūhi adhikaraṇehi）➔ Cattāri adhikaraṇāni（主格複數）
  D Manasikāra ➔ Manaskāra（凡例自宣告『唯識心所從梵語』，此詞舊作巴利拼法）
  E 安居七日法：補明『各人自其安居界所受之七日，非全團共七日』
  F 親教迴避：補『應迴避者須於唱白前肉身步出大界或依法與欲；坐界內而不表態仍是別眾』
  G 卷一凡例第六條：正文間取今語為喻者，皆屬法相比擬，非醫學診斷、不得引為定罪之據

用法：python -X utf8 _work/pair35fix.py [--write]
"""
import hashlib
import os
import shutil
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
J1 = os.path.join(ROOT, u"起心動念：四分律的心智顯微鏡與唯識解剖.txt")
J2 = os.path.join(ROOT, u"如法推尋：僧伽憲政、法權審理與修復正義.txt")
BAK = os.path.join(ROOT, "_archive", u"備份", u"AI清理前")
WRITE = "--write" in sys.argv

FIXES = [
    (J2, u"巍然無暇！", u"巍然無瑕！", u"A 無瑕", 1),
    (J2, u"「無作戒體（Aviññatti-sīla）」",
     u"「無作戒體（Avijñapti-śīla；此屬北傳有部與南山律宗之法相，南傳無此名目）」",
     u"B 無作戒體", 1),
    (J2, u"四種諍（Catūhi adhikaraṇehi）", u"四種諍（Cattāri adhikaraṇāni）", u"C 四諍主格", 1),
    (None, u"Manasikāra", u"Manaskāra", u"D 作意梵拼", 3),
    (J2, u"受七日法入境，往返及出罪全期原則上不得超過七日",
     u"受七日法入境（七日法者，各人自其安居界所受之七日，非謂全團共七日），往返及出罪全期原則上不得超過七日",
     u"E 七日法", 1),
    (J2, u"直系師徒有利益衝突者強制迴避。應迴避而未迴避，羯磨無效，移轉客僧專案。",
     u"直系師徒有利益衝突者強制迴避。**應迴避者，須於唱白前肉身步出大界，或依法與欲；"
     u"坐於界內而不表態者，仍是界內別眾，羯磨不成**。應迴避而未迴避，羯磨無效，移轉客僧專案。",
     u"F 迴避出界", 1),
    (J1, u"本冊正文一依律典原生法相與唯識心所之語彙，不引外來學科之名。",
     u"本冊正文一依律典原生法相與唯識心所之語彙；其為溝通今人，間取今語為喻（如「被動攻擊」「解離」之屬），"
     u"皆屬法相比擬，**非醫學診斷，亦不得引為定罪之據**——涉責任能力者，依良醫診斷（見姊妹篇《如法推尋》第二階「心疾之檢」）。",
     u"G 今語免責", 1),
]

files = {}
for path, old, new, tag, want in FIXES:
    paths = [path] if path else [J1, J2]
    for p in paths:
        b = files.get(p) or open(p, "rb").read()
        files[p] = b
        n = b.decode("utf-8").count(old)
        if path:                       # 指定檔：須恰 want
            ok = (n == want)
            shown = n
        else:                          # 跨兩冊合計：先記，稍後合計驗
            ok, shown = True, n
        print(u"%s｜%s：命中 %d" % (tag, os.path.basename(p)[:10], shown))
        if not ok:
            raise SystemExit(u"✗ 錨數不合：%s（得 %d，應 %d）" % (tag, n, want))
if not FIXES[3][0]:
    total = sum(files[p].decode("utf-8").count(FIXES[3][1]) for p in (J1, J2))
    print(u"D 作意梵拼：兩冊合計 %d（應 3）" % total)
    if total != 3:
        raise SystemExit(u"✗ D 錨數不合")

for path in files:
    b = files[path]
    txt = b.decode("utf-8")
    for p2, old, new, tag, want in FIXES:
        if p2 is None or p2 == path:
            txt = txt.replace(old, new)
    nb = txt.encode("utf-8")
    if nb.count(b"\r\n") != b.count(b"\r\n"):
        raise SystemExit(u"✗ 換行數變動：%s" % os.path.basename(path))
    print(u"  %s｜%s → %s｜%d → %d B"
          % (os.path.basename(path), hashlib.sha256(b).hexdigest()[:12],
             hashlib.sha256(nb).hexdigest()[:12], len(b), len(nb)))
    if WRITE:
        if not os.path.isdir(BAK):
            os.makedirs(BAK)
        shutil.copyfile(path, os.path.join(BAK, os.path.basename(path) + ".pre_a35"))
        with open(path, "wb") as f:
            f.write(nb)

print(u"\n%s" % (u"已落盤（備份 .pre_a35）" if WRITE else u"乾跑：未寫檔"))
