# Local user state

## Location and permissions

Default: Python `Path.home() / '.workflow' / 'state.json'`, typically
`C:\Users\<user>\.workflow\state.json` on Windows or `~/.workflow/state.json`
on macOS/Linux. This is this skill's index, not built-in Codex memory. All copies
share it for the same OS user, independent of repository, conversation, and
CODEX_HOME. There is no cross-device sync. Store references and preferences,
not credentials, full conversations, or raw test output.

Installation copies skills and resources; it never creates personal state. Read first:
missing state returns an empty index without writing. Register only after scope
is established. If home writes need sandbox permission, use the host approval
mechanism and identify the exact path. While unavailable, proceed with otherwise
authorized project work, but disclose that cross-session progress/counts were
not saved. Do not silently relocate state into the repo or bypass permissions.

## Helper interface

Use an available Python 3 executable. Resolve `<skill>` to this installed skill
and `<tmp>` to an allowed temporary directory:

```text
python "<skill>/scripts/state.py"
python "<skill>/scripts/state.py" --request "<tmp>/workflow-request.json"
```

Write requests as UTF-8 JSON files, avoiding shell interpolation of user text.
Before each mutation, read current state and use its `expected_revision`.
The helper uses an exclusive lock and atomic replacement. On revision conflict,
reread and reconcile instead of overwriting from a stale snapshot. Never remove
another writer's lock without establishing that it is abandoned. Preserve corrupt
or unsupported state for recovery; do not reset counts. `--state` is for isolated
tests or explicit migration, not routine per-project storage.

