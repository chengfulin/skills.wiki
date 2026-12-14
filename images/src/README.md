# 圖片原始檔

wiki 頁面中的 PNG 都由這裡的 SVG 轉出。改圖時改 SVG，再重轉：

```bash
python3 images/src/svg2png.py                    # 全部重轉
python3 images/src/svg2png.py end-to-end-flow    # 只轉指定的圖
```

- 線條與文字用 `currentColor`（檔案內設 `color="#0c0d0e"`），重點節點用 `#e8251a` 配白字。
- 轉檔需要 macOS 的 Google Chrome，中文字型用系統的 PingFang TC。
- 其中 10 張也出現在 tech-mentor 產出的 HTML 導讀頁；git-commit-flow、shallow-to-deep-*、storyboard-context、mockup-harness-steps、sdd-baseline-flow、sdd-harness-steps 是為 wiki 另畫的。
