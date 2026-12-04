# Agent workflow

[繁體中文](README.md) · English

Use this kit for your first local project with `$workflow`. You decide how a feature must work. The agent records your decision as acceptance criteria in OpenSpec. At delivery, you can check the code and test results against those criteria.

## Main workflow

One workflow covers the agreed project scope. It can contain several OpenSpec changes. When you resume, the agent continues from the saved stage.

```mermaid
flowchart LR
    start(["Start or resume"]) --> spec["Confirm requirements and specs"]
    spec --> build["Implement and test"]
    build --> review["Human acceptance and archive"]
    review --> finish(["Close the workflow"])
```

<details>
<summary>Execution modes and completion rules</summary>

Accept each change before the agent archives it locally.

- In `change` mode, the agent waits for your confirmation before it starts the next change.
- In `auto` mode, the agent starts the next change when its required changes are complete.

The agent collects evidence during the workflow. Each completed workflow ID counts once. After three different IDs, the agent uses those three completion records and available Wiki evidence to assess the skills. [Workflow rules](skills/workflow/SKILL.md) · [Completion and assessment](skills/workflow/references/knowledge.md)

</details>

## Install the tools and skills

Run the command from the kit root. Supply the project path, a known symbol, and its project-relative file name.
This example assumes that `src/download.py` defines `resume_download`.

```bash
bash setup-tools.sh "/absolute/path/to/your-practice-repo" resume_download src/download.py
```

On Linux, WSL, or macOS, use Bash, Python 3.11 or later, and a Codex CLI with MCP tool call support.
Run setup for a trusted Codex project. The script reuses available tools and installs missing tools.
It builds the project index and adds SymDex to the project Codex configuration.
On first installation, it also copies the kit skills.
Check that `PASS: Codex MCP found` gives the correct file name. [Setup requirements and tool sources](docs/tools.md#project-tool-setup)

## Upgrade installed skills and kit resources

Run the command from the new kit root. Install Git for text merges.

```bash
python3 -B install.py --upgrade "/absolute/path/to/your-practice-repo"
```

The script compares each file with its last installed original.
It skips files that match the new release. It updates an unchanged original directly.
For a local edit, it saves the differences. After the scan, it shows one file at a time.
Enter:
-  `a` to apply the displayed action
-  `k` to keep the current file,
-  `l` for later, 
-  `q` to stop.
For a conflict, 
- `a` selects the entire release file.
For an old installation without an original, the script shows the difference between the two files.
Run the same command to resume. The project stores originals and pending edits in `.agents/workflow-kit/upgrade.sqlite3`.

For a new change, read `introduction.md` first. It gives the purpose and reading order of the specs, design, and tasks. [Document rules](skills/openspec-propose/change-documents.md)

## Manual installation

1. Open the directory of an existing practice project. Run `pwd`. Record the absolute path that the command shows.
2. Go to the root directory of this kit. Run the package check.

   ```bash
   python3 -B verify.py
   ```

   If the check fails, read the error message in the terminal. Correct the error before you run the check again.

3. When the check shows `PASS`, replace the example path with the absolute path of your practice project. Run the installation command.

   ```bash
   python3 install.py "/absolute/path/to/your-practice-repo"
   ```

4. Check the terminal for `Installed 15 skills; no existing skills replaced.` If the installer reports a conflict, look at the existing items in its message. After a successful installation, check these directories in your practice project.

   ```text
   .agents/skills/
   .agents/workflow-kit/docs/
   .agents/workflow-kit/management/
   ```

5. Set up external tools as necessary for the exercise.

   - Use SymDex to find code symbols.
   - Use RTK to read a Git summary. You can ask the agent to help with setup.
   - References
     - [Tool selection and uv installation](docs/tools.md)
     - [Tool list](%23%20MCP%20%E5%B7%A5%E5%85%B7.txt)

## Work with the agent

After installation, you can ask the agent to read the interactive lesson and the teaching guide for each stage. Copy the prompt below into the agent conversation for your practice project.

- References
  - [Interactive lesson](teach.md)
  - [Teaching guide](skills/workflow/references/delivery.md#teaching-during-delivery)

```text
Use $workflow to guide me through the local exercise.
Explain which tools you use at each stage and what evidence you record.
```

## Kit files

| Location | Purpose |
|---|---|
| [skills/](skills/) · [Skill responsibilities](docs/skill-contracts.md) | Instructions, inputs, and handoffs for 15 skills, including workflow, llm-wiki, and skill-evolution. |
| [Project rules template](management/AGENTS.md) · [OpenSpec project templates](management/openspec-project/) | Record the rules, tools, and acceptance checks for the practice project. |
| [install.py](install.py) · [verify.py](verify.py) · [tests/](tests/) | Install skills and resources. Check package integrity, installation conflicts, workflow state, and candidate skills. |
| [Offline course cards](index.html) · [Lesson data](course/lesson.json) · [Speaker notes](course/speaker-notes.zh-TW.md) | Lessons and their exercises. |
| [Earlier workflow diagram](course/workflow.html) · [Diagram source](course/workflow.archify.json) · [Build script](course/build.py) | The diagram records an earlier course design. The script updates the course cards. It can also rebuild the diagram with Archify. |
| [Maintenance guide](course/weekly-runbook.zh-TW.md) · [Historical sources](course/sources/) | Maintenance intervals, skill assessment procedures, and historical teaching material. |
