# Development delivery

## Scope and authority

For a new workflow, complete the entry interview with `$grill-with-docs` before
delivery: confirm intent, goal, non-goals, observable acceptance, ownership, and
stop conditions, asking one unresolved decision at a time and waiting for answers.
On resume, reuse confirmed requirements without another interview or confirmation.
Re-enter `$grill-with-docs` only for user-introduced new requirements; clarify their
scope and impact before updating scope or implementing them.
Identify the scoped changes, their goals, dependencies, and OpenSpec locations.
Include only user-confirmed scope, not every change found in the repository.
Confirm scope changes before updating the index and affected OpenSpec artifacts.

Project `AGENTS.md` owns constraints and context selection; the selected OpenSpec
project toolbox owns concrete tool routing. Read [project-context.md](project-context.md)
for setup or ambiguous mappings. OpenSpec owns requirements,
design, tasks, and acceptance. Read [github.md](github.md) for Issue/PR identities,
publication authorization and serial manual-merge scheduling; read
[architecture.md](architecture.md) for diagram refresh and human trace. The user index owns navigation, resume hints, and
preferences. Do not copy entire skills into specifications.

This delivery contract requires OpenSpec in the target project. If the user
requests work without it, honor that request but do not claim that this workflow's
completion contract was met or add it to the five-workflow count.

## Teaching during delivery

Use the workflow's saved teaching level independently of `change`/`auto` mode.
In the first workflow, before the entry interview, introduce the complete route:
requirements interview and records, project context/setup, architecture design,
OpenSpec and Issue, implementation/tests/review, complete trace and human
walkthrough, spec sync/archive/README preparation, PR review and manual merge,
and whole-project knowledge closeout.
Explain each stage's purpose, expected output, and where the user participates.
Introduce unfamiliar terms in plain language; skill names alone are not teaching.
Do not create setup, OpenSpec artifacts, or state before the confirmed-scope gate.

For each stage of a full-teaching workflow:
- Before acting, explain the problem being solved, planned work, expected files
  or evidence, and how those outputs feed the next stage. Tie it to this project.
- After acting, explain what actually changed, where to inspect the outputs,
  what establishes completion or remains unresolved, and why the next step follows.
  A failed or skipped stage gets an honest explanation, never a success recap.
- Cover every change's stages with project-specific explanations. Reuse terminology
  already taught; do not replay the whole overview at each change or tool call.

From the second registered workflow onward, use brief prompts stating the current
stage, immediate task, and next step; include relevant results/evidence in normal
completion reports. If the user asks to learn more, explain the current topic's
purpose, rationale, files, and a concrete example, then continue authorized work.
A one-topic question does not change the saved level. An explicit request for
more or less teaching throughout this workflow changes its saved full/brief level;
later new workflows still default to brief.

Save only explanations actually delivered, using the topic keys in state.md.
On resume, summarize current progress and continue missing explanations rather
than restarting the overview or rerunning finished work. Markers track teaching,
not implementation completion or human approval. Never omit a newly relevant
decision or current result solely because a related topic was taught earlier.
Explain at meaningful stage/decision boundaries, not every read/search command.
After explaining, proceed within existing authorization; wait only at existing
decision, permission, human acceptance, or change-mode boundaries. Do not ask
whether the user understood each explanation or wants to proceed after each one.

## Within each change

