# 路線圖

> 本 repo 後續工作的單一真相源。做完一項，就在同一個 commit 刪掉那一列；新工作只加在這裡。

## 現況

`2026-12-30` fork 自 `LottieFiles/motion-design-skill`（`d77a9fc`，PR 17，issue 17），完成採納前靜態掃描、雙語 README、17 份子文件索引與相對連結契約測試、Windows CI、CodeQL 與三水位追蹤。

## 近期：可以直接動手

| 項目 | 為什麼 | 驗收方式 | 建議執行者 | 證據 |
| --- | --- | --- | --- | --- |

## 中期：等條件成立再做

| 項目 | 觸發條件 | 驗收方式 | 建議執行者 | 證據 |
| --- | --- | --- | --- | --- |
| 審查上游新增 commit／PR／issue | `Upstream check` 轉紅 | 更新 `docs/DECISIONS.md`、`docs/UPSTREAM.md` 與 `tools/upstream_baseline.json`；重跑靜態安全掃描 | 維護者 | `.github/workflows/upstream-check.yml` |

## 刻意不做

| 不做什麼 | 理由 | 什麼情況下重新考慮 |
| --- | --- | --- |
| 自動連接或安裝 `Creator MCP` | 本 fork 僅維護純 Markdown 動態設計原則技能 | 維護者明確授權連接外部 MCP 時 |

## 維護方式

自有 fork，直推 `main`（不對上游開 PR）。改動後跑 `pwsh -NoProfile -File tools/dev_check.ps1`。
