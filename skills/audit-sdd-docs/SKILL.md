---
name: audit-sdd-docs
description: Check SDD documents for instructions from previous revisions and status statements without test records. Use it for document inspection and cleanup.
metadata:
  version: "0.1.0"
---

# SDD document check

SDD means spec-driven development.
This skill checks documents against their applicable requirements and recorded results.
It puts instructions for the next task and records of previous work in different sections.

## Scope and sources

Use the document path and operation that the user supplied.
For an inspection request, report inspection results without document changes.
For a cleanup request, make the approved document changes and check the result.
Keep requirements, acceptance conditions, configuration values, task IDs, and checkbox states unchanged during cleanup.
Keep source code, test results, diagrams, and experiment data unchanged.
The approval for document cleanup applies only to document changes.

Read the applicable `AGENTS.md` and project writing contract before work.
Use the project's required language and ASD-STE100 issue.
Resolve project paths through its project records; keep the existing change and delivery state.
If the project uses OpenSpec, read its progress, handoff, and selected change documents.
Use the project's status command from the product root.
Get document paths from that result.

For current product READMEs in scope, apply the [README rules](../write-readme/SKILL.md#choose-the-pages) within this audit.
Select the layout by location. Check the first command, visible results and optional menu on the homepage.
Check the four ordered sections on module pages. Complete the review without invoking a second audit.
Preserve the original mode. A missing translation in an inspection is a finding only.
Keep the document's own structure for other Markdown files.

## 1. Record the starting state

Read the requirements, proposal, design, tasks, configuration, and validation records for the selected scope.
Find links from other documents before replacing a section or its heading.
Record file paths, file hashes, task IDs, checkbox lines, and the command output.
Keep files not in the edit set unchanged.

The step is complete when each file in the edit set has a recorded function and an initial hash.

## 2. Find incorrect instructions and duplicate content

Compare each instruction with its requirement source and recorded decision.
Use recorded approval to select the applicable revision.
Compare an implementation statement with the source and the callers that use it.
Compare a test statement with its test record and tested configuration.
Put each inspection result in one of these groups:

| Group | Meaning | Action |
|---|---|---|
| Instruction | Required action for the applicable revision | Keep it in the source document |
| History | Previous decision or state | Keep a source copy or a link to the existing record |
| Test record | Result for the recorded inputs and source files | Show its scope with the result |
| Difference | Sources disagree without an approved decision | Report the difference and keep affected text unchanged |

Record each inspection result with its path, section, source, proposed change, and affected links.
The step is complete when each inspection result has a source or a recorded limit.

## 3. Select the smallest document change

Give each meaning one source document.
Keep the action, its conditions, and its exceptions together.
Remove duplicate status text when an existing source gives the required information.
Keep an entry document only when readers must find instructions in different documents.
Keep necessary steps in the entry document.
Use links for details that apply only to some tasks.
Use the project's existing document structure and required headings.

For OpenSpec, use these document functions unless the project specifies different ones:

| Document | Function |
|---|---|
| Specs | Requirements and acceptance conditions |
| Proposal | Problem, scope, and impact |
| Design | Owner functions, decisions, and limits |
| Configuration | Selected values and required inputs |
| Tasks | Task IDs and checkbox states |
| Validation | Checks, results, source identities, and limits |
| Handoff | Next task and remaining work |

The step is complete when each planned edit has one source document and a recorded cause.

## 4. Keep previous records

If an edit replaces previous decisions, results, or approval records, read [the preservation procedure](references/preservation.md) before the edit.
Keep stored test records and existing result files at their recorded paths.
Give a previous diagram or trace a scope notice if its revision is not clear.
Keep its result and tested revision together.
A stored completion flag shows only the result that its source command measured.

The step is complete when readers can get all replaced records and their source paths.

## 5. Edit the applicable instructions

Write the next action first.
Use one term for each concept and one instruction per sentence.
Put each condition before its action.
Give each step an expected result and a response to failure.
Replace incorrect status statements with checked results and the required next action.
Keep previous test results in a different section from checks necessary for the revised behavior.

If sources disagree, report the difference before changes to the affected instructions.
Continue approved repairs to documents that the difference does not affect.

The step is complete when the reader can find the required action, conditions, source, and completion criteria.

## 6. Check the result

Compare requirement files, configuration values, task IDs, and checkbox lines with the starting state.
Check replaced records against their saved hashes.
Check that test records and result files have the same bytes.
Check local links and heading anchors.
Check affected links from other documents.
Use the project's document validator and whitespace checks.
For OpenSpec, use its strict validator for the selected change.
Use existing project checks for formulas or allocation tables when those meanings are affected.

Check English words, meanings, parts of speech, and sentence structure against the official ASD-STE100 source.
For Issue 9, use the [official specification](https://www.asd-ste100.org/assets/files/ASD-STE100_ISSUE9.pdf).
Use its technical-term categories only for terms that fit those categories.
Record the applicable terms and their meanings.
Automatic word counts help find long sentences.
They do not prove that the text agrees with ASD-STE100.
If a check is not complete, report it as `[Needs Verification]`.

If a check fails, repair the affected edit and do that check again.
The step is complete when each required check has a recorded result or a recorded limit.

## 7. Report and hand off

Report changes, verification results, remaining work, and the paths to applicable documents.
Show which records contain results for previous revisions.
Update the project's required progress and handoff records.
Give different status entries for implementation, tests, experiments, human acceptance, and delivery.

The task is complete when records agree with the checked scope and show each remaining limit.
