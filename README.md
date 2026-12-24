# vinaya-guardrails

《無事的法度》律學大典——五正冊＋一別冊之正本、語料庫與 PDF／EPUB 產線。

## 書目

| 冊 | 正本 | 要旨 |
| --- | --- | --- |
| 卷一《防非衛性》 | `原稿/卷一_防非衛性：律藏的行為防禦與制度治理析論.txt` | 護 |
| 卷二《起心動念》 | `原稿/卷二_起心動念：四分律的心智顯微鏡與唯識解剖.txt` | 歇 |
| 卷三《如法推尋》 | `原稿/卷三_如法推尋：僧伽自治、程序審理與過失修復.txt` | 和 |
| 卷四《隨方應行》 | `原稿/卷四_隨方應行：現代戒律持守與當代道場治理.txt` | 行 |
| 卷五《轉譯與爭議》 | `原稿/轉譯與爭議：道宣〈南山三大部〉與漢傳律學千年考辯.txt` | — |
| 別冊《總附錄暨跨冊檢索工具冊》 | `原稿/別冊_總附錄暨跨冊檢索工具冊.txt` | — |

五正冊各自成冊；正本純 CRLF（`\r\n`），改稿以 `read_bytes().decode('utf-8')` 讀寫。

## 目錄結構

```
./
├── 原稿/                  # 六本正本（唯一法源，入庫）
├── 佛經/、五分律/、十誦律/、原文/、巴利律/、摩訶僧祇律/、根本說一切有部律/
│                          # 律藏原典語料庫（逐字覆核依據，入庫）
├── _print/                # 產線（入庫）
│   ├── build_all.py       #   單一建構入口（sync→pdf→epub→combined→verify→parity）
│   ├── build_books.py     #   五正冊＋別冊十二式 PDF 產器
│   ├── build38.py         #   共用核心引擎（pandoc → 無頭 Chromium 列印）
│   ├── hulan_head.py      #   卷一頁眉模組
│   ├── print38.css        #   共用 CSS
│   └── mmdcfg.json        #   mermaid 設定
├── _work/                 # 僅留 paircase_lib.py（build_books 運行期依賴，入庫）
├── PDF/                   # 交付 PDF：五正冊＋別冊十二式＋影印合訂上／下冊（不入庫）
├── EPUB/                  # 交付 EPUB 六冊（五正冊＋別冊，不入庫）
├── hulan_path.py          # 卷一正本路徑法源（入庫）
└── LICENSE
```

## 重建

Python 需有 `pymupdf`（本機 `Python314`）。一律 `-X utf8`，工作目錄為專案根：

```bash
python -X utf8 _print/build_all.py              # 全流程（預設）
python -X utf8 _print/build_all.py pdf          # 僅重建五正冊＋別冊十二式 PDF
python -X utf8 _print/build_all.py verify parity  # 僅覆核與合訂奇偶驗證
```

六步序列：`sync`（同步卷五產器稿）→ `pdf`（五正冊＋別冊影印版＋螢幕版，共十二式；含總附錄別冊兩式）→ `epub`（六冊，含別冊）→ `combined`（影印合訂上／下冊，奇偶對齊）→ `verify`（產物唯讀覆核）→ `parity`（合訂奇偶精確驗證）。

- 交付 PDF 寫入 `PDF/`、EPUB 寫入 `EPUB/`；中介檔寫入 `_print/`（重建時生成，已 gitignore）。
- 影印版＝精簡（刪附錄）；螢幕版＝完整。
- 構建與改稿不可並行；以「正本 mtime ≤ PDF mtime」與覆核結果為準。

## 版式基準

- 內文 13.2pt、行距 1.25、表格 12.2pt（`build38.py::PRINT_CSS` 覆寫）。
- 標題防孤：`h1 + h2 { break-before: avoid }`、`h1/h2 { break-after: avoid }`（`print38.css`）。
- 大表等效行高超過閾值不掛整表禁跨頁（`build38.py::table_keep()`）。
- 合訂本分冊封面落偶頁（`build_all.py::combine()`，`WANT_PARITY = 0`）。
- **雙子星合冊（卷二＋卷三）已正式作廢，不產製、不維護**（`build_books.py` 之 `MERGE=False` 合冊段為永久停用之舊碼）；現行合訂本僅「影印合訂上／下冊」兩冊。
