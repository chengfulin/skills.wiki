# tech-mentor

> 原始碼：[`skills/tech-mentor/`](https://github.com/chengfulin/skills/tree/main/skills/tech-mentor)

## 用途

以資深工程師帶 junior 工程師／intern 的視角，把任一技術主題整理成**單一 HTML 教學頁**，章節由淺入深：

1. **概念**：這是什麼、解決什麼問題
2. **架構**：組成元件與彼此關係
3. **流程**：資料／請求如何流動
4. **實作細節／常見陷阱**

每章開頭 2–3 句概要＋一張 inline SVG 圖（架構圖／流程圖／時序圖擇一），細節收在 `<details>` 可展開區塊。
本 wiki 的內容就是以 `/tech-mentor` 產出後轉寫而成。

## 設計來源

起源於 Claude Community 的 [`eli5`](https://github.com/anthropics/claude-plugins-community/tree/main/eli5) skill（以極淺白的圖解說明主題，Apache 2.0 授權）。

```mermaid
flowchart LR
  E[eli5<br/>給五歲小孩看的大圖] -->|視角改為資深帶 junior<br/>擴充成分層章節＋可展開細節| T[tech-mentor]
  T -->|寫作要求內嵌| S[shallow-to-deep]
```

## 設計重點

- **整份 SKILL.md 只有 11 行**：一段 prompt 加 `$ARGUMENTS`。輸出格式（章節骨架、每章版面）寫死，內容才穩定。
- **2026-11-17 的修正**（commit `a53ac54`）補了兩條實際踩到的問題：
  - 產出方式明確化：有 artifact 發布工具時發布並回報連結；沒有時寫成單一 `.html` 並回報絕對路徑，**不把 HTML 貼進對話**。
  - 主題是 repo 或某段程式時，**先讀實際程式碼**，圖與細節使用真實的檔名與 symbol，避免圖裡的名稱是編的。

## 使用

```
/tech-mentor Kafka 的 consumer group 與 rebalance
/tech-mentor OAuth 2.0 Authorization Code Flow with PKCE
```
