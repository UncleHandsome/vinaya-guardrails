# -*- coding: utf-8 -*-
"""第 184 輪・探針癸（唯讀）：四候選之深窗——取底本實形與碼位，以為刀之據。

壬 probe 已判：甲（L2202 省略號合引）兩半俱見，無病；乙丙丁須取實形：
  乙 L2530「我曹賈客…」只首四字見，餘語（流血流汗・何況汝等・雜味美食）俱 0——須取全窗。
  丙 L4916 底本作『洴沙王』而書作『瓶沙王』——須印碼位與兩形在全語料之次數，判是異寫還是歸一。
  丁 L3922「起殺心斷其命」0 見；然『瞻病者厭患』與『與非所應食令斷命』各 2 見，
     壬 probe 之窗取到的是「檀越婦端正」另一樁（欲心繫著），非瞻病厭患樁——須兩窗俱印，
     方知答言實作『殺心』抑『以殺心』，刀乃不誤。
  另：甲案之「眾烏何故鳴喚」壬窗落在看病人殘食樁，須查儲藥樁有無烏事，防混合因緣。
只量不改。用法：python -X utf8 _work/probe184j.py
"""
import os as _os
import sys as _sys

_ROOT = _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))
_sys.path.insert(0, _ROOT)
_sys.path.insert(1, _os.path.join(_ROOT, "_work"))
import corpslice as CS
import _tk
import re
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")


def windows(form, before=60, after=260, k=6):
    nq = _tk.norm(form)
    out = []
    for f, txt, nrm, mp in CS.FILES:
        i = nrm.find(nq)
        while i >= 0:
            a = mp[max(0, i - before)]
            b = mp[min(len(nrm) - 1, i + len(nq) + after)] + 1
            out.append((f, txt[a:b]))
            if len(out) >= k:
                return out
            i = nrm.find(nq, i + 1)
    return out


def show(title, form, before=60, after=260, k=6):
    print(u"\n===== %s｜針：%s =====" % (title, form))
    ws = windows(form, before, after, k)
    print(u"窗 %d 枚" % len(ws))
    for n, (f, w) in enumerate(ws, 1):
        print(u"  [%d]〔%s〕%s" % (n, f, w.replace(u"\n", u" ")))


show(u"丁一・瞻病者厭患（全窗）", u"瞻病者厭患", 120, 300, 4)
show(u"丁二・與非所應食令斷命（全窗）", u"與非所應食令斷命", 160, 200, 4)
show(u"乙・我曹賈客（全窗）", u"我曹賈客", 300, 300, 2)
show(u"甲・眾烏何故鳴喚（全窗）", u"眾烏何故鳴喚", 200, 200, 4)
show(u"甲二・畢陵伽婆蹉儲藥樁", u"畢陵伽婆蹉", 40, 420, 3)

print(u"\n===== 丙・洴沙／瓶沙之碼位與次數 =====")
for g in (u"洴", u"瓶"):
    print(u"  %s U+%04X" % (g, ord(g)))
tot = {}
for f, txt, nrm, mp in CS.FILES:
    for pat in (u"洴沙王", u"瓶沙王", u"洴沙", u"瓶沙"):
        tot[pat] = tot.get(pat, 0) + nrm.count(_tk.norm(pat))
print(u"  全語料次數：%s" % tot)
for pat in (u"洴沙王", u"瓶沙王"):
    ws = windows(pat, 30, 60, 3)
    print(u"  -- %s 之窗 --" % pat)
    for f, w in ws:
        print(u"     〔%s〕%s" % (f, w.replace(u"\n", u" ")))
print(u"\n  書中兩形之次數（全書）：")
import io
import hulan_path as HP
T = io.open(HP.SRC, encoding="utf-8-sig").read()
for pat in (u"洴沙王", u"瓶沙王", u"洴沙", u"瓶沙"):
    ns = [i + 1 for i, l in enumerate(T.replace(u"\r\n", u"\n").split(u"\n")) if pat in l]
    print(u"    %-6s %2d 行 %s" % (pat, len(ns), ns[:14]))