Use the [project delivery selection](project-context.md#delivery-selection) throughout this guide.
For local delivery skip Issue, PR, branch publication and merge steps, including during teaching.
Finish each change at `archived` after acceptance, sync, archive, trace and README verification.
For GitHub use `prepared`, then `awaiting_merge` and finally `merged`.
Both routes require the same review and human acceptance. Use the selected project diagram tool.

Process changes in dependency order, one at a time. Record a fixed Git comparison
point before implementation and identify existing user edits. If review scope
cannot be established reliably, clarify it without overwriting existing work.

| Stage | Skills when needed | Exit condition and handoff |
|---|---|---|
| Intent/design | Reuse the entry interview; `grill-with-docs` for user-introduced new requirements; `domain-modeling` for terminology; `codebase-design` for interfaces | Clear goal, acceptance, owner, interface, dependencies. Do not repeat confirmation on resume or at each change. Reuse adequate design; use `improve-codebase-architecture` only for concrete architecture friction. |
| Specification/Issue | `openspec-explore`, `openspec-propose` | Artifacts ready; one scoped Issue tracks approved goals/dependencies within publication authorization. Initial architecture view linked to interview/specs. |
| SDD document check | `audit-sdd-docs` after OpenSpec validation | Follow [the document check](#openspec-document-check). Keep scope, task states and approval limits. |
| Step 5.5 | [Architecture handoff](../../architecture-analysis/references/openspec-handoff.md) | After the document check, complete the assessment for all affected paths before prototype or code. Reuse verified findings in apply. |
| Prototype if needed | [Prototype and review checks](checkpoints.md), `prototype` | Resolve the design question before implementation. |
| Implementation | `openspec-apply-change`, `tdd`, `ponytail` | Acceptance-driven RED/GREEN and local requirement/implementation/test checks after each verifiable behavior. Repair clear in-scope findings and rerun affected checks; clarify scope/requirement decisions. Document TDD exceptions. |
| Review/human trace | `code-review`, `ponytail-debt`, scoped `improve-codebase-architecture`, archive trace contract | Reconcile the [OpenSpec improvement register](technical-debt.md), resolve acceptance defects, refresh diagrams/code-trace.md and the required README language files, then walk files/data flow against OpenSpec/tests. Review the required language files within the same human trace. Present justified deferrals and obtain human acceptance. |
| Prepare delivery | `openspec-sync-specs`, `openspec-archive-change` | Required evidence accepted; sync specs and prepare archive, path-verified diagrams/trace and root README on the delivery branch. Stage prepared, not completed. |
| PR/manual merge | `write-reviewable-pr`, project GitHub route | One PR includes the full delivery. Await user merge; revalidate changed heads. Verify merge and Issue disposition, then mark merged. |

At milestones and before review follow [the scoped checks](checkpoints.md).
Before review, use the Step 5.5 handoff to compare actual effects with the plan and refresh the guide.
When preparing the archive, update affected framework.md evidence links and check the moved targets.

At the current change boundary, update any active project trial record with actual evidence.
Resolve the trial record from the selected project rules. If no trial applies, skip that update.
A change that has not reached its selected delivery boundary does not complete a trial slot.
At the current change boundary, read the selected project's idea index if it exists.
Report pending ideas before starting another change. Follow the project's review timing rule.
A recorded idea does not authorize implementation. Reuse an explicit user decision when one exists.

Load only needed stage references. The available `grill-with-docs/workflow.md`
supplies shared architecture/evidence principles, not a requirement to run every
skill on every task.

## OpenSpec document check

Use this check after creating or revising OpenSpec documents and completing the required OpenSpec validation.
Complete it before implementation uses those documents.
For unchanged documents on resume, reuse the recorded check and its source hashes.
Pure status or mode requests perform only the requested operation.

1. Pass the selected change path to [audit-sdd-docs](../../audit-sdd-docs/SKILL.md).
   Check only that change and the links needed to understand it.
2. Apply document cleanup within the existing task authorization.
   Keep requirements, configuration values, task IDs, checkbox states, and raw results unchanged.
3. Record repaired findings, remaining differences, source hashes, and validation results in the change's existing validation record.
4. When the change includes semantic pseudocode, check line-numbered steps, symbol definitions, source-field mappings and worked traces.
   Compare the required order and refusal paths with specs and scenarios. Preserve the selected project writing guide.
   The audit skill owns preservation and content checks; use its procedure rather than copying it here.
5. If documents changed, do the affected OpenSpec and link checks again.
   Continue the authorized next stage when the documents agree with their approved sources.

If sources disagree about a requirement, resolve that difference before dependent implementation.
If the skill is unavailable, report the missing dependency and keep independent authorized work moving.
A document check does not establish test success, human acceptance, or delivery.
It adds no routine confirmation request.

## Integrating downstream checkpoints

`workflow` carries the authorized change through its lifecycle. Downstream
messages such as "ready for apply" or "suggest archive" are handoffs: continue
to that stage without asking the user to repeat apply/archive. Pass the selected
change ID explicitly to avoid another selection prompt. Show sync differences;
authorization to develop the change includes necessary local sync/archive
preparation; remote commits, pushes and publication use the configured explicit
authorization. The user performs the merge.

This integrates routine handoffs only. Preserve explicit project requirements,
unresolved scope/behavior, and genuine permission boundaries. `auto` never bypasses
unsupported workspace-planning operations or missing acceptance evidence. Follow
current authorization and available tools for agent reviews; never claim an
unperformed review.

## Change boundary

For GitHub, complete the project README step below on the delivery branch before PR
publication. Verify the PR merged before reporting a completed change boundary
or continuing to the next change. This applies in both `change` and `auto` modes.

Save original/archive paths, stage, evidence, current change, Issue/PR/head and next action before
pausing or reporting completion. An archive directory is prepared local evidence,
not proof of remote integration. Include the archived `code-trace.md` path in the evidence and
report; its format and verification belong to openspec-archive-change's
[code trace contract](../../openspec-archive-change/references/code-trace.md).
For example:

> Login passed human trace; its code, specs and archive documents are merged.
> Evidence: `<actual file>`; archive: `<actual directory>`.
> Project: 1/3 changes merged. Cart is next; waiting for you to continue.

While awaiting merge, both modes stop before any next change. After verified
merge, `change` mode ends the turn; `auto` reports and continues to the next
dependency-ready change. Before an interruption, checkpoint useful progress.
On resume, summarize and inspect actual tasks; do not rerun completed work or
restart settled interviews.

## Project README

Before human trace, prepare the affected project README sections for review.
Resolve language choices and reading paths through the project's writing contract.
Use the selected language files and links required by that contract.
Review all required language pages together during the change's existing human trace.
After acceptance and sync/archive preparation, finish delivery links before PR publication.
If final edits change meaning, review the affected text again in the same trace process.

The root README is the current user manual and file guide for delivered functionality.
Preserve useful content and update affected sections. Create missing root README files
only as required by the project writing contract. Do not generate a README for every directory.

Use [write-readme](../../write-readme/SKILL.md) for all requested language pages.
Check the root first-use example and optional CLI separately. Apply the four sections only to module pages.
Keep prerequisites and essential limits next to the affected step.
Link to setup, file trees, maintenance, architecture and validation details in their own guides.
Verify those references against the working tree and code trace. Preserve prior results and incoming links.
Use one scoped document audit. Reuse unchanged evidence from the architecture assessment.

Check paths, links, and documented commands against actual project entry points,
and run applicable documentation validation. Report commands that could not be
executed as unverified. Do not claim README closeout until these checks finish;
report its path and validation with the change result. Resume a pending README
update directly. Reuse acceptance for unchanged content; review changed meaning.
Do not archive the change again merely to resume README work.

## Project completion

Checkboxes alone are insufficient. Verify each scoped change's artifacts, tests,
review, human acceptance, sync/archive/README preparation, manual PR merge for GitHub and required cross-change acceptance. Complete the bounded navigation,
interview and route-specific closeout in [knowledge.md](knowledge.md) before calling complete. Return to affected
work when checks fail. Never remove unfinished scope merely to permit closeout;
cancellation or scope removal requires an explicit user decision.

Call `complete` as described in state.md, attaching project-level acceptance
evidence files. The helper checks structural conditions and file existence; the
agent must verify that their contents actually establish acceptance.

Repeat completion of the same ID is idempotent. New requirements after closeout
use a new workflow, without reusing already counted changes. Report project root,
all original/archive OpenSpec paths, validation summary, and cumulative count.
Run the [completion hook](knowledge.md#completion-hook). Handle any due mode offer and local Wiki offer.
For GitHub, included knowledge closeout has already run before completion.
