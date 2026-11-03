# -*- coding: utf-8 -*-
"""第 142 輪・第二批刀：修訂版『補富羅那八事・七百集法毘尼』之查證與整合。

量測結果：七百集法毘尼本書早已入冊（第十七章四節之『按』與【化地部鏡像·空三昧】），不補；
     富羅那與大迦葉之問答（『唯除八事』）今稿全無（書中『富羅那』0 見），而其文即在《四分律》
     卷五十四五百集法之中——正是鐵律所對之人，故迎。
另二刀：五分律七百集法之異文入鏡像一块（跋耆・十非法・上座之名，本律作跋闍子・十事）；
     附錄考釋於尼端悔過法之稱精確化（律別宣者唯『乞酥』一類，已窮舉尼端自結之句）。
逐字之引俱以 _tk.norm 向《四分律》《五分律》語料 assert 連寫，不合即停刀。
"""
import io
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "_work"))
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
import hulan_path as HP
import _tk
import wufen
import _simpmap as SM
import _simpdict as SD

MAP = dict(SD.MAP)
MAP.update(SM.MAP)
S4 = _tk.norm(_tk.VINAYA)
S5 = _tk.norm(wufen.flat())

Q4 = [  # 須連寫見於《四分律》
    u"時長老富羅那聞王舍城五百阿羅漢共集法毘尼即與五百比丘俱往王舍城至大迦葉所",
    u"我盡忍可此事唯除八事",
    u"佛聽內宿內煮自煮自取食早起受食從彼持食來若雜菓若池水所出可食者如是皆聽不作餘食法得食",
    u"實如汝所說世尊以穀貴時世人民相食乞求難得慈愍比丘故聽此八事時世還豐熟飲食多饒佛還制不聽",
    u"世尊是一切知見不應制已還開開已復制",
    u"以世尊是一切知見故宜制已還開開已復制",
    u"我等作如是制是佛所不制不應制是佛所制則不應却如佛所制戒應隨順而學",
    u"毘舍離跋闍子比丘行十事",
    u"在毘舍離七百阿羅漢集論法毘尼",
]
Q5 = [  # 須連寫見於《五分律》
    u"佛泥洹後百歲毘舍離諸跋耆比丘始起十非法",
    u"第一上座名一切去",
    u"第四上座名耶舍皆百一十臘合有七百阿羅漢不多不少是故名為七百集法",
]
bad_q = [(u"四分", q) for q in Q4 if q not in S4] + [(u"五分", q) for q in Q5 if q not in S5]
print(u"語料自證｜四分 %d 形・五分 %d 形｜失配 %d" % (len(Q4), len(Q5), len(bad_q)))
for w, q in bad_q:
    print(u"   ✗ %s｜%s" % (w, q[:40]))
if bad_q:
    sys.exit(u"停刀｜逐字之形不實")
print(u"今稿之據｜『富羅那』0 見：%s｜『七百集法』已在書：%s" % (
    u"是" if u"富羅那" not in io.open(HP.SRC, encoding="utf-8-sig").read() else u"否",
    u"是" if u"七百集法毘尼" in io.open(HP.SRC, encoding="utf-8-sig").read() else u"否"))

K1 = u"""#### 3. 窟內並非全無異議：富羅那的「唯除八事」

鐵腕定音之後，同一部律還記著另一位長老的另一番話——這才是「立法對話」在窟內的實形。

* **其所來為：**「時長老富羅那聞王舍城五百阿羅漢共集法毘尼，即與五百比丘俱往王舍城，至大迦葉所」；
* **其所持者：**「我盡忍可此事，唯除八事」——八事者，「佛聽內宿、內煮、自煮、自取食、早起受食、從彼持食來、若雜菓、若池水所出可食者如是，皆聽不作餘食法得食」；
* **迦葉不否認，只交代時際：**「實如汝所說。世尊以穀貴時，世人民相食，乞求難得，慈愍比丘故聽此八事；時世還豐熟，飲食多饒，佛還制不聽」；
* **富羅那再難：**「世尊是一切知見，不應制已還開、開已復制」；迦葉答：**「以世尊是一切知見故，宜制已還開、開已復制。」**
* **而鐵律之句在此另有一式：**「富羅那！我等作如是制：是佛所不制不應制，是佛所制則不應却，如佛所制戒應隨順而學。」——與本章前引「若佛先所不制，今不應制……」義同字異，同出一卷而兩見。

> **〔本書之解·異議者的清單〕** 這一問一答，把「不增不減」從一條抽象鐵律還原成窟內的一個場面：立制之語是對一位曾親從佛聞的長老說的，而他所爭的並非欲望，是一紙「佛曾開許」的清單。大迦葉的處理有兩層值得學：其一，他不否認佛曾聽——對面的證據不抹；其二，他把開許釘回它的時際——穀貴故聽，豐熟故制。於是「制已還開、開已復制」不再是矛盾，而是同一位立法者在時變中的兩下措置。**凡以「當年曾經允許」為今日張目者，先問一句：那允許掛在哪一年、哪一個饑荒上。**"""

