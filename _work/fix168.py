# -*- coding: utf-8 -*-
"""第 168 輪：外路審稿四刀（文獻自律・題記出處・性遮兼具・五部之名）＋立「未覆核而掛號」之尺。

①L4229 稱未及逐覆而掛 T22n1431，直撞凡例「未覆核者不得掛號」——刪其號，存其書名。
②第五章題記「《四分律·波羅夷法》之初制」實為第四大妄語戒之初制（語料可核），補其條次。
③性遮非黑白二分：僧殘諸條多兼具性惡，舊文「其餘…全部屬於遮戒」未留中間地帶，補一按。
④【五部多棱鏡】之名與面內實列之部數（五或六）須辨：名是欄目之名，非部數之限。
用法：python -X utf8 _work/fix168.py [--go]
"""
import os as _hp_os, sys as _hp_sys; _hp_sys.path.insert(0, _hp_os.path.dirname(_hp_os.path.dirname(_hp_os.path.abspath(__file__)))); import hulan_path as HP  # hulan-path
import io
import os
import sys
import hashlib

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = _hp_os.path.dirname(_hp_os.path.dirname(_hp_os.path.abspath(__file__)))
GO = u"--go" in sys.argv
NL = u"\r\n"

raw = io.open(HP.SRC, "rb").read()
L = raw.decode("utf-8-sig").split(NL)

CUTS = [
    (u"甲一・未覆核者不掛號（凡例 L75 之約）",
     u"其說在《四分比丘尼戒本》（大正藏 T22n1431），本書校核之底未收此典，其文未及逐覆，故存其數而識所出。",
     u"其說在《四分比丘尼戒本》，本書校核之底未收此典，其文未及逐覆，故存其數而識所出；"
     u"依凡例「未覆核者不得掛號」，此處但識其書，不標冊號。"),
    (u"甲二・題記出處補條次（語料核：婆裘河邊大妄語之初制）",
     u"——《四分律·波羅夷法》之初制，世尊呵責婆裘河邊安居比丘",
     u"——《四分律·波羅夷法》第四大妄語戒之初制，世尊呵責婆裘河邊安居比丘"),
    (u"甲三・五部多棱鏡之名辨（凡例）",
     u"與一面並列數部之【五部多棱鏡】。**",
     u"與一面並列數部之【五部多棱鏡】（此「五部」乃欄目之名，非部數之限："
     u"面內實列幾部，各隨其題而標，或五或六；校核之底則恆為下文六部）。**"),
]
for tag, a, b in CUTS:
    hit = [i for i, s in enumerate(L) if a in s]
    assert len(hit) == 1, (tag, hit)
    i = hit[0]
    assert L[i].count(a) == 1
    L[i] = L[i].replace(a, b)
    print(u"【%s】L%d\n    今：%s" % (tag, i + 1, L[i][:170]))

# ── 甲四・性遮兼具之按（承遮戒「範疇」行之後，不動其定義） ──────────────
ANCH = u"* **範疇：** 翻開比丘二百五十戒或比丘尼三百四十八戒，除極少數根本重戒外，其餘絕大多數篇章——三十捨墮、九十單提、四提舍尼、百眾學法，全部屬於遮戒！"
hit = [i for i, s in enumerate(L) if s == ANCH]
assert len(hit) == 1, hit
i = hit[0]
NEW = (u"* **範疇：** 翻開比丘二百五十戒或比丘尼三百四十八戒，除根本四重之外，"
       u"三十捨墮、九十單提、四提舍尼、百眾學法諸篇，其條多屬遮戒。")
ADD = (u"* **按：性遮不是黑白二分，僧殘尤其不可一刀切。** 上舉諸篇以遮為主，"
       u"然十三僧殘中頗有兼具性惡者——以染心摩觸女人、以瞋心無根謗他清淨、破和合僧，"
       u"此等縱在世俗亦屬侵害，業道上自感惡報，不得謂「世俗人做了何惡之有」。"
       u"故「以遮衛性」取其**防護之邏輯**（以細行護根本），非謂四重之外一切純遮；"
       u"性遮之判本出南山、靈芝諸師，非《四分律》之文（凡例『祖師之說』已約，其人其說見第十八章）。")
L[i] = NEW
L[i + 1:i + 1] = [ADD]
print(u"【甲四・性遮兼具之按】L%d 改範疇行，L%d 增按" % (i + 1, i + 2))
print(u"    範疇：%s" % NEW[:110])
print(u"    按：%s" % ADD[:110])

out = NL.join(L)
assert out.count(u"\r") == len(L) - 1 == out.count(u"\n"), u"CRLF 自證失敗"
assert u"T22n1431" not in out, u"冊號未除"
body = out.encode("utf-8")
if raw.startswith(b"\xef\xbb\xbf"):
    body = b"\xef\xbb\xbf" + body
print(u"【書】%d 行｜%d B｜sha %s" % (len(L), len(body), hashlib.sha256(body).hexdigest()[:12]))

if GO:
    bk = HP.bakpath(u"r168")
    io.open(bk, "wb").write(raw)
    io.open(HP.SRC, "wb").write(body)
    assert io.open(HP.SRC, "rb").read() == body, u"回讀不合"
    print(u"已寫入；備檔 %s" % os.path.basename(bk))