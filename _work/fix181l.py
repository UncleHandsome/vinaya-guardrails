# -*- coding: utf-8 -*-
"""第 181 輪・修刀九：案7（沓婆・憶念毘尼之時空）——本輪立證而未落刀之遺漏。

病：頁61 作「世尊當場為沓婆摩羅子授予『憶念毘尼』，宣告其身心聖潔，永久禁止任何重複審理」。
量：卷四（01-10 檔）見「憶念毘尼」0 次；卷四之結但作「汝等應檢問此慈地比丘…此沓婆摩羅子
    比丘清淨人」與慈比丘尼之滅擯。其法出《滅諍犍度》（38-49 檔 33 見），律作
    「聽為沓婆摩羅子作憶念毘尼白四羯磨」，且是沓婆「從僧乞」、僧行白四羯磨與——非佛當場授。
果：書中第十章案例四已據滅諍犍度如實敘之（頁119），故頁61 一句既誤法源，又與自書相沖。
"""
import os as _hp_os
import sys as _hp_sys

_ROOT = _hp_os.path.dirname(_hp_os.path.dirname(_hp_os.path.abspath(__file__)))
_hp_sys.path.insert(0, _ROOT)
_hp_sys.path.insert(1, _hp_os.path.join(_ROOT, "_work"))
import hulan_path as HP
import io
import os
import sys
import hashlib
from corpslice import Q

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
GO = u"--go" in sys.argv
NL = u"\r\n"
raw = io.open(HP.SRC, "rb").read()
txt = raw.decode("utf-8-sig")

for k in [u"我從生已來未曾憶夢中行不淨", u"汝等應檢問此慈地比丘",
          u"聽為沓婆摩羅子作憶念毘尼白四羯磨", u"而諸比丘故難詰不止"]:
    Q(k)
print(u"【法源】四句俱回切有據")

OLD = (u"  真相大白後，慈比丘尼被全體僧團以白四羯磨正式逐出（滅擯），慈地比丘等人結僧殘重罪；"
       u"世尊當場為沓婆摩羅子授予「憶念毘尼」，宣告其身心聖潔，永久禁止任何重複審理。")
NEW = (u"  真相大白後，慈比丘尼被全體僧團以白四羯磨正式逐出（滅擯），慈地比丘等人結僧殘重罪；"
       u"佛告諸比丘「汝等應檢問此慈地比丘，莫以無根非梵行謗」，檢問既畢，世尊歎言："
       u"「善哉，善哉！沓婆摩羅子！汝應作是說。」——**卷四之記至此而止，未及『憶念毘尼』一事**。"
       u"其事在《滅諍犍度》別起一緣：諸比丘難詰不止，沓婆乃「從僧乞憶念毘尼」，"
       u"佛制「聽為沓婆摩羅子作憶念毘尼白四羯磨」——**是僧行之，非佛當場授之**；"
       u"其所止者亦非「審理」，而是對清淨者的數數難詰。"
       u"此兩卷之別如此：僧殘第八、九之席但記滅擯與如來知而故問，憶念毘尼之席別在滅諍犍度——"
       u"前後兩處自此各依其卷，不復混同（程序之詳說在第十章案例四）。")
n = txt.count(OLD)
print(u"【案7・卷四與滅諍犍度分敘】命中 %d" % n)
assert n == 1, n

out = txt.replace(OLD, NEW)
L2 = out.split(NL)
assert out.count(u"\r") == len(L2) - 1 == out.count(u"\n"), u"CRLF 自證失敗"
body = out.encode("utf-8")
if raw.startswith(b"\xef\xbb\xbf"):
    body = b"\xef\xbb\xbf" + body
print(u"【書】%d 行｜%d B｜sha %s" % (len(L2), len(body), hashlib.sha256(body).hexdigest()[:12]))
if not GO:
    print(u"（試跑，未寫檔）")
    sys.exit(0)
bk = HP.bakpath(u"r181j")
io.open(bk, "wb").write(raw)
io.open(HP.SRC, "wb").write(body)
assert io.open(HP.SRC, "rb").read() == body, u"回讀不合"
print(u"已寫入；備檔 %s" % os.path.basename(bk))
