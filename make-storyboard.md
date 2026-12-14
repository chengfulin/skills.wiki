# make-storyboard

> 原始碼：[`skills/make-storyboard/`](https://github.com/chengfulin/skills/tree/main/skills/make-storyboard)

## 用途

以主任系統分析師（SA）視角，帶 junior SA 討論 PM／客戶的功能需求，釐清本階段的 User Story，
彙整成「**可直接轉成互動 Mockup**」的 Story Board。是 [[make-mockup-harness]] 步驟 1 與 6 的子程序，也可單獨使用。

| 模式 | 觸發 | 做什麼 |
| --- | --- | --- |
| 初版 `new` | 參數以 `new` 開頭，或 storyboard.md 不存在 | 依提問框架一次問一組，彙整成 Story Board |
| 升版 `revise` | 參數以 `revise` 開頭，或檔案已存在且帶來回饋 | 把客戶回饋回寫，記錄版本與觸發來源 |

## 設計來源

自行設計，**由下游需求倒推**：下游是 Design Brief 與互動 Mockup，所以每一條內容都要回答「這會變成哪個畫面、什麼狀態、哪個角色看得到」。

```mermaid
flowchart LR
  R[PM／客戶需求] --> SB[Story Board]
  SB -->|US-nn 引用| B[Design Brief]
  B --> M[互動 Mockup]
  SB -->|版本號對齊| V[mockups/vN]
```

## 設計重點

- **穩定編號**：User Story 以 `US-nn` 編號，brief 與檢核報告都以編號引用，升版不重編。
- **面向畫面的欄位**：角色與入口、狀態（含顯示優先序）、驗收條件（Given/When/Then）、展示情境。
- **變更紀錄**含「版本」與「觸發來源」，版本號與 mockup 目錄 `mockups/v<N>` 對齊。
- **「待決定」是獨立的表**：交接開發前須全數定案。
- **升版保留歷史**：被取代的規則以刪除線保留，供 mockup 對照差異。

## 一次 prompt-audit 帶來的調整（2026-10-19）

- 初版模式以 `references/question-framework.md` 的提問順序為主，固定順序並附每題「為什麼問」。
- 模板字數上限改為「一句話、對應一個畫面行為」。
- `references/example-user-story.md` 擴充為三個形態各異的 User Story（異動型、檢視型、審核型），當 few-shot 對齊粒度。

## 使用

```
/make-storyboard new 智能客服的對話紀錄查詢功能
/make-storyboard revise chat-log-query make-mockups/chat-log-query/feedback/v1-comments.md
```
