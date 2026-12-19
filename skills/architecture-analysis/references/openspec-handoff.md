# Step 5.5 in authorized development

Load [architecture-analysis](../SKILL.md) and use this procedure from the project workflow and direct apply. It adds no routine approval.
For a standalone request use only the [read-only analysis](../SKILL.md).

## Before the first prototype or edit

1. Confirm the selected change, pending implementation, user authority and permitted roots.
   Respect the caller's guards. For status-only, mode-only, blocked, read-only, completed or review-only
   routes return to the caller without writing. Do not start a second workflow.
2. Read the CLI-resolved context, applicable decisions, tasks and the project guide.
   Complete the [document check](../../workflow/references/delivery.md#openspec-document-check) if due.
   For a schema without these documents use its established equivalent. Do not invent a parallel schema.
3. Follow the task link to the assessment. Compare the approved scope, design, relevant source, callers,
   tests and local edits against its evidence. A commit ID alone is insufficient. Verify and reuse
   current findings. For absent or stale findings run the [analysis](../SKILL.md#inspect-before-choosing-a-design)
   for all affected paths, including consumers of a changed contract. Preserve unrelated findings.
   Resolve conflicts before dependent edits. If scope expands later, repeat this check before that work.
4. Record only changed facts and plans as described below. Repeat affected OpenSpec and link checks
   after document edits. A record-only update must not cause a loop. Show one brief per handoff.
   When workflow calls apply, reuse the brief and unchanged documents. On a fresh resume summarize
   the verified findings and pending task. Continue the existing prototype, acceptance and TDD route.

## Write to the existing owners

- **Current system**. In `openspec/framework.md`, start with the system overview, entry points, state
  owners, dependency directions and links to diagrams and walkthroughs. When absent, create only that
  overview and verified affected entries. Expand incrementally. Correct verified in-scope errors immediately
  and cite them in the brief. Keep proposed architecture out of this guide.
- **Task lookup**. Give each task its context, rule, entry or owner, consumers, relevant tests,
  source review status and link to the applicable assessment. Distinguish same-named rules.
  Label unreviewed rows. List areas without entries under Coverage and gaps.
  A reviewed source row does not certify a passing test.
- **Change plan**. Under Decisions in `design.md`, keep a short Step 5.5 architecture analysis.
  Write the shared rule once. Give each distinct path a stable heading, or use the section for one path.
  Include source evidence, owner, callers, dependency effects, design rationale, ordered changes,
  predicted outcome, cases and performance risk. Link existing evidence instead of copying it.
- **Work list**. Link relevant `tasks.md` items and reviewed guide rows to their matching design headings.
  Resolve paths from each document. Preserve task IDs, states and decisions. Do not create an extra
  assessment file or rewrite records when no facts changed.

## Before review and after moves

Compare the actual diff, consumers and observed outputs with the predictions for every affected path.
Use TDD for authorized corrections and repeat affected checks. For planned timing work compare identical
workloads and outputs. Store observed results and limits in the existing `validation.md` or project equivalent.
Summarize matches with links. Explain discrepancies, newly affected dependencies, missing checks
and verified guide corrections in chat. Passing behavior tests alone cannot demonstrate a speedup.

After every architecture change refresh the affected guide entries to match the implementation.
Check source and evidence links, including links into the change after archive moves. Keep human trace,
approval, publication and unrelated issue handling with their existing owners.
