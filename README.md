# Agent workflow
[![License: MITNC-1.1](https://img.shields.io/badge/License-MITNC--1.1-red.svg)](https://github.com/the-shop/mitnc/blob/v1.1/LICENSE)


[繁體中文](README.md) · [English](README.en.md)

這套教材幫你和代理程式一起開發專案。你們先約定可檢查的結果，再對照程式與測試，由你決定是否驗收。第一次使用時，可以先離線檢查教材。

## 主要流程

```mermaid
flowchart LR
    A(["1. 確認範圍"]) --> B["2. 設計與測試"] --> C{"3. 驗收通過？"}
    C -->|需修改| B
    C -->|通過| D(["4. 交付"])
```

1. 確認需求。第一次設定專案時，選擇交付方式。
2. 閱讀[變更導讀](skills/openspec-propose/change-documents.md)。製作原型或實作前，先追蹤相依關係，再測試約定的行為。
3. 依照[架構圖與走讀步驟](skills/workflow/references/architecture.md)，核對程式、測試與 README。提出修正或確認驗收。
4. 同步規格、封存變更並檢查連結。依專案選擇完成交付。

| 專案選擇 | 何時算完成一次變更 |
|---|---|
| [本機封存](skills/workflow/references/project-context.md#delivery-selection) | 人工驗收後，確認封存、程式走讀紀錄和 README。無須 GitHub 帳號。 |
| [GitHub](skills/workflow/references/github.md) | 每次變更各用一張 Issue 和一份 PR。你負責合併，代理程式查證合併結果和 Issue 處理狀態。發布須另有授權。 |

代理程式會把選擇存入專案的工具設定表。續作時沿用原紀錄。`change` 模式在每次交付後暫停。`auto` 模式通過相同檢查後，可以繼續下一項變更。

## 離線檢查教材

請在教材根目錄使用 Python 3.11 以上版本。這項檢查只用標準函式庫和暫存專案，無須帳號或網路。

```bash
python3 -B verify.py
```

確認輸出包含 `PASS` 和 `23 skills`。[驗證程式](verify.py)會檢查[雜湊清單](SHA256SUMS)、連結、教材檔案、暫存安裝及拒絕安裝的情境。若失敗，請先將錯誤訊息指出的檔案與原始教材比對。檢查通過後，練習專案仍維持原狀。

## 初次安裝到練習專案

將路徑換成已存在的專案目錄。開發時需要能讀取專案技能的代理程式環境，以及可用的 OpenSpec CLI。版本比較與升級需要 Git。

```bash
python3 -B install.py "/absolute/path/to/your-practice-repo"
```

確認終端機顯示 `Installed 23 skills; no existing skills replaced.`。檢查練習專案內的 `.agents/skills/` 和 `.agents/workflow-kit/`。[安裝程式](install.py)會複製技能、指南和範本，保留既有專案規則。請在**練習專案**開啟新的代理程式對話。若遇到同名檔案，先查看衝突清單。已安裝教材的專案請使用升級流程。

<details>
<summary>選用工具設定與程式符號查詢</summary>

Linux、WSL 或 macOS 使用者需要 Bash，以及支援 MCP 工具呼叫的 Codex CLI。此範例假設你信任該專案，且 `src/download.py` 定義了 `resume_download`。請換成實際的符號與檔名。執行前先讀[工具來源與設定影響](docs/tools.md#project-tool-setup)。

```bash
bash setup-tools.sh "/absolute/path/to/your-practice-repo" resume_download src/download.py
```

這個指令可能安裝缺少的工具、初次複製教材、建立索引及修改專案的 Codex 設定。確認 `PASS: Codex MCP found` 後方列出正確檔名。Archify 是外部工具，交付前請確認專案的繪圖要求。

</details>

## 升級既有安裝
1.先拉取最新workflow內容
2.再從**新版教材根目錄**執行下列指令。[升級程式](upgrade.py)會自動更新未經修改的原始檔，並逐一顯示本機差異。

```bash
git pull 
python3 -B install.py --upgrade "/absolute/path/to/your-practice-repo"
```

按 `a` 套用畫面上的動作、`k` 保留現檔、`l` 延後，或按 `q` 停止。發生衝突時，按 `a` 會用發行版取代整份檔案。舊版安裝可能缺少比對原稿。再次執行相同指令即可續作。原稿和待處理項目存於專案的 `.agents/workflow-kit/upgrade.sqlite3`。確認輸出為 `Pending files: 0`。

## 深入了解教材

- [工作流程](skills/workflow/SKILL.md) · [技能分工](docs/skill-contracts.md) · [寫作規則](docs/output.md) · [README 範本](management/readme/)
- [專案規則](management/AGENTS.md) · [OpenSpec 範本](management/openspec-project/) · [工具指南](docs/tools.md) · [工具清單](%23%20MCP%20%E5%B7%A5%E5%85%B7.txt)
- [測試](tests/) · [驗證紀錄](docs/validation.md) · [來源紀錄](PROVENANCE.json) · [教學流程](skills/workflow/references/delivery.md#teaching-during-delivery)
- [離線課程](index.html) · [練習](teach.md) · [課程資料](course/lesson.json) · [講者教案](course/speaker-notes.zh-TW.md)
- [舊版流程圖](course/workflow.html) · [圖面規格](course/workflow.archify.json) · [建置程式](course/build.py) · [維護指引](course/weekly-runbook.zh-TW.md) · [歷史來源](course/sources/)

[本機紀錄](skills/workflow/references/state.md)跨專案累計，每個結案的工作流程 ID 只計一次。每累積三個 ID，代理程式會[評估技能](skills/workflow/references/knowledge.md)。累積五個後，會詢問一次是否自動繼續。兩者都保留原本的交付方式。

## 在練習專案詢問代理程式

```text
請用 $workflow 帶我替失物招領清單加入關鍵字查詢。
請示範找到一筆物品和查無結果的情境。
請說明如何用測試及交付紀錄確認驗收條件。
```
