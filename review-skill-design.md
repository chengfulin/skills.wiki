# review-skill-design

> 原始碼：[`skills/review-skill-design/`](https://github.com/chengfulin/skills/tree/main/skills/review-skill-design)

## 用途

檢核指定的 skill 與 agent 是否**過度設計**：

- 是否浪費 context
- 是否造成不必要的 tool_use 輪數
- opus 等級的模型是否足以理解執行並取得預期結果

**只提供建議供 review，不修改任何檔案。**

```
/review-skill-design sdd-harness sdd-implementer sdd-code-reviewer
/review-skill-design skills/make-mockup-harness
```

名稱依序在指定路徑、`~/.claude/skills/<名稱>/`、`~/.claude/agents/<名稱>.md`、目前 repo 的 `skills/<名稱>/` 尋找；skill 目錄連同它的 `agents/`、`references/` 視為一個檢核對象。

## 設計來源

源自一段反覆使用的檢核 prompt——SKILL.md 正文開頭仍保留原句「先不要修改，僅先提供建議讓我 review」。
2026-11-05 先寫成單一流程，同日改為 reviewer 與 judge 兩角色交叉把關。

## 流程

```mermaid
flowchart LR
  O[主對話<br/>解析目標、派工、彙整] --> R1["reviewer（opus）<br/>對象 A"]
  O --> R2["reviewer（opus）<br/>對象 B"]
  R1 -->|報告| J1[["judge（opus）<br/>自己重讀檔案、逐條裁決"]]
  R2 -->|報告| J2[["judge（opus）"]]
  J1 --> F[最終報告：只列 judge 確認的建議<br/>不一致者另列給使用者裁決]
  J2 --> F
```

| 角色 | 做什麼 |
| --- | --- |
| 主對話 | 解析目標、派工、彙整報告；不自己審、不改檔 |
| reviewer | 讀完對象全部檔案，量化行數／載入檔數／tool_use 輪數，寫 **read-back**，列出附 `檔案:行號` 的發現與最小改法 |
| judge | 只拿 reviewer 報告與對象路徑，自己重讀檔案逐條裁決成立與否、改法是否最小，補最多 3 條漏報 |

## 設計重點

- **read-back**：reviewer 要用自己的話寫出「讀完後我會怎麼做」。這是「opus 能否理解」的一手證據：read-back 與作者意圖不同，代表指示寫得不夠清楚。
- **judge 不拿結論，只拿報告與路徑**，自己重讀檔案，避免被交付的結論帶偏。
- frontmatter 指定 `model: opus`；執行環境有 fable 時建議主對話改用 fable。subagent 固定 opus。
