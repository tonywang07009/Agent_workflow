# Agent workflow

繁體中文 · [English](README.en.md)

這套教材供第一次使用 `$workflow` 的學員在本機練習。你決定功能應該怎麼運作，Agent 把決定寫成 OpenSpec 驗收條件。交付時，你可以沿著程式入口與測試結果，確認實作符合需求。

## 主要流程

一個工作流涵蓋約定的專案範圍，可以包含多項 OpenSpec 變更。接續工作時，Agent 從已保存的階段繼續。

```mermaid
flowchart LR
    start(["啟動或接續"]) --> spec["確認需求與規格"]
    spec --> build["實作與測試"]
    build --> review["人工驗收與封存"]
    review --> finish(["工作流結案"])
```

<details>
<summary>執行模式與結案規則</summary>

- 在 `change` 模式下，Agent 等你確認繼續，才進入下一項變更。
- 在 `auto` 模式下，前置變更完成即可接續。本教材採本機驗收與封存。

Wiki 更新時先累積證據。每個已結案的 workflow ID 只計一次。每滿三個不同 ID，Agent 就用該批證據評估技能。[工作流規則](skills/workflow/SKILL.md) · [結案與評估規則](skills/workflow/references/knowledge.md)

</details>

## 手動安裝

1. 進入已建立的練習專案目錄。執行 `pwd`，記下該目錄的絕對路徑。
2. 回到本教材根目錄，執行套件檢查。

   ```bash
   python3 -B verify.py
   ```

3. 看到 `PASS` 後，把下列範例路徑換成練習專案的絕對路徑，再執行安裝。

   ```bash
   python3 install.py "/absolute/path/to/your-practice-repo"
   ```

4. 確認終端機顯示 `Installed 15 skills; no existing skills replaced.`。在練習專案中檢查下列目錄。若安裝器回報衝突，請先檢查既有檔案。

   ```text
   .agents/skills/
   .agents/workflow-kit/docs/
   .agents/workflow-kit/management/
   ```

5. 安裝外部工具。

   - 需要查程式符號時用 SymDex。
   - 需要看 Git 摘要時用 RTK。也可以請 Agent 協助設定。
   - 參考資料
     - [工具選擇與 uv 安裝](docs/tools.md)
     - [工具清單](%23%20MCP%20%E5%B7%A5%E5%85%B7.txt)

## 讓 Agent 帶你做

複製本流程後，先請 Agent 讀互動教學，再讀各階段的教學指引。

- 參考
  - [互動教學](teach.md)
  - [教學流程](skills/workflow/references/delivery.md#teaching-during-delivery)

```text
請用 $workflow 帶我完成本機練習。
並說明每個階段用了什麼工具、留下什麼證據。
```

## 教材檔案

| 位置 | 用途 |
|---|---|
| [skills/](skills/) · [技能分工](docs/skill-contracts.md) | 15 個技能的操作指引、輸入與交接對象，包含 workflow、llm-wiki 與 skill-evolution。 |
| [專案規則範本](management/AGENTS.md) · [OpenSpec 專案範本](management/openspec-project/) | 記錄練習專案採用的規則、工具與驗收方式。 |
| [install.py](install.py) · [verify.py](verify.py) · [tests/](tests/) | 安裝技能與資源；檢查教材完整性、安裝衝突、工作流狀態與候選技能。 |
| [離線課程卡](index.html) · [課程資料](course/lesson.json) · [講者教案](course/speaker-notes.zh-TW.md) | 八個單元及對應練習。 |
| [舊版流程圖](course/workflow.html) · [圖面規格](course/workflow.archify.json) · [建置程式](course/build.py) | 保存早期課程設計。建置程式同步課程卡；指定 Archify 路徑時也能重建圖面。 |
| [維護指引](course/weekly-runbook.zh-TW.md) · [歷史來源](course/sources/) | 查閱維護節奏、技能評估程序與原始 RedCap 教材快照。 |
