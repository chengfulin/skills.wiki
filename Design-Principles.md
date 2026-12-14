# 共通設計原則與常見陷阱

讀完各 skill 會發現同樣的手法一再出現。這些原則多半不是一開始就有，而是從 [`docs/lessons.md`](https://github.com/chengfulin/skills/blob/main/docs/lessons.md) 的教訓紀錄「升格」進 skill 規則的。

## 教訓如何變成規則

```mermaid
flowchart LR
  V["回歸／E2E 驗證<br/>（拋棄式專案）"] --> L["lessons.md 現行節<br/>L-nn：只記通則"]
  L -->|同類第 2 次出現<br/>或一次就造成功能落差| P[升格進 skill 規則檔]
  P --> A[搬到歸檔節<br/>標註升格落點]
```

- 只記通則，不記實驗對象的專案名、程式碼或業務內容。
- 例：sdd-harness 並行模式兩輪端到端驗證找出 L7–L26，修正後才 merge。

## 五條反覆出現的原則

| 原則 | 在哪裡看得到 | 為什麼需要 |
| --- | --- | --- |
| **產出者不當自己的驗收者** | `mockup-consistency-checker`、`sdd-feature-validator`、review-skill-design 的 judge | 製作者自檢全過，獨立 checker 抓到反向案例 |
| **單一權威** | storyboard.md、spec.md；tasks.md 由主對話單一寫入 | 多個 implementer 同時勾 tasks.md 會互相覆寫 |
| **references 按需讀** | 兩個 harness 的 SKILL.md 開頭都列「哪一步讀哪份」 | context 用量教訓 L2–L5：plan／tasks 不留在主對話 |
| **狀態檔＋每階段 commit＝可續跑** | `.mockup-workflow.json`、`.sdd-workflow.json`、`detect-stage.sh` | 中斷後的 dirty tree 不得被補 commit，須回到閘門 |
| **相依以檔案契約表達** | 交接包、`manifest.json`、shallow-to-deep 的片段契約 | 執行期呼叫上游 skill，上游一改版就破 |

另外兩條模型相關的慣例：

- **審查者固定模型，執行者跟隨主對話**（sdd-harness 的 `model-dispatch.md`）。
- **預設 sonnet + high，只在誤判代價最高的地方逐次升 opus**（make-mockup-harness 的 v1 brief 與交接版檢核）。

## 新人最容易踩的坑

1. **裝了 agent 卻派不到**：agents 必須在 `~/.claude/agents/`，而且要下一輪對話才載入。用 install.sh，不要手動複製。
2. **派工 prompt 洩漏答案**（L6）：做驗證實驗時，知道原版答案的 orchestrator 在 prompt 舉例，等於替被測流程出題。派工只給流程輸入。
3. **用 zsh 跑腳本測試**：腳本是 bash 並相容 macOS bash 3.2，用 bash 執行。
4. **把交接包寫進 repo 根的 AGENTS.md**：交接包只屬於該次迭代，開工時在 prompt 指定路徑即可。
5. **憑記憶引用憲章**：sdd-baseline 要求一律 grep 原文，不轉述。
6. **忽略執行環境**：freeway-cms 的教訓，skill 在雲端執行就要確認資料來源接受雲端連線。
