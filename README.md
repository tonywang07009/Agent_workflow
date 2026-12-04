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

每項變更都由你驗收。驗收後，Agent 在本機封存變更。

- 在 `change` 模式下，Agent 等你確認繼續，才開始下一項變更。
- 在 `auto` 模式下，Agent 在前置變更完成後接續下一項變更。

Agent 在工作過程中收集證據。每個已結案的 workflow ID 只計一次。累積三個不同 ID 後，Agent 使用這三筆結案紀錄和可用的 Wiki 證據評估技能。[工作流規則](skills/workflow/SKILL.md) · [結案與評估規則](skills/workflow/references/knowledge.md)

</details>

## 安裝工具與技能

先確認 Codex 已信任目標練習專案。從教材根目錄執行下列指令。第一個參數是練習專案的路徑，第二個是已知符號，第三個是定義該符號的檔案路徑（相對於練習專案根目錄）。範例假設 `src/download.py` 定義了 `resume_download`。

```bash
bash setup-tools.sh "/absolute/path/to/your-practice-repo" resume_download src/download.py
```

請在 Linux、WSL 或 macOS 使用 Bash、Python 3.11 以上及支援 MCP 工具呼叫的 Codex CLI。腳本沿用已有的工具，安裝缺少的工具，建立專案索引，並將 SymDex 加入專案的 Codex 設定。首次安裝亦會複製教材技能。看到 `PASS: Codex MCP found` 和正確的檔名，即完成查詢驗收。[安裝需求與工具來源](docs/tools.md#project-tool-setup)

## 升級已安裝的技能與教材資源

從新版教材根目錄執行下列指令。需要 Git 才能合併文字。

```bash
python3 -B install.py --upgrade "/absolute/path/to/your-practice-repo"
```

腳本依上次安裝的原文比對。現有檔案已等於新版時會跳過。原文未改時可直接更新。若有本地修改，腳本先暫存，掃描完後才逐檔詢問。
- 輸入 `a` 套用畫面顯示的動作、
- `k` 保留現有檔案、
- `l` 稍後處理，或 `q` 結束審閱。遇到衝突時，
- `a` 代表採用整份新版。舊安裝缺少原文時會顯示兩份檔案的差異。再次執行同一指令即可續審。待處理項目及原文儲存在練習專案的 `.agents/workflow-kit/upgrade.sqlite3`。

新 change 先讀 `introduction.md`。它說明本次規格、設計與任務的用途及閱讀順序。[文件規則](skills/openspec-propose/change-documents.md)

## 手動安裝

1. 進入已建立的工作目錄。執行 `pwd`。記下顯示的絕對路徑。
2. 進入本教材的根目錄。執行套件檢查。

   ```bash
   python3 -B verify.py
   ```

   如果檢查失敗，請查看終端機指出的錯誤。排除錯誤後再執行檢查。

3. 看到 `PASS` 後，將範例路徑換成工作目錄的絕對路徑。執行安裝指令。

   ```bash
   python3 install.py "/absolute/path/to/your-practice-repo"
   ```

4. 確認終端機顯示 `Installed 15 skills; no existing skills replaced.`。若安裝器回報衝突，請查看訊息列出的現有項目。安裝成功後，到練習專案檢查下列目錄。

   ```text
   .agents/skills/
   .agents/workflow-kit/docs/
   .agents/workflow-kit/management/
   ```

5. 依練習需要設定外部工具。

   - 需要查程式符號時用 SymDex。
   - 需要看 Git 摘要時用 RTK。也可以請 Agent 協助設定。
   - 參考資料
     - [工具選擇與 uv 安裝](docs/tools.md)
     - [工具清單](%23%20MCP%20%E5%B7%A5%E5%85%B7.txt)

## 讓 Agent 帶你做

安裝完成後，可請 Agent 閱讀互動教學與各階段的教學指引。將下列提示貼到練習專案的 Agent 對話。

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
| [離線課程卡](index.html) · [課程資料](course/lesson.json) · [講者教案](course/speaker-notes.zh-TW.md) | 教學單元及對應練習。 |
| [舊版流程圖](course/workflow.html) · [圖面規格](course/workflow.archify.json) · [建置程式](course/build.py) | 流程圖保存前一版課程設計與架構。建置程式可更新課程卡。指定 Archify 路徑後，也可重建流程圖。 |
| [維護指引](course/weekly-runbook.zh-TW.md) · [歷史來源](course/sources/) | 查閱維護週期、技能評估程序與歷史教學資料。 |
