# skills repo 導讀

本 wiki 介紹 [chengfulin/skills](https://github.com/chengfulin/skills) 中每個 Claude Code skill 的**設計來源**與**用途**，
寫法以資深工程師帶新人的角度，由概念 → 架構 → 流程 → 各 skill 細節 → 共通設計與陷阱逐步深入。

> 各 skill 的安裝與使用細節以 repo 內各資料夾的 `README.md` 為準；本 wiki 著重「為什麼這樣設計、從哪裡來」。

## 全景

```mermaid
flowchart LR
  subgraph 需求產線
    SB[make-storyboard<br/>需求 → Story Board] -->|storyboard.md| MH[make-mockup-harness<br/>→ 互動 Mockup＋交接包]
    MH -->|handoff/vN/| SH[sdd-harness<br/>→ 已驗證的程式碼]
    BL[sdd-baseline<br/>憲章基線] -->|references/baseline/ 複製| SH
  end
  subgraph 寫作
    TM[tech-mentor] -.寫作要求內嵌.-> SD[shallow-to-deep]
    GC[git-commit]
  end
  subgraph 治理
    RV[review-skill-design]
  end
  RV -.唯讀檢核.-> SH
  FC[freeway-cms（棄用）]
```

## Skills 一覽

| Skill | 用途 | 設計來源 |
| --- | --- | --- |
| [[git-commit]] | 整理變更、必要時拆 commit，以 Angular 格式＋繁中寫 commit message | Angular Commit Message Guideline |
| [[tech-mentor]] | 技術主題 → 由概念到細節的分層 HTML 教學頁 | 改寫自 Claude Community 的 `eli5`（Apache 2.0） |
| [[shallow-to-deep]] | 同主題先白話大圖、再工程師分層，合成一份 HTML | `eli5` ＋ `tech-mentor` 的寫作要求內嵌合併 |
| [[make-storyboard]] | 帶 junior SA 釐清需求，產出可轉成互動 Mockup 的 Story Board | 自行設計，由下游（Design Brief、Mockup）倒推欄位 |
| [[make-mockup-harness]] | 需求 → Design Brief → 互動 mockup（artifact）→ 凍結 → 一致性檢核 → 升版 → 交接包 | 原以 Chrome 操作 claude.ai/design，網站關閉後改用 Artifact 工具 |
| [[sdd-baseline]] | SDD 開始前決定風險分級、導入階段與須載入的憲章；查條款、同步基線 | 個人維護的憲章基線 repo 副本，從 sdd-harness 步驟 2 抽出 |
| [[sdd-harness]] | 以 spec-kit 跑完 SDD 10 步，六個 subagent 把關、每階段 commit、可續跑 | GitHub spec-kit ＋ 自行設計的閘門、模型調度與並行規劃 |
| [[review-skill-design]] | 檢核 skill／agent 是否過度設計，reviewer＋judge 交叉把關，只給建議 | 一段反覆使用的檢核 prompt 演化而來 |
| [[freeway-cms]]（棄用） | 查國道即時路況（高公局 CMS 看板文字） | 高公局開放資料；因雲端連線被拒而棄用 |

## 閱讀順序

1. [[架構與端到端流程|Architecture]]：skill 的兩種體型、彼此怎麼相依、一個需求怎麼走到 commit
2. 依興趣讀各 skill 頁
3. [[共通設計原則與常見陷阱|Design-Principles]]
