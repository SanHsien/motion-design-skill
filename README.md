# Motion Design Skill（繁中維護 Fork）

**繁體中文** · [English (Upstream README)](README.en.md)

> 本 repo fork 自 [`LottieFiles/motion-design-skill`](https://github.com/LottieFiles/motion-design-skill)（MIT License），完整保留上游 18 份動態設計原則技能文件與 Git 歷史。維護差異見 [`FORK.md`](FORK.md) 與 [`docs/DIVERGENCE.md`](docs/DIVERGENCE.md)。

## 內容

以「動效導演思維優先、實作框架無關」為核心（支援 CSS、Framer Motion、GSAP、Lottie、Spring）：

- `skills/motion-design/SKILL.md`：主技能指令、8 步驟檢查表與快速查詢表
- `skills/motion-design/director/`：三大支柱、Disney 12 原則 UI 轉化、情緒映射、編舞與敘事結構（8 份）
- `skills/motion-design/patterns/`：進出場、狀態回饋、環境動效、多元素編排範本（4 份）
- `skills/motion-design/reference/`：時間與緩動表、屬性選擇、品質清單與除錯指南（5 份）

## 驗證

```powershell
pwsh -NoProfile -File tools/dev_check.ps1
python -m ruff check tools tests_fork
python tools/check_upstream_updates.py --strict
```

安全掃描與覆核紀錄見 [`REVIEW.md`](REVIEW.md)。完整英文原文見 [`README.en.md`](README.en.md)。
