# Local knowledge and skill assessment

The workflow ID identifies one completed development scope. Two independent workflows in one repository have two IDs. Reuse existing consent for Wiki curation. Collect bounded evidence during development and link it from the Wiki log or completion record. A Wiki edit does not start an assessment.

## Completion hook

1. Check the output of the state helper after every successful `complete` and on resume. It queues each newly completed ID once. Existing completed history is preserved. A wiki edit, change archive or retried completion adds no ID.
2. When `evolution_due` contains three IDs, the workflow agent invokes the bundled skill-evolution in assess mode automatically. Use those exact IDs and their completion evidence. Include available authorized Wiki evidence. The three IDs in queue order identify one batch. No GitHub account or external background service is required.
3. Retain one assessment record for that batch. Include the IDs, evidence locators, result, limits and any candidate link. Insufficient evidence is a valid result. If work stops, keep the batch pending. On resume reuse an existing matching result before running another evaluation.
4. After recording the result, send the state helper an `assessed` transaction with the latest `expected_revision`, the exact list in `workflow_ids` and the result file paths in `evidence`. A failed write keeps the batch pending. Process any next due batch. Never mark an evaluation complete from the count alone.

The five-workflow checkpoint-mode offer has its own trigger. Preserve existing Wiki consent states and optional closeout offers. Curation can finish before a batch is due. A candidate remains isolated until version-specific evaluation and user approval.
