# -*- coding: utf-8 -*-
"""第 184 輪・探針壬（唯讀）：引文閘所留四真候選之回查——名・物・事三軸各搜，含單字廣搜。

閘（探針庚 v2）於六案 143 枚引文中得查無若干，其中他典（五部多棱鏡）與 plain 白話撮述
俱屬凡例豁免；餘四枚自稱律文而語料未見，須逐枚查證而後定罪：
  甲 L2202 長者譏嫌之省略號合引（兩半各判）
  乙 L2530 商人對跋難陀之反問（plain，然作「當面回敬…一句全書最刺耳的質問」）
  丙 L4916 『不信樂大臣，清旦乘車欲問訊瓶沙王』（plain，然以律語式樣指認其人）
  丁 L3922 「起殺心斷其命」（已知語料 0 見，律實作 答言：『殺心。』）
戒：「查無」不能列出已搜之形者其判無效（第 182 輪誤刪真文之教）。故每軸印命中數與窗。
只量不改。用法：python -X utf8 _work/probe184i.py
"""
import os as _os
import sys as _sys

_ROOT = _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))
_sys.path.insert(0, _ROOT)
_sys.path.insert(1, _os.path.join(_ROOT, "_work"))
import hulan_path as HP
import corpslice as CS
import _tk
import io
import re
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
T = io.open(HP.SRC, encoding="utf-8-sig").read().replace(u"\r\n", u"\n")
L = T.split(u"\n")

CASES = [
    (u"甲・L2202 長者譏嫌（七日藥26）", 2202,
     [u"沙門釋子不知止足、多求無厭", u"乃作如是儲積諸藥，如王瓶沙庫藏無異",
      u"不知止足", u"多求無厭", u"儲積諸藥", u"瓶沙庫藏", u"庫藏無異", u"王瓶沙",
      u"溢出流漫", u"房舍臭穢", u"眾烏何故鳴喚", u"畢陵伽婆蹉", u"烏", u"甕"]),
    (u"乙・L2530 商人反問（乞美食40）", 2530,
     [u"我今天要吃雜味美食", u"我曹賈客每日操持買賣、流血流汗，尚且吃不起這種美食，何況汝等出家人",
      u"我曹賈客", u"賈客", u"流血流汗", u"何況汝等", u"雜味美食", u"美食",
      u"跋難陀", u"無病自為", u"酥油", u"乳酪", u"魚肉", u"商主"]),
    (u"丙・L4916 不信樂大臣（尼78）", 4916,
     [u"不信樂大臣，清旦乘車欲問訊瓶沙王", u"不信樂大臣", u"不信樂", u"清旦乘車",
      u"問訊瓶沙王", u"瓶沙王", u"夜大小便器中", u"明旦不看牆外棄之", u"不看牆外",
      u"牆外棄之", u"篤信知相婆羅門", u"我當向官斷事人說此事", u"且止！勿以此事向官言",
      u"或不成事更得其罪", u"大臣", u"乘車"]),
    (u"丁・L3922 瞻病者之答（雜犍度）", 3922,
     [u"起殺心斷其命", u"起殺心", u"殺心斷", u"答言：『殺心。』", u"答言殺心", u"殺心",
      u"瞻病者厭患", u"汝以何心", u"與非所應食令斷命", u"若有欲供養我者", u"當供養病人",
      u"瞻病", u"厭患"]),
]


def hits(form):
    nq = _tk.norm(form)
    if not nq:
        return []
    return [(f, nrm.count(nq)) for f, _t, nrm, _m in CS.FILES if nq in nrm]


def window(form, before=46, after=90, k=2):
    nq = _tk.norm(form)
    out = []
    for f, txt, nrm, mp in CS.FILES:
        i = nrm.find(nq)
        while i >= 0 and len(out) < k:
            a = mp[max(0, i - before)]
            b = mp[min(len(nrm) - 1, i + len(nq) + after)] + 1
            out.append((f, txt[a:b]))
            i = nrm.find(nq, i + 1)
        if len(out) >= k:
            break
    return out


for title, ln, forms in CASES:
    print(u"\n===== %s =====" % title)
    print(u"書中原文（L%d）：" % ln)
    print(u"  " + L[ln - 1].strip())
    print(u"-- 三軸逐形之命中 --")
    for fm in forms:
        hs = hits(fm)
        n = sum(c for _f, c in hs)
        print(u"  %-4s %2d 見｜%s" % (u"✓" if n else u"查無", n,
                                      u"・".join(u"%s×%d" % (f[:9], c) for f, c in hs[:4]) or u"—"))
        if n and len(_tk.norm(fm)) >= 6:
            for f, w in window(fm, k=1):
                print(u"        窗〔%s〕：%s" % (f[:12], w.replace(u"\n", u" ")[:150]))