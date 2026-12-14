# git-commit

> 原始碼：[`skills/git-commit/`](https://github.com/chengfulin/skills/tree/main/skills/git-commit)

## 用途

整理目前 repo 的變更，必要時拆成多個 commit，依 Angular 格式＋繁體中文撰寫 commit message。
觸發語：「commit」、「幫我提交」、「寫 commit message」。

## 設計來源

演化自 Angular 的 [Commit Message Guideline](https://github.com/angular/angular/blob/main/contributing-docs/commit-message-guidelines.md)，再依個人規範調整語言與安全規則。

```mermaid
flowchart LR
  A[Angular Commit Message Guideline] -->|＋繁中、安全規則、拆 commit| G[git-commit]
```

## 組成

| 檔案 | 說明 |
| --- | --- |
| `SKILL.md` | 執行流程、安全規則、語言規範與範例 |
| `commit-message-structure.md` | header／body／footer 格式 |
| `commit-types.md` | 可用的 commit type |

## 流程

```mermaid
flowchart TB
  s[git status／diff／log -n 10] --> e{有變更?}
  e -- 否 --> n[告知沒有可 commit 的內容]
  e -- 是 --> st{已有 staged?}
  st -- 是 --> c1[只 commit staged 的部分]
  st -- 否 --> g[自行分組：不相關的拆開、相關的合一]
  g --> a[指名檔案 git add]
  a --> w[以 HEREDOC 寫訊息並 commit]
  c1 --> w
```

## 設計重點

- **frontmatter 限權**：`allowed-tools` 把 Bash 限定在 `git status／diff／log／add／commit`；指定 `model: sonnet`——規則明確的任務不需要更大的模型。
- **語言**：`<type>` 英文；摘要、body 繁體中文（技術詞彙可夾英文）；footer 關鍵字（`BREAKING CHANGE:`、`Fixes #`）與 `Co-Authored-By:` 維持英文，供 changelog 工具與 GitHub 解析。
- **安全**：指名檔案 stage，不用 `git add -A`／`git add .`；不 commit 機密檔；不 `--amend`、不 `--no-verify`、不 push。
- **尊重使用者**：已 stage 的內容視為刻意選擇，只 commit 該部分。
- **沒有 `git add -p`**：同一檔案含不相關變更時，留在同一個 commit 並在 body 說明，或問使用者怎麼拆。
