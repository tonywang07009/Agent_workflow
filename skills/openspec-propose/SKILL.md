---
name: openspec-propose
description: Propose a new change with all artifacts generated in one step. Use when the user wants to quickly describe what they want to build and get a complete proposal with design, specs, and tasks ready for implementation.
license: MIT
compatibility: Requires openspec CLI.
metadata:
  author: openspec
  version: "1.0"
  generatedBy: "1.4.1"
---

# Propose a change

Use the project rules to locate the OpenSpec planning directory and toolbox.
If the mapping is unclear, read the [project context guide](../workflow/references/project-context.md).
If the goal is unclear, ask one question about the intended behavior.
Use the existing change when the user requests a continuation.
If a new name conflicts with an existing change, clarify which change to use.

Apply [Architecture-aware OpenSpec](../grill-with-docs/workflow.md#architecture-aware-openspec) to the selected scope.

1. Derive a change name from the goal. Run `openspec new change "<name>"`.
2. Run `openspec status --change "<name>" --json`. Read the artifact dependencies and the implementation prerequisites.
3. For each required artifact that is ready, run `openspec instructions <artifact-id> --change "<name>" --json`.
4. Read the completed dependencies. Write the artifact at its resolved path. Follow the template and the [change document rules](change-documents.md).
   Apply the returned context and rules to the text. Keep the instruction blocks out of the document.
5. Check that the file exists. Refresh the status before selecting the next artifact. Complete the specs, design, tasks, and schema prerequisites.
6. Write `introduction.md` in the resolved change directory. Run `test -s "$change_dir/introduction.md"` with the resolved change directory. Open its links to the specs, design, and tasks.
7. Report the change path, artifact paths, and current CLI status. Hand the result to apply when implementation is authorized.

Some CLI versions omit extended path fields. Use the installed CLI instructions and the actual change directory to resolve these paths.
The kit checks the introduction separately from schema validation. Preserve the project schema.
