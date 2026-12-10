# vinaya-guardrails

《四分律》戒律的行為心理學解析與僧伽憲政學——四本正本、語料庫、PDF 產器與驗收尺。

## 書目

| 冊 | 正本 | 主題 |
| --- | --- | --- |
| 雙子星・卷一 | `原稿/起心動念：四分律的心智顯微鏡與唯識解剖.txt` | 心法卷：起心動念、唯識心所、制戒因緣 |
| 雙子星・卷二 | `原稿/如法推尋：僧伽憲政、法權審理與修復正義.txt` | 法制卷：羯磨、自言治、七滅諍、修復正義 |
| 單冊 | `原稿/轉譯與爭議：道宣〈南山三大部〉與漢傳律學千年考辯.txt` | 道宣南山三大部、漢傳律學考辯 |
| 護欄冊 | `原稿/佛陀的護欄 四分律比丘與比丘尼戒的行為心理學解析.txt` | 比丘與比丘尼戒的行為心理學解析 |

三冊純 CRLF、裸 LF 0；改稿一律在既有骨架內打磨，兩冊不合併。

## 目錄結構

```
./
├── 原稿/                      # 四本正本（書身唯一法源，入庫）
├── 佛經/、律藏各資料夾/        # 原文語料庫（驗收尺逐字核對之依據）
├── _print/                    # PDF 產器與共用 CSS（build38/39/pair/daoxuan/hulan）
├── _work/                     # 現役驗收尺與依賴（詳 列印SOP.md）
├── PDF/                       # 現役交付 PDF 12 份（已 .gitignore，不入庫）
├── _archive/                  # 舊 PDF、一次性工作器、校勘過程稿、清檔備份（不入庫）
├── 列印SOP.md                 # 產出流程、現役尺清單、現況與清理還原索引
└── 雙子星交接.md、如法推尋_執事備查副冊_C-Suppl.md
```

`ver38/ver39…修正版.md` 留在根目錄，是 `build38.py`／`build39.py` 的 source；校勘過程稿（hf/l/qf/r、new ru 等 12 份）已移入 `_archive/校勘過程稿_20261211/`，不入庫。

## 重建 PDF

Python 需有 `pymupdf`（本機用 `Python314`）。指令一律 `-X utf8`：

```bash
python -X utf8 _print/build_pair.py print|slim|screen      # 雙子星三式
python -X utf8 _print/build_daoxuan.py print|screen        # 第三本兩式
python -X utf8 _print/build_hulan.py print|screen          # 護欄兩式（不出精簡）
```

- 交付 PDF 寫入根目錄 `PDF/`；中介檔寫入 `_print/PDF/`。
- 改稿後必 **print → slim → screen** 三式全建，再跑尺；只建 print 會讓改動「看似無效」。
- 構建與改稿不可並行；以「正本 mtime ≦ PDF mtime」＋哈希覆核，勿用舊印驗新文。

## 驗收

```bash
python -X utf8 _work/pair118check.py          # 599 項基準全合
python -X utf8 _work/pair118check.py --neg    # 回植針 599 逮 599
```

上手八尺：`pairface`／`pairclose`／`pairtocnum`／`pairrow`／`pairrefchk`／`pairtrim_check`／`pair50audit`／`pair74neg`。連同負測、語料尺與綜合尺共 **28 支 rc=0**。完整清單與作者取捨（只報不擋）見 `列印SOP.md`。

## 現況（2026-12-10）

- 印面：卷一 179 頁／484 書籤（導言・提撕 16 條入目）、卷二 303／515、合冊 485／1,000；精簡卷二 244／474、合冊 426／959；第三本 97／159（內文 14pt）；護欄影印／螢幕各 541 條書籤。定位失敗 0。
- 驗收：28 支全綠；`pairrow` 病柵 0、50 審七軸 0。
- 近期提交：`eb00a8e`（原稿收夾＋README 重寫）、`634fb67`（SOP 索引）、`825ad4b`（_work 再清）、`c6e7607`（PDF 集中＋git 大清理）；已推送 `origin/main`。
