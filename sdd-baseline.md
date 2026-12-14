# sdd-baseline

> 原始碼：[`skills/sdd-baseline/`](https://github.com/chengfulin/skills/tree/main/skills/sdd-baseline)

## 用途

團隊 SDD 憲章基線的參考型 skill，在 SDD 流程（通常是 [[sdd-harness]]）開始前，帶使用者把「這個專案要套多重的規範」決定下來：

| 模式 | 範例 | 做什麼 |
| --- | --- | --- |
| 決策 `decide` | `/sdd-baseline decide 內部用的報表查詢 API，讀正式 DB 但只讀不寫` | 依專案類型、風險因子、應用類型、團隊成熟度，決定風險分級、導入階段與須載入的文件 |
| 查條款 `lookup` | `/sdd-baseline lookup §API-4`、`lookup 審計日誌` | grep 憲章原文回答，不憑記憶轉述 |
| 同步 `sync` | `/sdd-baseline sync ~/path/to/sdd-baseline` | 以 `scripts/sync-baseline.sh` 更新基線副本並重寫 `manifest.json` |

## 設計來源

個人維護的憲章基線 repo（`chengfulin/sdd-baseline`，private）的**副本**，放在 `references/baseline/`。
原本「要套哪一級憲章」只能在 sdd-harness 步驟 2 臨場判斷，2026-10-19 抽出成獨立 skill，讓決策可以先做、可以重用。

```mermaid
flowchart LR
  R[(sdd-baseline 憲章 repo)] -->|sync-baseline.sh| B[references/baseline/<br/>＋ manifest.json]
  B -->|decide| D[SDD 導入決策摘要]
  D -->|貼進啟動 prompt| H[sdd-harness 步驟 2]
  B -->|copy-baseline.sh 複製| P[目標專案 .specify/memory/baseline/]
```

## 設計重點

- **三個維度分開決定**，對應憲章本身的設計：**專案類型**描述成熟度、**服務風險分級**描述出錯的後果、**導入階段**是團隊層級的紀律成熟度。混在一起問，容易把「內部工具」誤當成「可以少寫測試」。
- **規則不寫死**：提問選項與判定規則從 `references/baseline/` 的表格即時讀出；基線升版只要重跑同步腳本（歷史上已同步 v5.6.0、v5.7.0）。
- **輸出可被下游消費**：決策摘要的欄位對應 sdd-harness 的 `sdd-adoption.json`，並附可直接貼進專案 README 的「SDD 導入宣告」區塊。
- **只讀用到的小節**：基線含 constitution、API／FE／SH／SVC／DEP 延伸與 tech-standards，不整份讀。
