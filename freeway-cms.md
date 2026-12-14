# freeway-cms（已棄用）

> 原始碼：[`skills/deprecated/freeway-cms/`](https://github.com/chengfulin/skills/tree/main/skills/deprecated/freeway-cms)

## 用途

查詢台灣國道 1／2／3／5 號的即時路況訊息（壅塞、事故、散落物、施工、封閉、管制、天候）。
資料是高公局 CMS（資訊可變標誌，俗稱電子看板）當下顯示的文字，可查指定路段，也可依定位與行進方向回答「我前面有沒有塞車」。

## 設計來源

高公局開放資料（`tisvcloud.freeway.gov.tw` 的 `CMSLive.xml`、`CMS.xml`、`Section.xml`、`VD.xml`），以 Python 標準函式庫腳本下載與判讀。

## 為什麼棄用

功能本身可用，棄用原因是**執行環境與資料來源衝突**：

```mermaid
flowchart LR
  App[手機 Claude App] --> Cloud["雲端主機<br/>執行 freeway_cms.py"]
  Cloud -->|connection reset| T[tisvcloud.freeway.gov.tw]
  Cloud -.可連線，需 token.-> TDX[TDX 運輸資料流通服務]
```

預期使用情境是手機 Claude App，而 App 的 skill 在雲端主機執行；資料來源會切斷國外與雲端主機的連線。
後續改以 Web 前端應用實作，不在本 repo 範圍。腳本在台灣網路的本機仍可使用。

2026-12-11 實測交通部 TDX 可從海外雲端連線，資料欄位與本腳本解析的一致（只差 namespace 為 `https`），
需註冊取得 Client ID／Secret、免費會員每分鐘 5 次。細節記錄在 skill 的 README，作為重新實作時的資料來源。

## 值得保留的設計

- **模型只負責判讀**：SKILL.md 明寫「不要自己去抓或解析 XML」，一律用 `scripts/freeway_cms.py`（標準函式庫、免金鑰、輸出 JSON）。
- **座標換算里程**：以偵測器與看板的「座標＋里程」為錨點連成折線，把定位點投影上去內插；兩次定位的里程增減決定行進方向。
- **事件去重**：同一事件在多面看板上只算一筆，里程範圍重疊的也合併。
- **回應為語音聽取設計**：開車時是用聽的，所以改為重點摘要。
- **前提寫在設計說明**：沒有訊息不代表一定順暢、里程誤差約數百公尺。

## 教訓

skill 在**哪裡執行**，和 skill 寫得好不好一樣重要。開工前先確認目標執行環境能連到資料來源。
