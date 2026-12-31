# Agent workflow

[繁體中文](README.md) · [English](README.en.md)

Use this kit to guide an agent through a project. You agree on observable results, review the implementation against those results and decide when to accept it. Try the offline check before changing a practice repository.

## Main workflow

```mermaid
flowchart LR
    A(["1. Agree on scope"]) --> B["2. Design and test"] --> C{"3. Accept?"}
    C -->|Revise| B
    C -->|Yes| D(["4. Deliver"])
```

1. Agree on requirements. Choose a delivery route when you first set up the project.
2. Read the [change introduction](skills/openspec-propose/change-documents.md). Trace dependencies before a prototype or implementation. Test the agreed behavior.
3. Review the [architecture and walkthrough](skills/workflow/references/architecture.md), tests and README. Request corrections or accept the change.
4. Sync the specs, archive the change and verify the links. Finish the selected route.

| Project choice | When a change is complete |
|---|---|
| [Local](skills/workflow/references/project-context.md#delivery-selection) | Human acceptance, verified archive, code trace and README. No GitHub account needed. |
| [GitHub](skills/workflow/references/github.md) | One Issue and one PR per change. You merge the reviewed PR. The agent verifies the merge and Issue outcome. Publication needs separate authorization. |

The agent saves the choice in the project toolbox. Resuming keeps the recorded route. In `change` mode the agent pauses after each delivered change. In `auto` mode it can continue after the same checks.

## Check the kit offline

Run commands from the kit root with Python 3.11 or later. This check uses the standard library and a temporary project. It needs no account or network connection.

```bash
python3 -B verify.py
```

Look for `PASS` and `23 skills`. [The verifier](verify.py) checks the [manifest](SHA256SUMS), links, course files, temporary installation and refusal cases. If it fails, check the reported file against the original kit before installing. A pass leaves your practice project unchanged.

## Install in a new practice project

Replace the path with an existing project directory. For development, use a host that can load project skills and an available OpenSpec CLI. Install Git for version comparisons and upgrades.

```bash
python3 -B install.py "/absolute/path/to/your-practice-repo"
```

Expect `Installed 23 skills; no existing skills replaced.` Check `.agents/skills/` and `.agents/workflow-kit/` in the practice project. [Installation](install.py) copies skills, guides and templates. It leaves existing project rules intact. Open a new agent session **in the practice project**. If files already exist, inspect the reported conflicts and use the upgrade path for an existing kit.

<details>
<summary>Optional tool setup with a real symbol</summary>

On Linux, WSL or macOS, use Bash and a Codex CLI with MCP tool calls. This example requires a trusted project where `src/download.py` defines `resume_download`. Substitute a real symbol and file. Review [tool sources and side effects](docs/tools.md#project-tool-setup) first.

```bash
bash setup-tools.sh "/absolute/path/to/your-practice-repo" resume_download src/download.py
```

This command can install missing tools, copy the kit on first use, build an index and modify the project Codex configuration. Check that `PASS: Codex MCP found` names the correct file. Archify is external. Check the project's diagram requirements before delivery.

</details>

## Upgrade an existing installation
1. re pull the git content  
2. Run this command from the **new kit root**. Review local work first. [The upgrader](upgrade.py) applies unchanged originals automatically and presents local differences for review.

```bash
git pull
python3 -B install.py --upgrade "/absolute/path/to/your-practice-repo"
```

Choose `a` to apply the displayed action, `k` to keep the current file, `l` to defer or `q` to stop. In a conflict, `a` replaces the whole file with the release version. Older installations may lack an original for comparison. Run the same command to resume. The project keeps originals and pending decisions in `.agents/workflow-kit/upgrade.sqlite3`. Check for `Pending files: 0`.

## Explore the kit

- [Workflow](skills/workflow/SKILL.md) · [Skill responsibilities](docs/skill-contracts.md) · [Writing rules](docs/output.md) · [README templates](management/readme/)
- [Project rules](management/AGENTS.md) · [OpenSpec templates](management/openspec-project/) · [Tools](docs/tools.md) · [Tool list](%23%20MCP%20%E5%B7%A5%E5%85%B7.txt)
- [Tests](tests/) · [Validation history](docs/validation.md) · [Provenance](PROVENANCE.json) · [Teaching guide](skills/workflow/references/delivery.md#teaching-during-delivery)
- [Offline lessons](index.html) · [Exercise](teach.md) · [Lesson data](course/lesson.json) · [Speaker notes](course/speaker-notes.zh-TW.md)
- [Earlier diagram](course/workflow.html) · [Source](course/workflow.archify.json) · [Build script](course/build.py) · [Maintenance](course/weekly-runbook.zh-TW.md) · [Historical sources](course/sources/)

[Local state](skills/workflow/references/state.md) counts each completed workflow ID once across projects. The agent [assesses skills](skills/workflow/references/knowledge.md) after each batch of three completions. It offers automatic continuation once after five. Neither changes your delivery route.

## Ask the agent in the practice project

```text
Use $workflow to help me add a keyword search to a lost-and-found list.
Walk me through one matching item and a query with no matches.
Show how the tests and the delivery record support acceptance.
```
