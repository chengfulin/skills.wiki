# shallow-to-deep

> 原始碼：[`skills/shallow-to-deep/`](https://github.com/chengfulin/skills/tree/main/skills/shallow-to-deep)

## 用途

同一主題講兩遍，合併成**一份** HTML artifact：

| 段落 | 寫作要求改寫自 | 內容 |
| --- | --- | --- |
| 第一部 · 先有畫面 | `eli5` | 大圖、極少字、一個貫穿全篇的生活比喻；最後一章是「比喻對照表」（比喻角色 → 真實名詞） |
| 第二部 · 再看細節 | `tech-mentor` | 概念 → 架構 → 流程 → 實作細節／陷阱；每章概要先回扣第一部的比喻 |

適合接手陌生 repo、學新技術、釐清完整流程或架構。

## 設計來源與演進

[[images/shallow-to-deep-evolution.png|從 eli5-mentor 到 shallow-to-deep 的演進]]

原本以 Skill 工具呼叫兩個上游 skill。問題是上游一改版（例如改產 PDF 或 Word），就會與本 skill 的**片段契約**衝突。
改為把兩者的寫作要求原文內嵌進 SKILL.md 後，上游改版不影響本 skill 的產出與檢核，名稱也改為描述用途的 `shallow-to-deep`。

## 產製流程

[[images/shallow-to-deep-pipeline.png|shallow-to-deep 的產製流程]]

## 片段契約（重點）

- 第一部 `<section class="part" id="part-eli5">`、第二部 `id="part-mentor"`；章名用 `<h2>`，不自帶編號（目錄由 shell 自動產生）。
- 所有 id 加前綴：第一部 `e-`、第二部 `m-`——兩部並行撰寫，不加前綴容易撞名。
- 配色只用 shell 的 CSS 變數；放文字的色塊用 `--accent-fill` 等色塊專用 token。

## 踩過的坑

- 片段 `<style>` 若以元素選擇器對 SVG 設 `fill`，CSS 會蓋過元素上的 `fill="…"` 屬性，把色塊上的字一起改色。因此新增色塊專用 token 並在 `check.py` 檢核字色與色塊配對（commit `e11fc45`）。
- shell 淺色主題的 `--accent-2` 對比度不足，加深後才通過（commit `e650f4c`）。
