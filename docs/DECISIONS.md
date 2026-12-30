# DECISIONS

## 2026-12-30 建立 `SanHsien/motion-design-skill` fork

- **決定**：自 [`LottieFiles/motion-design-skill`](https://github.com/LottieFiles/motion-design-skill)（MIT）建立維護 fork，基準 commit `d77a9fc`（PR `17`、Issue `17`）。
- **理由**：採納前靜態掃描 0 FAIL，與既有技能與工作流高度互補；以 fork 方式追蹤上游並維持本地安全審查紀錄。
- **邊界**：不自動安裝進全域設定；改動上游持有檔案一律登記於 `docs/DIVERGENCE.md`。

## 2026-12-30 上游未結項目逐項裁決

建立 fork 時只記了水位，這裡補上理由。

- **issue #5：採用。** 頁面轉場若用 `animation-fill-mode: both` 或 `forwards`，結束後仍留著 transform，裡面的 `position: fixed` 元素會跟著內容捲走。2026-12-30 在瀏覽器實測：`both`、`forwards` 捲動 800px 時固定元素也移動 800px，`backwards` 與不設定都不動；`transform`、`filter`、`backdrop-filter`、`will-change: transform`、`contain: paint` 的外層也會造成同樣問題。感謝回報者提供重現方式；文字為本 fork 自行撰寫。
- **PR #12、#17：採用做法，自行改寫。** 兩者都要移除技能裡推薦並安裝 Creator MCP 的指示。本 fork 保留「輸出檔案不在範圍內」的說明，拿掉推薦話術、安裝指令與追蹤連結。`README.en.md` 是上游原文，不動。
- **issue #10（原生外掛封裝）：不採用。** 本 fork 不散布安裝包。重審條件：決定要安裝到本機時。
- **PR #4、issue #3（連接第三方服務、第三方憑證流程）：不採用。** 會引入外部服務與 `id-token: write` 權限，對這個 fork 沒有用處。
- **issue #1、#8、#9、#11、#13、#15、#16：不處理。** 沒有可執行的內容，或只是要求新增其他技能。

## 2026-12-30 減少不必要的 Actions 執行

維護者有 fork 因為推送時執行太多流程而被 GitHub 停用 Actions。只改維護紀錄的推送不跑 CI，只改文件的推送不跑 CodeQL；PR、排程與手動執行不變。`skills/` 的修改照常跑 CI。

**重審條件**：文件類修改弄壞檢查卻沒被發現時。
