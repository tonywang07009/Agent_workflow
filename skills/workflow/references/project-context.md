# Resolve project context

Read this on first setup, a project switch, or a missing/conflicting mapping.
Use applicable AGENTS.md, then the workflow index's project_context. Explicit
user-selected context wins over a guessed default. Multiple matches require
selection; never use the newest file as an implicit project choice.

## Resource locations

In this source kit, docs/ and management/ are at the kit root. install.py copies
them to <target>/.agents/workflow-kit/docs/ and management/.
Resolve those paths from the target repository, not the original author's machine.
With a nonstandard skill installation, ask for the kit-resource location if it
cannot be found. A missing guide does not prove tool availability. The same resource pack
contains docs/output.md and management/readme templates. Resolve Archify and GitHub
capabilities in the selected toolbox; record actual repository/target branch,
publishing authorization, discussion/idea/architecture roots, trial records, and required checks.
For explicitly requested environment setup, read the resource pack's
docs/tools.md. Prefer project-scoped configuration; show concrete differences
and obtain confirmation before new user/system-level changes. Installation
does not register a workflow or initialize project state before scope confirmation.
Read project rules for deferred technologies and excluded tools.

## Delivery selection

On first setup, read the project rules and mapped toolbox. Reuse an explicit selection.
Otherwise ask once whether the project uses local archive or GitHub delivery.
For example, a classroom exercise can finish after local acceptance and archive.
A shared repository can require an Issue, a reviewed PR and a verified manual merge.
Do not infer the choice from a remote, credentials or silence.

After scope confirmation, save `delivery` as `local` or `github` in the selected project toolbox.
Pass it explicitly in each new registration. On resume use the workflow record.
Legacy records without this field retain local delivery. Resolve conflicts before dependent work.
A new project choice cannot silently migrate active or completed workflows.
Checkpoint mode controls when to pause independently of delivery.

## First setup

1. Decompose the goal into evidence needs and scoped changes. Read the tool guide;
   choose only relevant capabilities and inspect their availability.
2. Locate existing OpenSpec with the installed CLI. If absent, explain the required
   initialization and use the current upstream setup only within authorization.
   Do not initialize OpenSpec in a teaching kit or a read-only reference.
3. Reuse existing project routing records where adequate. Otherwise adapt
   management/openspec-project/spec.md and toolbox.md into
   <actual-openspec-root>/projects/<project-key>/, using a stable scoped project key.
   This grouping is a kit convention, not a CLI schema or change ID.
4. Populate actual routes, commands, effects, fallback and acceptance. Replace
   placeholder values before execution. Correctness/completeness take priority.
   Preserve the CLI's feature spec/design/tasks paths and existing AGENTS rules.
5. Record absolute spec_path, toolbox_path and wiki_root under project_context in
   the workflow state request. The Wiki directory need not exist before consent.
   Merge management/AGENTS.md guidance only if target setup is in scope; never
   replace the whole existing file.
6. Show the goal, selected capabilities, contract paths and any unresolved choice.
   Continue already-decided work without adding a setup approval gate.

## Resume and direct skill invocation

Read the mapped spec/toolbox before choosing tools; obtain task counts and evidence
from actual change artifacts. Summary includes project contract and active change
paths. Indexes are navigation, not evidence. Correct verified moved references
directly and checkpoint them. Keep legacy state version 1 readable; enrich it when
context is resolved rather than resetting counts.

A directly invoked lower-level skill uses the same context via AGENTS or the
available workflow index, without starting unrelated workflow stages or registering
a second workflow. Outside workflow, use an explicitly selected existing project
contract or the project's own approved evidence rules. If context is missing,
resolve that selection before using a project-specific default.

## Ownership

AGENTS.md: root constraints and context selection.
Project toolbox.md: effective tools, fallbacks, commands and task packets.
Project spec.md: routing acceptance; feature specs stay with OpenSpec.
Skills: procedures and handoffs. Wiki: durable knowledge/evolution evidence.
Project records persist after change archives so completed-workflow curation can
resolve the original scope. Do not archive projects/ as though it were a change.