K2 = (u"> **【化地部鏡像·七百集法】** 本書上文已依本律記這樁會；同一樁，《五分律》卷第三十記得更張名數："
      u"「佛泥洹後百歲，毘舍離諸跋耆比丘始起十非法」，其結會則「第一上座名一切去……第四上座名耶舍，皆百一十臘，"
      u"合有七百阿羅漢，不多不少，是故名為七百集法」。兩典之異有三：族名，此律作『跋闍子』、彼作「跋耆」；"
      u"目名，本律但記『行十事』、化地部直斥之為「十非法」；本律於此會記問答之人，化地部則歷數上座之名。"
      u"同一結集而名氏進退異形，誦者各傳其本——**部派之分不在會之有無，而在記之筆法。**")

K3 = (u"此三者律於尼犍度但云如前、不逐條別宣，誦本方列其號",
      u"此三者律於尼犍度多但云如前、不逐條別宣（尼端自結之悔過法，律別宣者唯『乞酥』一類），誦本方列其號")

CUTS = [
    (u"K1・富羅那八事",
     u"**但如果沒有大迦葉當年的鐵腕裁決，整部佛教律藏恐怕早在兩千年前就已經被後人的隨意刪改弄得面目全非，根本不可能完整流傳到今天我們的案頭！**",
     u"**但如果沒有大迦葉當年的鐵腕裁決，整部佛教律藏恐怕早在兩千年前就已經被後人的隨意刪改弄得面目全非，根本不可能完整流傳到今天我們的案頭！**\n\n" + K1),
    (u"K2・五分七百集法鏡像",
     u"**結集律藏的那一代人，辯的是法，比的是定，不是位次。**",
     u"**結集律藏的那一代人，辯的是法，比的是定，不是位次。**\n\n" + K2),
    (u"K3・附錄考釋之精確", K3[0], K3[1]),
]

raw = io.open(HP.SRC, "rb").read()
txt = raw.decode("utf-8-sig").replace("\r\n", "\n")
bad = []
for who, a, b in CUTS:
    n = txt.count(a)
    print(u"%-20s｜錨命中 %d｜段長 %d→%d" % (who, n, len(a), len(b)))
    if n != 1:
        bad.append((who, n))
NEW = u"".join(b for _w, _a, b in CUTS)
dots = NEW.count(u"\u30fb")
simp = sorted({c for c in NEW if c in MAP})
print(u"禁形｜U+30FB %d・簡形 %d 枚：%s" % (dots, len(simp), u" ".join(u"%s U+%04X" % (c, ord(c)) for c in simp) or u"無"))
if dots or simp:
    bad.append((u"字形", u"%d/%d" % (dots, len(simp))))
if bad:
    print(u"校目｜病：%s，停刀" % bad)
    sys.exit(1)
print(u"校目｜俱中%s" % (u"（乾跑）" if u"--go" not in sys.argv else u""))
if u"--go" in sys.argv:
    t2 = txt
    for _w, a, b in CUTS:
        t2 = t2.replace(a, b, 1)
    out = t2.replace("\n", "\r\n").encode("utf-8")
    io.open(HP.bakpath(u"r142"), "wb").write(raw)
    io.open(HP.SRC, "wb").write(out)
    r = io.open(HP.SRC, "rb").read()
    assert r == out, u"復讀不合"
    back = r.decode("utf-8-sig").replace("\r\n", "\n").split("\n")
    print(u"落刀｜行 %d→%d・位元組 %d→%d" % (raw.count(b"\r\n") + 1, len(back), len(raw), len(r)))
    for _w, a, b in CUTS:
        key = _tk.norm(b)[-40:]
        ln = next((k + 1 for k, s in enumerate(back) if _tk.norm(s).endswith(key[:30])), 0)
        print(u"   %-20s｜尾見 L%-5s" % (_w, ln))
