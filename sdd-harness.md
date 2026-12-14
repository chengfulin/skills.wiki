# sdd-harness

> 原始碼：[`skills/sdd-harness/`](https://github.com/chengfulin/skills/tree/main/skills/sdd-harness)
> 決策紀錄：[`docs/decisions/sdd-harness-parallel-implement.md`](https://github.com/chengfulin/skills/blob/main/docs/decisions/sdd-harness-parallel-implement.md)

## 用途

以 [GitHub spec-kit](https://github.com/github/spec-kit) 執行 **Spec-Driven Development（SDD）** 全流程的 orchestrator：
全程遵循專案憲章（預設來自 [[sdd-baseline]]），六個獨立 subagent 把關，每階段 commit，可續跑；已完成 feature 之後的小範圍修正走精簡的變更流程。

```mermaid
flowchart TB
  s0[0 前置檢查／0b 續跑偵測] --> s1[1 specify init＋auto-commit]
  s1 --> s2[2 憲章] --> s3["3 規格 → 導覽簡報 review"]
  s3 --> s4["4 釐清：spec-clarifier"] --> s5["5 計畫：技術選型"] --> s6[6 任務]
  s6 --> s7["7 一致性分析：spec-clarifier"] --> s8[["8 實作：impact → implement → validate → review"]]
  s8 -.規劃不可行.-> s8R["8R 重規劃（roll forward，重跑 4–7）"]
  s8 -.完成後的小修正.-> s9[9 變更流程]
```

## 設計來源

| 來源 | 拿來做什麼 |
| --- | --- |
| GitHub spec-kit 的 `/speckit.*` 指令與 git extension | 各階段的實際產出（spec、plan、tasks…）與 auto-commit |
| [[sdd-baseline]] | 預設憲章來源；使用者也可在 prompt 指定自訂憲章 |
| [codegraph](https://github.com/colbymchenry/codegraph)（選配） | 實作階段的影響範圍分析與漣漪檢查；未安裝時降級為 grep |
| [[make-mockup-harness]] 的交接包 | 「來源包模式」的規格來源（`references/source-package.md`） |
| 自行設計 | 閘門、模型調度守則（`model-dispatch.md`）、判斷準則（`judgment-rubrics.md`）、並行規劃（`task-plan.py`） |

行為結論全是實測：最後驗證版本 spec-kit **1.0.13**、codegraph **1.6.1**。安裝一律最新 stable，偵測到更新版只警告、不代升級。

## 六個 subagent

| agent | 職責 | 模型 |
| --- | --- | --- |
| `sdd-spec-clarifier` | 步驟 4、7：對憲章與上游資料的對抗式審查（唯讀） | sonnet + high |
| `sdd-brief-writer` | review 閘門的功能導覽簡報 HTML | sonnet + high |
| `sdd-impact-analyzer` | 影響邊界；plan 模式逐 task 產出寫入／讀取集合 | inherit |
| `sdd-implementer` | 獨立 context 實作，只回報完成的任務 ID，不勾 tasks、不 commit | inherit |
| `sdd-feature-validator` | 依驗收條件執行測試與操作 | inherit |
| `sdd-code-reviewer` | 憲章合規、品質、漣漪效應 | sonnet + high |

審查者固定模型與 effort，執行者跟隨主對話（理由見 `references/model-dispatch.md` §3）。審查者的否決有效，主對話不得跳過或代打。

## 步驟 8：實作階段

### 依序模式（每個 user story）

```mermaid
flowchart LR
  A[impact-analyzer<br/>影響邊界] --> B[implementer<br/>限定邊界內實作] --> C[主對話<br/>越界檢查、勾 tasks] --> D[[feature-validator<br/>逐條驗收]] --> E[[code-reviewer<br/>憲章＋漣漪]] --> F[commit<br/>codegraph sync]
  D -.否決.-> B
  E -.否決.-> B
```

### 並行模式（波次）

條件：有 codegraph、估計加速 ≥1.5×、波次數不多於 phase 數。每個 phase 一條 lane，至多 3 個 implementer 各在自己的 git worktree 實作：

```mermaid
flowchart LR
  L1["lane US1：T1 → T2（worktree）"] --> M[合併回專案根]
  L2["lane US2：T3（worktree）"] --> M
  M --> X[越界檢查] --> I[整合測試] --> R[[reviewer＋validator]] --> C[一個波次一個 commit]
```

**批次 vs 波次**（本 skill 自訂名詞）：

- **批次（batch）**：規劃產物。同批 task 兩兩不衝突，用來衡量並行潛力，**不照它執行**。
- **波次（wave）**：執行單位。lane 內的 task 可以互相依賴（同一個 implementer 依序做），只要求 lane 之間不衝突。

例：T1→T2 相依（US1），T3 獨立（US2）。批次＝[T1, T3]、[T2] 共 2 批；波次＝1 波。每個波次都要過一輪審查、整合測試與 commit，用波次執行閘門開銷才不會吃掉加速。

### 演進

| 日期 | 變化 |
| --- | --- |
| 2026-10-21 | tasks.md 改由主對話單一寫入；新增 story 粒度並行規劃（只觀察、不執行） |
| 2026-10-22 | 改為 task 粒度全域規劃 |
| 2026-10-29 | 觀察資料顯示約 3 倍理論加速，正式導入波次並行實作 |
| 2026-10-30 | 兩輪端到端驗證，修正 L7–L26（見 `docs/lessons.md`） |
| 2026-12-14 | 新增步驟 9 變更流程 |

## 步驟 8R 與步驟 9

- **8R 重規劃**：實作中發現規劃不可行時不回滾已完成的 story，修訂 spec 後重跑 4–7，以**新增** task 修正，git 歷史保持 append-only。
- **9 變更流程**：feature 完成後的小範圍修正先分流，登錄在依基準版本累積的變更 feature（基準規格凍結），經 clarifier 與人工 review 後逐筆跑：影響邊界 → 實作 → 越界檢查 → 驗收含回歸 → 審查。規則在 `references/change-flow.md`。

## 人為 review 閘門：導覽簡報，不用長文

spec／clarify／plan／analyze 四個閘門由 `sdd-brief-writer` 產製 `specs/<NNN>/brief/feature-brief.html`，
主對話以 Artifact 發布並把判斷點直接作為提問題目。簡報是入版控的中間產物，`spec.md` 仍是唯一權威。

## 維護時的硬約束

- `enable-autocommit.sh` 改寫的 `git-config.yml` 會被 spec-kit 逐行 shell 解析，縮排不可破壞。
- `commit-conventions.md` 的事件訊息表與 `enable-autocommit.sh` 的 `message_for()` 互為鏡像，改一個必同步另一個。
- 目標專案 CLAUDE.md 的 `<!-- SPECKIT START/END -->` 區只能讀不能寫。
- `codegraph init` 不會自動 gitignore，步驟 8 須自行確保 `.codegraph/` 被忽略。
- 腳本：bash、`set -euo pipefail`、相容 macOS bash 3.2（無關聯陣列、無 mapfile）。
