# 架構與端到端流程

## 1. 概念：skill 是什麼

一個 skill 是一個資料夾，核心是 `SKILL.md`：frontmatter 的 `description` 決定 Claude 何時自動啟用它，正文是給模型的工作指示。
這個 repo 的 skill 分成兩種體型：

| 體型 | 例子 | 組成 |
| --- | --- | --- |
| **單發型** | `tech-mentor`（SKILL.md 只有 11 行）、`git-commit` | `SKILL.md`，最多附幾份格式規則 |
| **orchestrator 型（harness）** | `make-mockup-harness`、`sdd-harness` | `SKILL.md`（指揮者）＋ `agents/`（subagent）＋ `references/`（按需讀）＋ `scripts/`（偵測階段、安裝、機械檢查） |

```mermaid
flowchart LR
  S[SKILL.md<br/>主對話＝指揮者] -->|派工| A[agents/*.md<br/>獨立 context 的 subagent]
  S -->|Read，按步驟| R[references/*.md]
  S -->|Bash| X[scripts/*.sh, *.py]
  S --> J[(狀態檔 .json<br/>＝可續跑)]
```

### 為什麼要分兩種體型？

單發型適合「一次產出一份東西」的任務，prompt 越短越好。harness 型處理跨好幾天、會中斷、需要人在中間拍板的流程，
這時一段 prompt 解決不了三個問題：

- **context 會爆**：references 按步驟讀（SKILL.md 明寫「按需讀取，不要一次全讀」），重活派給 subagent。
- **做的人不能驗自己**：檢核、審查交給另一個 context 的 subagent（`mockup-consistency-checker`、`sdd-code-reviewer`…）。
- **會中斷**：每階段寫狀態檔並 commit，`scripts/detect-stage.sh` 讀狀態檔判斷下一步，輸入 `resume` 即可續跑。

## 2. 架構：skill 之間怎麼相依

skill 之間的連接點是**檔案**，不是互相呼叫：storyboard.md、交接包的 `AGENTS.md`／`index.md`、憲章基線的 `manifest.json`。
唯一的執行期相依是「以 Read 讀另一個 skill 的 SKILL.md 照做」（make-mockup-harness 步驟 1、6 讀 make-storyboard）與 install.sh 的順帶安裝。

```mermaid
flowchart LR
  SB[make-storyboard] -->|storyboard.md| MH[make-mockup-harness]
  MH -->|Read 照做| SB
  MH -->|handoff/vN/| SH[sdd-harness]
  SH -.->|handback-to-sa.md| MH
  BL[sdd-baseline] -->|references/baseline/ 複製| SH
  E[外部：eli5 plugin] -.改寫.-> TM[tech-mentor]
  E -.要求內嵌.-> SD[shallow-to-deep]
  TM -.要求內嵌.-> SD
```

### install.sh 處理哪些相依

帶 subagent 的兩個 skill 各有冪等的 `scripts/install.sh`：把 skill 目錄 symlink 到 `~/.claude/skills/`，
`agents/*.md` 逐檔 symlink 到 `~/.claude/agents/`（Claude Code 只從那裡載入 subagent），並順帶連上它預設依賴的同 repo skill：

- `make-mockup-harness` → `make-storyboard`
- `sdd-harness` → `sdd-baseline`

執行中的 session 要到**下一輪對話**才會載入新裝的 agent。

### 為什麼交接包是「中性」格式

最初 make-mockup-harness 直接打包成 SDD 專用的 `.specify/context/` 與 `SDD-START.md`。2026-10-27 改為中性結構：
`index.md`（文件索引）、`AGENTS.md`（讀取順序、權威劃分、錨點、回寫格式）、`CLAUDE.md`（只寫 `@AGENTS.md`）、`handoff-notes.md`；
SDD 專用的轉接規則移到 sdd-harness 的 `references/source-package.md`。做 mockup 的人與開發的人可以不同，開發端用什麼流程都行。

## 3. 端到端流程：從 PM 的一句話到 commit

```mermaid
flowchart TB
  subgraph SA["SA 端：make-mockup-harness"]
    direction LR
    m1[1 Story Board] --> m2[2 Design Brief] --> m3[3 製作 mockup] --> m4[4 凍結] --> m5[[5 一致性檢核]]
    m5 -.->|6 回饋回寫、升版| m1
    m5 --> m7[7 交接開發]
  end
  subgraph DEV["開發端：sdd-harness"]
    direction LR
    s2[2 憲章] --> s3[3 規格] --> s4[4 釐清] --> s5[5 計畫] --> s6[6 任務] --> s7[7 分析] --> s8[[8 實作＋驗收]]
    s8 -.-> s9[9 變更流程]
  end
  m7 -->|handoff/vN/ 放進開發 repo| s3
  s8 -.->|handback-to-sa.md| m1
  BL[sdd-baseline] --> s2
```

- **人拍板**：mockup 的 artifact 留言；sdd-harness 步驟 3／4／5／7 的導覽簡報 review 閘門。
- **獨立驗收**（雙框）：SA 端 `mockup-consistency-checker`；開發端 `sdd-feature-validator` ＋ `sdd-code-reviewer`。
- SA 端以 `storyboard.md` 為唯一權威，開發端以 `spec.md` 為唯一權威，交接包是分界。

### 可以只用其中一段嗎？

可以，每一段都能單獨使用：

- `/make-storyboard new …`：只整理需求文件
- `/make-mockup-harness …`：做到步驟 5 就停也行
- `/sdd-harness …`：不需要交接包，一句需求描述即可起跑；有交接包時走「來源包模式」
- `/sdd-baseline decide …`：只決定導入等級，摘要貼進 sdd-harness 的啟動 prompt

## repo 時間軸（依 git log）

| 日期 | 事件 |
| --- | --- |
| 2026-10-19 | 新增 tech-mentor、git-commit、make-storyboard、make-mockup-harness、sdd-baseline；同日 mockup-harness 改以 Artifact 製作 mockup |
| 2026-10-20 | 新增 sdd-harness |
| 2026-10-21～22 | mockup-harness 步驟 2／3／5 改派 subagent；sdd-harness 新增並行規劃，再改為 task 粒度全域規劃 |
| 2026-10-27～28 | 交接包改為中性結構；新增 eli5-mentor，隔日改名 shallow-to-deep 並去除相依 |
| 2026-10-29～30 | sdd-harness 正式導入波次並行實作，兩輪端到端驗證後修正 L7–L26 |
| 2026-11-05 | 新增 review-skill-design，改為 reviewer＋judge 雙角色 |
| 2026-12-10 | 新增 freeway-cms，同日列為棄用 |
| 2026-12-14 | sdd-harness 新增步驟 9 變更流程 |
