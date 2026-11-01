# -*- coding: utf-8 -*-
"""第 134 輪記帳二：索引一行四處更新（今量・器・教・commits＋節數）。新文先由 MAP 歸正形，再掃而 assert 0。"""
import io
import os
import sys

sys.path.insert(0, u"_work")
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
import _simpmap as SM
import _simpdict as SD
MAP = dict(SD.MAP)
MAP.update(SM.MAP)

D = os.path.expanduser(u"~/.qoder/projects/C--Users-lionc-OneDrive-----------------/memory")
F = os.path.join(D, u"MEMORY.md")
CUTS = [
    (u"**第 133 輪止：6,611 行・832,691 B・sha `e646a4d6b752`・兩式 241 頁（21 章・125 案）・七檢俱中・27 尺全綠・",
     u"**第 134 輪止：6,612 行・833,474 B・sha `f794b55d09d2`・兩式 241 頁（21 章・125 案；印面仍 133 版・積輪 1）"
     u"・七檢俱中・28 尺全綠（hlgrid 紅於『陳印鑑』，俟重建）・喻體七刀入冊・"),
    (u"、mapchk 增散句指針（散文內『第N章案例M』須實存）、",
     u"、mapchk 增散句指針（散文內『第N章案例M』須實存）、simchk 喻體之歸屬"
     u"（甲＝款①含喻者一律入閘，不問律文句法；乙＝掛典據之喻須六典實見或貼身自限；窗之敏感度 3・3・4 段如實記）、"),
    (u"與 memsimp 之盲（只一張字典＋引號內免較→新立 memsimp2 掃全形、改須點名碼位）；",
     u"與 memsimp 之盲（只一張字典＋引號內免較→新立 memsimp2 掃全形、改須點名碼位）"
     u"・134 立『尺之管轄須以敏感度量定後寫入頭注』・『共器之名不等於共器合於實形（款①第三式須另立 PIN2）』"
     u"・『數不可憑記憶寫死，須由產物算』；"),
    (u"＋`6793ac8`（帳目之提交自此不追列）", u"＋`6793ac8`＋`59d09f3`（帳目之提交自此不追列）"),
    (u"歷戒明細俱在檔內（107 節）。", u"歷戒明細俱在檔內（108 節）。"),
]
t = io.open(F, encoding="utf-8").read()
fixed = []
for a, b in CUTS:
    nb = u"".join(MAP[c] if c in MAP else c for c in b)
    if nb != b:
        fixed.extend(sorted({(c, MAP[c]) for c in b if c in MAP}))
    assert t.count(a) == 1, u"錨不唯一：%s（%d）" % (a[:20], t.count(a))
    assert nb not in t, u"已補過：%s" % a[:16]
    t = t.replace(a, nb)
print(u"歸正之形｜%s" % (u"、".join(u"%s→%s" % x for x in fixed) or u"無"))
rest = sorted({c for c in u"".join(b for _a, b in CUTS) if c in MAP})
print(u"殘簡形｜%d 枚：%s" % (len(rest), u"".join(rest) or u"無"))
assert not rest, u"仍有簡形"
print(u"全檔行數｜%d・第 134 輪今量見於索引：%s" % (
    t.count("\n"), u"是" if u"第 134 輪止" in t else u"否"))
if u"--go" in sys.argv:
    io.open(F, "w", encoding="utf-8", newline="\n").write(t)
    r = io.open(F, encoding="utf-8").read()
    assert r == t
    print(u"落刀｜索引已更新・覆讀合")
else:
    print(u"乾跑｜未落刀")
