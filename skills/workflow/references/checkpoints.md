# Prototype and review checks

After the document check and Step 5.5, share the plan, scenarios and open decisions
in the authorized channel. Report material milestones there. Use an external inbox
only when the project permits it. Preserve unresolved decisions across sessions.

## Design questions

Use [prototype](../../prototype/SKILL.md) when an approved design question needs an example.
Use the project's artifact format. For a Notebook, start with the question, adjustable
inputs and a small scenario. Show state changes. Reuse accepted code and wait for
required human acceptance before moving prototype logic into production.

Projects that specify Notebook destinations can use the following design section.
Use unique names and paths relative to the project root. Omit it for existing modules.

```markdown
## New module prototypes

- download: `notebooks/download.ipynb`
```

Run the installed helper from the project root. Replace the example paths and baseline.
Use the actual design path inside this root. For separate worktrees use each root
and its own baseline. Read external design records directly when necessary.

```bash
python3 .agents/skills/workflow/scripts/checkpoint.py prototype . openspec/changes/download/design.md
python3 .agents/skills/workflow/scripts/checkpoint.py review . HEAD --paths notebooks/download.ipynb --readmes README.md
```

For `create`, prepare the approved example. For `reuse`, inspect the existing example
and acceptance evidence. An empty list means no marked modules. Fix invalid entries first.

## Before review

Use the fixed comparison commit, including changes since that commit. HEAD only works
when no intervening commit moved the baseline. For related READMEs pass exactly one
Notebook per call. Otherwise omit `--readmes`. Check `errors` even on exit zero.
The helper reads UTF-8 Python, shell, Notebook cell sources and Markdown READMEs.
It ignores Notebook output. Review other languages, generated artifacts and omitted
paths directly. Compare code with callers and tests. Use codebase-design and
improve-codebase-architecture for ownership problems. Check documentation against
the affected example with write-readme. Record evidence, skips and failures before human trace.
