# DECISIONS

## 2026-12-30 建立 `SanHsien/motion-design-skill` fork

- **決定**：自 [`LottieFiles/motion-design-skill`](https://github.com/LottieFiles/motion-design-skill)（MIT）建立維護 fork，基準 commit `d77a9fc`（PR `17`、Issue `17`）。
- **理由**：採納前靜態掃描 0 FAIL，與既有技能與工作流高度互補；以 fork 方式追蹤上游並維持本地安全審查紀錄。
- **邊界**：不自動安裝進全域設定；改動上游持有檔案一律登記於 `docs/DIVERGENCE.md`。