Read output includes revision, mode, switch_offer, workflows, derived
completed_count, and switch_due. Each completed workflow ID contributes one. Registration requires an explicit [project delivery selection](project-context.md#delivery-selection).
A checkpoint cannot switch delivery. Legacy records without delivery retain local behavior; checkpoint
omissions preserve existing delivery and each change's GitHub mapping.
Use the helper for mutations; never manually increment the count or edit state.

## Register and checkpoint

Confirm scope and resolve the real OpenSpec root. Replace example paths with
absolute local paths. Planned change paths may not exist yet; verify them against
the CLI after creation. Project and OpenSpec roots must already exist.

```json
{
  "action": "register",
  "expected_revision": 0,
  "record": {
    "goal": "Deliver the shop",
    "delivery": "github",
    "repo_root": "/absolute/shop",
    "openspec_root": "/absolute/shop/openspec",
    "current_change": "login",
    "next_step": "Complete login specifications",
    "changes": [
      {
        "id": "login",
        "original_path": "/absolute/shop/openspec/changes/login",
        "archive_path": null,
        "stage": "spec",
        "depends_on": [],
        "evidence": []
      },
      {
        "id": "cart",
        "original_path": "/absolute/shop/openspec/changes/cart",
        "archive_path": null,
        "stage": "planned",
        "depends_on": ["login"],
        "evidence": []
      }
    ]
  }
}
```

Keep the returned UUID id for every resume. Do not register again on a new turn.
The helper rejects a change path already assigned to another workflow.

Newly configured projects also include project_context in record:

```json
{
  "project_context": {
    "spec_path": "/absolute/shop/openspec/projects/shop-v1/spec.md",
    "toolbox_path": "/absolute/shop/openspec/projects/shop-v1/toolbox.md",
    "wiki_root": "/absolute/shop/wiki"
  }
}
```

The spec/toolbox files must exist; the Wiki root is created only for authorized
curation. This optional extension preserves existing version-1 history. A
checkpoint omitting project_context preserves its previous mapping. Resolve old
records before tool selection; never reset counts to add these fields.

`checkpoint` takes the same full record, existing id, and latest revision.
Stages: planned, spec, apply, review, prepared, awaiting_merge, merged; archived
is the final stage for a selected local or legacy contract. Update only verified fields;
preserve all scoped changes unless the user explicitly changes scope.
current_change names the current or next change; next_step is a concrete action.
Checkpoint before pausing and at useful progress/interruption points.

Resolve paths from CLI/project evidence, not an assumed repo/openspec layout.
Preserve original_path after archive and record the actual archive_path. Evidence
references must point to files still reachable after archive, including tasks,
review, and validation records. Task counts are read live for summaries, not
cached in this index.

For a moved repo, identify the same workflow ID and checkpoint corrected active
paths rather than creating a duplicate. Completed records retain historical
locations. For later knowledge work, verify a user-provided path mapping and
document it in the output; do not fabricate historical paths.

## Teaching progress

Each newly registered workflow receives `teaching` automatically: `level: "full"`
when the local index has no workflows, otherwise `level: "brief"`, plus an empty
`explained` list. Active and completed records both establish prior use. A mode-only
request does not consume first use. Never register early just to save teaching.
Before registration, use the current conversation to avoid repeated introduction;
copy already-delivered explanations into the record once scope is confirmed.
If interrupted before registration, persistent teaching progress is unavailable;
use available conversation context and disclose that limit instead of claiming
the opening lesson was saved.

Optional `teaching` in register/checkpoint records:

```json
{
  "teaching": {
    "level": "full",
    "explained": ["overview", "project:interview:before", "project:interview:after",
                  "change:login:specification:before"]
  }
}
```

Use `overview`, `project:<stage>:before/after`, or
`change:<actual-change-id>:<stage>:before/after` as individual topic keys (choose
one suffix, not the literal slash). Project stages: interview, setup, closeout;
change stages: design, specification, implementation, review, human-acceptance,
sync, archive, readme, pr, merge. Include knowledge explanations in project closeout; an
optional offer need not be accepted to finish its explanation. These are teaching
topics, independent of the helper's implementation stage enum.

Checkpoint the full accumulated list after delivering explanations at useful
boundaries. An omitted teaching object preserves prior progress and level;
explicit updates must preserve earlier markers. Apply an explicit ongoing teaching
preference to this workflow only; temporary requests for detail leave its level
unchanged. Save the final closeout explanation before `complete`, because completed
records cannot be checkpointed. Teaching does not modify mode, offers, or counts.

Version-1 records without teaching remain readable and default to brief when
checkpointed. Do not infer their first-use order or invent past topic markers.
Explain this missing-history limitation if relevant; honor an explicit request for
full teaching for the active workflow. Never reset history to activate first use.

## Completion and preferences

Every request also requires the latest expected_revision:

| Action and fields | Use |
|---|---|
| `complete`, `id`, `evidence: [absolute file paths]` | After verified manual merge for every GitHub change, project acceptance and required closeout; local contracts require archive. Checks existence/structure only, not evidence semantics. Completed records cannot be checkpointed. |
| `offer-mode` | When switch_due is true at closeout; saves pending before asking. Threshold: scripts/state.py SWITCH_AFTER = 5. |
| `answer-mode`, `accept: true/false` | Explicit answer to a pending offer. False preserves mode and suppresses future unsolicited offers. No answer means no request. |
| `set-mode`, `mode: "auto"/"change"` | Explicit user mode request, even before five completions. Settles preference without a later threshold prompt. |
| `knowledge`, `id`, `status: "pending"` | Before included closeout after all GitHub changes merge, or a local optional offer after completion. |
| `knowledge`, `id`, `status: "accepted"/"declined"` | Existing explicit closeout authorization for a new workflow, or an explicit answer to a legacy offer; never infer consent from silence. |
| `knowledge`, `id`, `status: "done"` | After accepted curation actually finishes. Does not affect delivery count. |

Example completion request, after checkpointing merged changes and completing required closeout:

```json
{
  "action": "complete",
  "expected_revision": 7,
  "id": "the-returned-workflow-uuid",
  "evidence": ["/absolute/shop/verification/project-acceptance.md"]
}
```

For a new GitHub workflow, included knowledge closeout can transition pending
-> accepted -> done after all changes are merged, before complete. Record the
already-approved scope rather than asking a duplicate routine question. Missing
closeout blocks complete. Legacy optional knowledge transitions remain available
after completion and do not rewrite historical consent or counts.

## GitHub fields and completion

Per-change github data uses actual observed URLs and full Git SHAs:

```json
{
  "stage": "awaiting_merge",
  "github": {
    "issue_url": "https://github.com/example/shop/issues/1",
    "pr_url": "https://github.com/example/shop/pull/3",
    "head_sha": "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa",
    "accepted_head_sha": "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa"
  }
}
```

These are fixture values, not evidence. apply/review/prepared stages require an
Issue; awaiting_merge also requires PR/head/accepted-head. prepared,
awaiting_merge and merged require existing archive and evidence paths. To mark
merged, add merge_sha and an absolute merge_evidence file containing the actual
GitHub observation (repository, intended base, PR state, accepted head, required
checks, merge SHA/date and Issue disposition). Merge receipts are post-merge local
records, not content retroactively inserted into the already-merged PR.

The helper validates structure, same-repository Issue/PR identity, full SHA form,
head/accepted-head equality, reachable evidence and serial scope. It does not
contact GitHub or judge receipt truth; the agent must inspect those facts.
Only one change may be beyond planned without being merged, and dependencies
must already be merged. Do not relabel local archives as merged or change the
delivery contract just to bypass a missing capability. Preserve completed local
history and migrate an active contract only on an explicit user decision.

## Evolution closeout hook

After `complete`, inspect `evolution_due`. On resume check the same field in read-only output. It holds the oldest unassessed group of three newly completed workflow IDs, or an empty list. Wiki updates keep evidence for these IDs. Read knowledge.md to run and acknowledge the assessment before starting the next group.
