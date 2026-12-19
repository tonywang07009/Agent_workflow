# Customization and acceptance

## Editing map

| Change | Owner | Keep aligned |
|---|---|---|
| Invocation, resume summary, change checkpoint | SKILL.md | delivery.md handoffs and examples |
| Stage order, completion evidence, downstream skill | references/delivery.md | Actual available skills; do not copy their procedures |
| OpenSpec document check | references/delivery.md#openspec-document-check | SKILL.md trigger; installed audit-sdd-docs |
| Human change acceptance and project README closeout | references/delivery.md | SKILL.md checkpoints; root README as user manual and file guide |
| First-workflow teaching and later brief prompts | references/delivery.md; scripts/state.py | SKILL.md; references/state.md teaching level and topic markers |
| Knowledge closeout | references/knowledge.md | Target project's Wiki governance, not teaching snapshots |
| Tool selection and project mapping | references/project-context.md; installed docs/tools.md | Active OpenSpec project spec/toolbox; source templates under management/ |
| Five-workflow threshold | scripts/state.py SWITCH_AFTER | SKILL.md, state.md, acceptance examples |
| State path, fields, migration | scripts/state.py, references/state.md | All installed copies share one protocol; migrate explicitly, never reset old data |
| Name, UI text, invocation example | SKILL.md frontmatter, agents/openai.yaml | Folder name and `$workflow` references |

Change delivery.md to change when review runs; change code-review to change how
review works. Use the target project's validation commands and document locations,
not hard-coded project paths. Link new references with a clear loading condition.
Roll back procedures by restoring the skill version, preserving user state.
Switching back to change mode does not require resetting completion history.

## Example requests

```text
$workflow Build a shop with login, cart, and checkout.
$workflow
$workflow Show the goal and progress only; do not implement.
$workflow Switch to automatic continuation between changes.
$workflow Pause after each complete change again.
```

Delivery requires OpenSpec CLI and the skills needed for the selected stage.
Read the active skill catalog and project installation record for the installed set.
The OpenSpec document check requires audit-sdd-docs.
The installation record does not prove that CLI/MCP tools or project settings are ready.
Instructions are English; user-facing replies
follow the user's language.

## Acceptance scenarios

Use the selected project's test route for helper checks.
Use a bundle test command only when the matching tests exist in that checkout.
Tests must use temporary state, not personal history.
The following agent behaviors require practice-project execution.
String matching or JSON validity cannot prove them:

1. **New GitHub project:** begin with `$grill-with-docs` to confirm intent and scope for
   login, cart depending on login, and checkout. Ask one unresolved decision at a
   time and wait; do not set up the project, register the workflow, or begin specs
   or implementation before requirements are confirmed. Continue
   from login specs through implementation, review, human trace, sync/archive/README preparation
   and one PR. Wait for user merge, verify it, then pause after login; do not implement cart in change mode.
2. **Resume:** with cart tasks 2/4 complete, start a new conversation. First show
   goal, 1/3 changes, 2/4 tasks, validation status, and actual paths, then resume.
   Do not repeat the interview or ask for reconfirmation. Multiple active workflows
   require selection; status-only never interviews or implements.
3. **Counting:** three complete workflows in A plus two in B trigger the offer
   at the fifth closeout. An individual change, interruption, or failed project
   acceptance does not count. Repeating complete for the same ID adds nothing.
4. **Preference:** declining suppresses the sixth-closeout prompt. No answer
   preserves pending/current mode. Explicit auto continues only after the selected delivery checks;
   explicit change restores checkpoints. Both preserve decision/permission gates.
5. **Knowledge:** GitHub workflows include bounded closeout after all changes merge.
   Reuse that authorization; local optional offers retain consent. Then
   use actual OpenSpec original/archive/evidence paths and the real Wiki entry.
   With no Wiki, create only needed records in the resolved authorized root; never execute snapshots.
6. **Recovery:** corrupt state, stale revisions, denied writes, and broken paths
   never reset counts or become success claims. Preserve recovery context and
   consult actual OpenSpec rather than treating the index as completion evidence.
7. **New requirements on resume:** the user adds coupons to the approved cart.
   Re-enter `$grill-with-docs` for coupon requirements and their impact, preserving
   settled cart decisions. Wait for unresolved answers before updating scope or
   implementing coupons, then continue delivery without another routine approval.
8. **Mode only:** switching checkpoint mode changes the preference without an
   interview or implementation.
9. **Project README:** in either mode, present completed implementation and
   validation for human acceptance. Pending/rejected review does not become
   acceptance through agent review or passing tests. Reuse explicit acceptance
   for the delivered scope. Before human trace, create a required missing README or
   update the existing manual with current usage and an actual annotated file
   tree, preserving unrelated useful content. Verify links and applicable
   commands after archive. For GitHub, verify merge before reporting completion or continuing. Resume an interrupted
   README update without repeating accepted review or archive.

10. **Teaching:** with no registered workflows, introduce the complete route before
    interviewing, then explain each stage's purpose/work/output before acting and
    its actual result/evidence/next step afterward. Persist delivered topic markers
    only after scope-confirmed registration. Resume that workflow across sessions
    without replaying lessons. A second workflow starts brief even if the first
    is unfinished. Expand a requested topic without resetting progress or adding
    approvals; an explicit ongoing preference changes only that workflow's level.
    Mode-only and status-only calls do not consume first use. Legacy history stays
    intact; absent teaching records are not proof of prior lessons.

Automated tests validate teaching defaults/persistence, the helper and installation.
They do not prove explanation quality or a real first-project teaching experience.
They do not establish full
agent orchestration, five real completed projects, or improved Wiki/skill quality.

11. **Pending PR:** local archive and green checks do not complete a GitHub
    change. Preserve Issue/PR/head/evidence, wait for manual merge, reconcile
    feedback and refuse starting another change until actual merge is verified.
12. **Interview:** use a relevant example, options and optional notes; count
    questions per facet across resumes, revisit gaps before implementation and
    preserve explicit preferences separately from inferred concerns.

13. **OpenSpec document check:** after validated artifact creation or revision, invoke audit-sdd-docs before implementation.
    Preserve requirement and checkbox content. Record the audit against its source hashes.
    Reuse unchanged audit results on resume. Status-only and mode-only requests do not launch the audit.
    A requirement conflict blocks dependent implementation, not independent authorized work.
    The audit does not replace tests, human acceptance, or merge evidence.

14. **Local project:** select local once, register with `delivery: "local"`, accept and archive. Resume with no second selection. Verify README links and project acceptance, then complete without GitHub.
