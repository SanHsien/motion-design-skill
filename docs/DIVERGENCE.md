# 分岔登記表

本檔登記本 fork（`SanHsien/motion-design-skill`）對**上游持有檔案**的每一筆修改。新增的維護檔案不算分岔，清單見 [`FORK.md`](../FORK.md)。

本表由 [`tools/check_divergence.py`](../tools/check_divergence.py) 機器強制檢查（每列固定 5 欄）。

| 上游檔案 | 上游原狀 | 本 fork 狀態 | 為什麼分岔 | 跟進上游時怎麼處理 |
| --- | --- | --- | --- | --- |
| `.gitignore` | 上游忽略規則。 | 尾端新增 `# Fork maintenance` 區塊（`.venv/`、`.pytest_cache/`、`.ruff_cache/`、`__pycache__/`、`*.py[cod]`、`upstream-review-report.md`、`dependency-freshness-report.md`）。 | 維護工具與測試會產生 Python／ruff 快取與報告檔，不應入版控。 | 上游新增忽略規則時合併在 fork 區塊之上，保留 `# Fork maintenance` 區塊。 |
| `README.md` | 上游英文 README。 | 改寫為繁體中文入口，連至 `README.en.md`、`FORK.md`、`REVIEW.md` 與驗證指令。 | 公開入口統一為繁體中文，保留上游原文於 `README.en.md`。 | 上游改 `README.md` 時，新內容同步貼至 `README.en.md`，並視需要摘要更新繁中入口。 |
| `README.en.md` | 不存在於此路徑；原文位於上游 `README.md`。 | 以 `git mv` 自上游 `README.md` 移入並保留原文（由 `RENAME_ALIASES` 追蹤）。 | 完整保留上游英文原文以便後續比對同步。 | 上游更新 `README.md` 時同步貼入本檔。 |
| `skills/motion-design/patterns/entrance-exit.md` | 未提到動畫結束後保留 `transform` 會讓固定元素跟著捲動。 | 頁面轉場補上 `fill-mode` 與固定元素的說明。 | 瀏覽器實測 `both`／`forwards` 會讓固定按鈕被捲走，`backwards` 不會。 | 上游收錄同樣說明（issue #5）後改回上游版本。 |
| `skills/motion-design/patterns/multi-element.md` | 未提到動畫結束後保留 `transform` 會讓固定元素跟著捲動。 | 頁面轉場加一行，指向 `entrance-exit.md`。 | 同上。 | 上游收錄同樣說明（issue #5）後改回上游版本。 |
| `skills/motion-design/reference/troubleshooting.md` | 未提到動畫結束後保留 `transform` 會讓固定元素跟著捲動。 | 新增「固定元素在轉場後被捲走」一節。 | 同上。 | 上游收錄同樣說明（issue #5）後改回上游版本。 |
| `skills/motion-design/SKILL.md` | 要求 agent 在使用者要影片檔時推薦並安裝 Creator MCP。 | 改為說明輸出檔案不屬本技能範圍，不推薦也不安裝服務。 | 技能不應指示 agent 推銷並安裝外部服務。 | 上游合併 PR #12 或 #17 後改回上游版本。 |
| `skills/motion-design/reference/export-and-render.md` | 含 Creator MCP 的安裝指令、推薦話術與追蹤連結。 | 只留適用範圍與規格寫法。 | 同上。 | 同上；上游若刪除本檔就跟著刪。 |
