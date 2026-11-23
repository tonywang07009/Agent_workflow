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
