# -*- coding: utf-8 -*-
"""第 173 輪補：己 淨人制度之異化・辛 自恣之法律風險・癸 部派對勘偏重之自註・
尺 scicbk PRIOR2 增「頂」（「人類歷史上最頂級」三處原逃尺）。
用法：python -X utf8 _work/fix173b.py [--go]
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

# 己：淨人之後補異化之辨
i = next(k for k, s in enumerate(L) if u"律中本有代理人之制" in s)
JI = (u"**然此制亦有其異化，須併記之。** 手不捉錢而意得支配，其中隔了一層代理人——"
      u"這道隔離層若守得住「比丘不指示用途、不指定買物」的分際，是防錯；"
      u"若淪為「照我的意思去買，錢由你經手」，便成了**法律上的擬制**："
      u"實益歸僧，觸錢之名歸人。後世寺院之富與此制之濫，史上多有；"
      u"化地部乃至明文規範放貸之息（見第十九章【化地部鏡像·四種營生】），可見其流之遠。"
      u"本書稱此制為防錯工程，是就其**分際守得住時**而言，非謂其必不淪為白手套。")
L[i + 1:i + 1] = [u"", JI]
print(u"【己・淨人異化】L%d 後增按" % (i + 1))

# 辛：自恣之警增法律一層
i = next(k for k, s in enumerate(L) if u"切忌將「自恣指過」行政化" in s)
XIN = (u"**再有一層是法律的，尤須提醒。** 僧團之發露，其境內有「內部司法不對外直播」之護（見第九章案例十一）；"
       u"世俗社會則無此特權。凡寫成書面或公開之「過失清單」，於民事賠償、勞動解僱乃至刑事程序中，"
       u"皆可能成為**於己不利之自認**。故世俗行此法者，**只口說、不落紙、不建檔**，"
       u"且明定其紀錄不得用於考核與訴訟——無此保障，寧可不辦。")
L[i + 1:i + 1] = [u"", XIN]
print(u"【辛・自恣之法律風險】L%d 後增警" % (i + 1))

# 癸：部派對勘偏重之自註，置凡例（部派對照兩式）之後
i = next(k for k, s in enumerate(L) if s.startswith(u"**（部派對照兩式）"))
GUI = (u"* **（對勘之偏重，須自陳）** 本書之比對**詳於化地部（《五分律》）而略於僧祇、十誦、根有**："
       u"化地部鏡像二十三面，餘三部則散見於【五部多棱鏡】之四面與隨文之引。"
       u"其故有二：一者四分與五分同屬上座部系之分支，親緣最近，逐條可對者多；"
       u"二者《摩訶僧祇律》學界多以為保留古層面貌，其制度與語言別成一路，"
       u"須另立方法方能系統對勘，**本書未及為之**。故此偏重是能力之限，非價值之判——"
       u"讀者不可以本書之詳略，推諸部律之輕重。")
L[i + 1:i + 1] = [GUI]
print(u"【癸・對勘偏重自註】L%d 後增款" % (i + 1))

out = NL.join(L)
assert out.count(u"\r") == len(L) - 1 == out.count(u"\n")
body = out.encode("utf-8")
if raw.startswith(b"\xef\xbb\xbf"):
    body = b"\xef\xbb\xbf" + body
print(u"【書】%d 行｜%d B｜sha %s" % (len(L), len(body), hashlib.sha256(body).hexdigest()[:12]))

# 尺：PRIOR2 增「頂」
P = os.path.join(ROOT, u"_work", u"scicbk.py")
s = io.open(P, encoding="utf-8").read()
A = u"最[危險深沉隱蔽重要偉大完整精彩沉重深刻嚴]"
assert s.count(A) == 1, s.count(A)
s2 = s.replace(A, u"最[危險深沉隱蔽重要偉大完整精彩沉重深刻嚴頂]")
print(u"【尺】scicbk PRIOR2 字類增「頂」（舊式不認「最頂級」，故三處無邊最高級逃尺）")

if GO:
    bk = HP.bakpath(u"r173b")
    io.open(bk, "wb").write(raw)
    io.open(HP.SRC, "wb").write(body)
    assert io.open(HP.SRC, "rb").read() == body
    io.open(P, "w", encoding="utf-8", newline=u"").write(s2)
    print(u"已寫入；備檔 %s" % os.path.basename(bk))