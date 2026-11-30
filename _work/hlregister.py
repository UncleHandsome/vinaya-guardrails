# -*- coding: utf-8 -*-
"""本書自撰之登記（hlregister，第 143 輪立）——題記之歸屬與自稱自撰之語，由正文實算成表。

緣起：舊版《修訂版》有『附錄二·題記與本書自撰文句一覽』。其意可取（讀者須能一望而知哪一句不是《四分律》），
     其文不可抄（它所記之句出自彼版，與今稿異）。今依今稿自算：**只登書中已有自稱者，不另立新說。**
口徑：一、掃《第一章》起至《# 附錄》止（附錄內之引不屬題記）；
     二、署名題詞取 `> ——` 行，其「核證之層」依凡例之記號判：義引／非逐字＝撮意·未及逐覆＝原本不在本地·
         附大正藏冊號（Tnnnnnnn 之形）＝可檢索·《四分律》者＝本地語料可核；判不了者如實報『未標』；
     三、自撰之辭取六式自稱（本書設喻·今譯其意·括其大意非逐字·撮譯大旨·據喻意作今語·取其旨而擬之曰）——式樣之目以正文實見為限，182 輪增末一式（外路第四批案13乙：道宣『防非止惡』之擬句舊未入帳），登其句之頭四十字。
用法：python -X utf8 _work/hlregister.py            # 印所算之表
      import hlregister; hlregister.section(HP.SRC)  # 由 gen_appendix 取行入附錄
"""
import io
import re
import sys

MARKS = (u"本書設喻", u"今譯其意", u"括其大意，非逐字", u"撮譯大旨", u"據喻意作今語",
         u"取其旨而擬之曰", u"本書撮舉之喻", u"此據其義，非", u"本書自為之語",
         u"本書敷演其境", u"今譯如次", u"譯為漢言，非逐字", u"本書之解",
         u"今說，非古德之文", u"本書概括，非逐字")
TSIG = re.compile(u"T\\d{2}n?\\d{4}")


def _layer(t):
    if u"義引" in t or u"非逐字" in t:
        return u"撮意·取其旨非其句"
    if u"未及逐覆" in t or u"未能逐字" in t:
        return u"未及逐覆·原本不在本地語料"
    if TSIG.search(t):
        return u"附冊號·可檢索"
    if u"四分律" in t:
        return u"本律所出·本地語料可核"
    return u"未標"


def _snippet(st, mark):
    """摘標記所在之句，而非從行首硬截；句內另有律文引錄時不改其歸屬。"""
    s = re.sub(u"[>*#\\s]+", u"", st)
    p = s.find(mark)
    left = max(s.rfind(ch, 0, p) for ch in u"。！？；") + 1
    right = min([q for q in (s.find(ch, p + len(mark)) for ch in u"。！？") if q >= 0] or [len(s)]) + 1
    while right < len(s) and s[right] in u"」』）)」』":
        right += 1
    return s[left:right]


def scan(src):
    L = io.open(src, encoding="utf-8-sig", newline=u"").read().split(u"\r\n")
    c = next((i for i, s in enumerate(L) if s.startswith(u"# 第一章")), 0)
    a = next((i for i, s in enumerate(L) if s.startswith(u"# 附錄")), len(L))
    tj, zy, seen = [], [], set()
    for i in range(c, a):
        st = L[i].strip()
        if st.startswith(u"> ——"):
            t = re.sub(u"\\s+", u"", st[4:])
            if t not in seen:
                seen.add(t)
                tj.append((t, _layer(st)))
        else:
            marks = [k for k in MARKS if k in st]
            if marks:
                mark = marks[0]
                zy.append((_snippet(st, mark), mark))
    return tj, zy


def title_occurrences(src):
    L = io.open(src, encoding="utf-8-sig", newline=u"").read().split(u"\r\n")
    c = next((i for i, s in enumerate(L) if s.startswith(u"# 第一章")), 0)
    a = next((i for i, s in enumerate(L) if s.startswith(u"# 附錄")), len(L))
    return sum(1 for s in L[c:a] if s.strip().startswith(u"> ——"))


def _cell(s, lim):
    """截cell不以字數硬切：先在限內找句末，找不到才加「…」（印面不現半語）。"""
    if len(s) <= lim:
        return s
    p = s.find(u"。", 0, lim)
    return s[:p + 1] if p > 8 else s[:lim] + u"…"


# 第 166 輪：印面不出 `_work/…` 之徑（外路報告②）——法源即本檔與 gen_appendix，記此不上印面。
def section(src):
    tj, zy = scan(src)
    md = [u"## 附·本書題記與自撰之登記", u"",
          u"本節自正文實算：署名題詞 %d 種（正文 %d 處，重複者只登一次）、自稱自撰之辭 %d 處。"
          u"題詞欄登記來源與核證之層，不自謂皆非《四分律》；自撰欄只摘書中明標本書設喻、今譯、概括或解釋之句，"
          u"句內若另有律文引錄，仍依粗體與引號辨識，不把整行改判為非律文。"
          % (len(tj), title_occurrences(src), len(zy)), u"",
          u"| 所署 | 核證之層 |", u"| --- | --- |"]
    md += [u"| %s | %s |" % (_cell(t, 46), w) for t, w in tj]
    md += [u"", u"| 自撰之辭（標記所在之句） | 其自稱 |", u"| --- | --- |"]
    md += [u"| %s | %s |" % (_cell(s, 56), k) for s, k in zy]
    md.append(u"")
    return md


if __name__ == u"__main__":
    sys.path.insert(0, ".")
    sys.path.insert(0, "_work")
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    import hulan_path as HP
    for s in section(HP.SRC):
        print(s)
