# REVIEW.md

## 2026-12-30 初次 Fork 安全掃描、架構補齊與深度覆核

- **基準版本**：`LottieFiles/motion-design-skill` `main` `d77a9fc8cb371cab1ba5420df5bfd232cd14c9bb`（PR `#17`、Issue `#17`）
- **授權**：`MIT`（見 [`LICENSE`](LICENSE)）。
- **靜態安檢**：執行 `verify_agent_skill_pack_safety.py --pack .`（掃描 `36` 檔、未掃描 `0` 個）：
  - `[PASS]` `EXIT=0`、`FAIL 0` 項、`REVIEW 1` 項（`.git/hooks/pre-receive.sample` 第 14 行，Git 預設範例 hook 未啟用）。
  - 全倉庫為純 Markdown 文件，無可執行程式碼或安裝腳本。

### 已發現並修復項目

- **[Low] 維護層與雙語入口補齊（`tools/`、`tests_fork/`、`.github/`、`README.md`、`README.en.md`）**
  - 將上游英文 `README.md` 以 `git mv` 移至 `README.en.md` 保留原文，新寫繁體中文 `README.md` 入口（以 `RENAME_ALIASES` 與 `docs/DIVERGENCE.md` 追蹤）。
  - 新增 `tests_fork/test_fork_tools.py` 驗證 `skills/motion-design/SKILL.md` frontmatter、全部 `17` 份子文件皆已被 `SKILL.md` 索引，且 `18` 份 `.md` 無任何斷裂相對連結。
  - `tools/upstream_baseline.json` 使用完整 GitHub `.git` URL，並接通 Windows CI、CodeQL、Dependabot 與每週 upstream check。
  - 狀態：**Fixed in `a03c1aa` (`2026-12-30`)**

### 上游保留邊界

- 上游 `README.en.md` 內提及之 `Creator MCP` 與 `npx skills add` 屬上游官方說明文字；本 fork 不自動安裝或連接外部遠端 MCP。
- `skills/motion-design/` 原本零分岔；2026-12-30 複查後修改 5 份，理由見 `docs/DECISIONS.md` 與 `docs/DIVERGENCE.md`。

### 驗證紀錄（`2026-12-30`）

- `pwsh -NoProfile -File tools/dev_check.ps1`：`check_links.py` `15` 份維護文件 `0` 缺檔、`check_divergence.py` `3/3` 相符、`tests_fork` `6` 項全過（含全部 17 份子文件索引與連結檢查）。
- `python -m ruff check tools/check_links.py tools/check_divergence.py tests_fork/test_fork_tools.py`：`All checks passed!`
- `cp1252` 模擬（`PYTHONIOENCODING=cp1252`、`PYTHONUTF8=0`）：`check_links.py`、`check_divergence.py` 均 exit `0`。
- `python tools/check_upstream_updates.py --strict`：`No new upstream commits.`、PR/Issue `Triaged through #17.`。
