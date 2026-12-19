---
name: architecture-analysis
description: Inspect dependencies, ownership and test coverage before module design or a refactor. Use for a standalone read-only architecture review or for Step 5.5 in workflow and OpenSpec apply.
metadata:
  version: "0.1.0"
---

# Architecture analysis

Read the project entry, [project mapping](../workflow/references/project-context.md) and
writing contract in `docs/output.md` from the mapped resources. Use the selected project's source and OpenSpec roots.
Respect its source lookup, language, evidence and approval rules.

**Standalone requests are read-only.** Inspect and report. Do not create a guide, edit a record,
register a workflow, start a prototype or apply a fix. Report missing or incorrect records with source evidence.
Use only read-only tools. If a source index is missing or stale, inspect the files directly.
Do not create or refresh an index, even when the normal development route calls for it.
Only a caller carrying existing development authority may use the
[OpenSpec handoff](references/openspec-handoff.md). The skill name, a change ID or a suggested fix grants no authority.

## Inspect before choosing a design

1. Read the project overview in `openspec/framework.md` if present. Use the existing system diagram and guides
   for orientation. Check approved decisions and the reason for current behavior. Distinguish intent,
   observed behavior and unknowns. Verify relevant facts against the working tree, including uncommitted edits.
2. Trace a concrete input from the public entry to the state owner and outputs. Follow direct callers,
   indirect consumers, serializers, configuration, exports, tests and fixtures. Identify units, boundaries,
   failure paths and side effects. Distinguish data flow from import direction and calculations from state changes.
   A matching field name alone does not establish a dependency.
3. Start with the affected paths. Expand for shared state, interfaces, cycles or uncertain consumers.
   Cover every affected path before the first prototype or code edit. For a requested system review, cover
   the requested system and identify gaps. Use [codebase-design](../codebase-design/SKILL.md) to check
   dependency direction and ownership. Keep core rules independent of reporting. For concrete friction,
   use the analysis in [improve-codebase-architecture](../improve-codebase-architecture/SKILL.md).
   In read-only mode deliver findings in chat. Do not run a report writer.
4. Reuse an adequate design. When viable choices differ, compare owners, caller impact, testability and cost.
   Explain the chosen trade-off. List files to reuse, change and leave alone. Order edits by dependencies.
   Give each concern an owner, evidence, consequence, scoped repair and check. Report unrelated work separately.
5. Before editing, predict observable results and affected dependencies. Link complete cases and add
   inputs, expected results and checks for changed, missing or new cases. Include applicable boundaries
   and failure paths. Plan [TDD](../tdd/SKILL.md) at the actual caller interface. Assess performance risk
   every time. For frequent or costly paths, suspected regressions or explicit speed goals,
   plan a baseline before edits and a matched comparison afterward. Specify workload, outputs, units,
   metric, environment, warm-up, repetitions, variability and any agreed threshold.

## Check documentation dependencies

By default, trace affected guides, definitions and inbound references, including translations and Notebook cells.
For an explicit full review, inventory project Markdown and Notebook references. Record exclusions and unresolved targets.
Compare the documented inputs, workflow and outputs with their owners and callers.
Use [audit-sdd-docs](../audit-sdd-docs/SKILL.md) in inspection mode. For current READMEs use the
[README checks](../write-readme/SKILL.md#choose-the-pages) within the same inspection.
Return the affected path, heading, evidence, impact and proposed check in the existing brief.
Keep standalone reviews read-only. Do not start a second workflow or broaden the requested scope.
During authorized development, reuse the findings at Step 5.5 and check changed references before review.

## Return a brief

Show the system context, dependencies and ordered implementation instructions in the user's language.
Include references, assumptions, tests and performance risk. Include a directed diagram when a change
crosses modules, alters a shared interface or changes dependency direction. Label proposed relationships.
Preserve the separate [Archify and human trace](../workflow/references/architecture.md) requirements.
If evidence changes required behavior or an unresolved dependency affects correctness, identify the
decision and pause only dependent work. Never infer approval from a completed assessment.
