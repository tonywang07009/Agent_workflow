# 本機工作流互動教學

從「空清單匯出 CSV」開始。你扮演需求負責人，Agent 負責追問、實作與保留證據。可以在各節先回答問題，再看提示。課程從本機驗收走到封存，全程可離線完成交付練習。首次安裝外部工具可能需要網路。[安裝與起點](README.md)

## 1．交給下一位實作者

對 Agent 說：「用 $workflow 開始本機練習。我要匯出 CSV。先用 $grill-with-docs 討論一個會改變輸出的問題。」

**先想想**：輸入零筆時，檔案要有欄名嗎？為什麼接手者需要知道？

<details><summary>看一個可以驗收的決定</summary>

假設你選擇保留欄名。交接寫下「空清單也要輸出 name 欄名」，附上需求來源與驗收條件。通過條件是用 CSV 讀取器讀到一列欄名、零列資料。把決定放進 OpenSpec，請接手者只靠紀錄說明預期輸出。
</details>

## 2．開啟 Jupyter Notebook

從[CSV 練習 Notebook](course/csv-export.ipynb)進入原型。有 JupyterLab 的學員可從教材根目錄執行以下命令，選 Python 3 kernel，再執行所有儲存格。

```bash
jupyter lab course/csv-export.ipynb
```

把一筆資料改成空清單。先預測，再看輸出和斷言。請學員說明哪個條件保證欄名仍在。記下測試到的輸入和輸出，讓下一位實作者用同一條件驗證正式入口。

## 3．用工具查證

用 SymDex 在練習專案查負責匯出的函式，再讀呼叫它的程式。用 RTK 看本機 Git 工作區的摘要；要比對具體程式時開啟實際 diff。請指出你找到的程式入口與測試入口。[工具指南](docs/tools.md)

**Hook 練習**：比較 `git status --short` 與 `git status --branch`。安裝後可依工具指南接入專案的 RTK hook。前者會轉為 RTK 摘要，後者維持原命令。這是工具使用前的 hook；第六節的 hook 由工作流結案事件觸發。安裝教材後，兩種觸發時機都能向學員說明。

## 4．寫 README，稽核 OpenSpec

讓同學照 README 開啟 Notebook 並重現空清單輸出。遇到含糊的操作句，就寫出動作及能觀察的結果。英文 README 可參照 ASD-STE100 Issue 9，中文說明使用一致術語與短句。[撰寫指引](docs/writing.md)

OpenSpec 結構驗證通過後，使用 `$audit-sdd-docs` 檢查本次變更。如果文件說空清單已通過，測試紀錄卻只有一筆資料，請指出缺少的證據並保留原任務狀態。[稽核步驟](skills/audit-sdd-docs/SKILL.md)

## 5．本機走讀與交付

先準備本次 change 的 `code-trace.md`。沿「驗收條件 → 匯出入口 → 測試 → 實際輸出」走一次，記下審閱者接受的範圍及待修項目。修正後重跑相關測試。同步規格並在本機封存，讓接手者找得到驗收紀錄。練習的完成條件是本機驗收與封存，無須 GitHub 帳戶、Issue 或 PR。

## 6．三個 workflow ID 才評估一次

同一個 repo 完成 A、B，另一個 repo 完成 C。A 的 Wiki 更新兩次，B 的結案命令重跑一次。哪一步應啟動評估？

<details><summary>核對計數</summary>

A、B 各占一個名額。Wiki 更新只累積證據。C 首次完成時，工作流交給 skill-evolution 評估 A、B、C。評估結果可以是證據不足。用這三個 ID 與結果檔回報後，再累積下一批。五次結案時的模式提示是另一項功能。[結案程序](skills/workflow/references/knowledge.md)
</details>

要看實作如何處理重試，可從教材根目錄執行 `python3 -B -m unittest discover -s tests -p test_workflow_state.py`。測試使用臨時索引。回到[課程首頁](README.md)可找到進階課程卡與維護命令。
