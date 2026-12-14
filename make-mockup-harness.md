# make-mockup-harness

> 原始碼：[`skills/make-mockup-harness/`](https://github.com/chengfulin/skills/tree/main/skills/make-mockup-harness)
> 範例：[demo_skill_make-mockup-harness](https://github.com/chengfulin/demo_skill_make-mockup-harness/tree/main)

## 用途

以 orchestrator 帶 SA 從客戶／PM 的需求走到**可迭代的互動 Mockup**，每個版本的需求變更與畫面異動都有紀錄可追：

```mermaid
flowchart LR
  r[需求] --> s1[1 Story Board] --> s2[2 Design Brief] --> s3["3 製作 mockup（artifact）"] --> s4[4 凍結] --> s5[[5 一致性檢核]]
  s5 -.-> s6[6 回饋回寫、升版] -.-> s1
  s5 --> s7["7 交接開發（選配）"] --> dev[開發 repo]
  dev -.->|handback-to-sa.md| s6
```

## 設計來源與演進

| 時間 | 變化 | 原因 |
| --- | --- | --- |
| 2026-10-19 初版 | 透過 Chrome 操作 claude.ai/design 交接、匯出單檔 HTML | 當時的 mockup 產生工具 |
| 2026-10-19 同日 | 改由 Claude Code 依 brief 直接寫互動 HTML，以 Artifact 工具發布、取留言、凍結 | claude.ai/design 宣布 2026-12-14 關閉；以同一份 brief 驗證兩條路徑操作驗證結果一致 |
| 2026-10-21 | 步驟 2（brief）、5（檢核）、3（製作）陸續改派獨立 subagent；小修改走 inline build | 產出者與驗收者分開；主對話 context 紀律 |
| 2026-10-27 | 交接包改為與開發流程無關的中性結構 | 開發端不限 SDD，SDD 專用規則移到 sdd-harness |

`/design` slash command 只能由使用者輸入，產出是 artboard、只能匯出 PNG／PDF，接不上凍結與操作驗證，只列為選配的視覺參考。

## 角色分工

```mermaid
flowchart TB
  O["主對話（orchestrator）<br/>問使用者、審 build、發布 artifact"]
  O -->|步驟 2| BW["mockup-brief-writer<br/>storyboard → brief"]
  O -->|步驟 3 build request| BD["mockup-builder<br/>brief → index.html＋build.md"]
  O -->|步驟 5，另一個 context| CK[["mockup-consistency-checker<br/>凍結版 vs storyboard，含 Chrome 操作驗證"]]
```

- subagent 不問使用者、不再派 subagent：問題整理成選項交回主對話轉問。
- 主對話做過 mockup，就不能自己檢核它。
- 模型預設 `sonnet` + high effort；只在 **v1 brief**（畫面拆解屬架構判斷）與**交接版檢核**（交接後鎖定、誤判代價最高）逐次升 `opus`。effort 無法逐次覆寫，所以需要自訂 agent 定義檔。

## 產物目錄

```
make-mockups/<slug>/
├── storyboard.md                 # 唯一權威，含版本化變更紀錄
├── briefs/v<N>-design-brief.md
├── mockup-src/builds/v<N>-b<kk>/ # request.md（輸入）、index.html（快照）、build.md（產出紀錄）
├── mockups/v<N>/                 # 凍結版 + export.json（來源網址、版本 id、build id、sha256）
├── reviews/v<N>-consistency.md   # 一致性檢核五類報告
├── revisions.md                  # 版本 ↔ 回饋 ↔ User Story ↔ 畫面
├── handoff/v<N>/                 # 步驟 7 交接包
└── .mockup-workflow.json         # 狀態檔，供續跑
```

## 設計重點

- **storyboard 是唯一真相**：mockup 每版對應 storyboard 變更紀錄一列，commit 後凍結；`scripts/ingest-export.sh` 拒絕覆蓋凍結版。
- **`data-page` 定位**：每個畫面標 `data-page`，檢核與截圖都靠它定位。
- **驗 repo 裡的版本**：操作驗證以 `scripts/serve-mockup.sh` 在本機開啟凍結檔，不是驗線上那份。
- **機械檢查交給腳本**：`check-js.sh`（`node --check`，錯誤行號對回 HTML）、`extract-screens.sh`（以關鍵字取證，避免整份讀入 context）。
- **全程用正式工具**（Artifact、ArtifactComments），不靠操作網頁或未公開的 API。

## 一個實測發現

回歸驗證時，製作者自檢報告全數通過，獨立 checker 卻以較少的操作數抓到自檢漏掉的**反向案例**（已成立狀態下再操作一次）。
因此 checker 定義檔要求互動規則**測正反兩面**。

## 交接包（步驟 7）

```
handoff/v<N>/
├── index.md          # 文件索引：用途、權威、取證方式、涵蓋範圍
├── AGENTS.md         # 給 AI agent：讀取順序、全程規則、權威劃分、錨點、回寫格式
├── CLAUDE.md         # @AGENTS.md
├── handoff-notes.md  # US 對照、驗收條件原文、已定案決策、PM 補答、截圖索引
├── storyboard.md
├── prototype/{index.html, export.json, screens/}
└── reference/
```

交接包只屬於該次迭代：開工時在 prompt 指定路徑、以其 `AGENTS.md` 為起點，**不寫進 repo 根的常駐 AGENTS.md／CLAUDE.md**。
