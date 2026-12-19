---
name: llm-wiki
description: Curate and query project-local, source-backed knowledge from bounded documents or completed workflow evidence, and collect evidence for later skill assessments.
---

# LLM Wiki

Input: operation (ingest, query, capture, lint), project context, question or
bounded source paths. Output: status, changed pages, verified source/evidence
paths, claim limits and next action.
Respond in the user's language; authored Wiki records use the project's language.

Read applicable AGENTS.md and the selected OpenSpec project's spec/toolbox.
Resolve wiki_root from workflow project_context or an explicit project mapping.
Never infer it from this skill's installation directory. For workflow closeout,
require the accepted local offer or included GitHub closeout authorization; direct Wiki requests authorize only
their specified scope. This is a local skill, not an integration with the
nashsu/llm_wiki desktop application.

## Procedure

1. Read [operations.md](references/operations.md) for the selected operation and
   [knowledge-model.md](references/knowledge-model.md) when creating/updating records.
2. Read the Wiki index if present, then only relevant pages and original sources.
   On first authorized write, create only the index, log and needed source/page
   records; do not prepopulate empty projects or copy entire private conversations.
3. Verify original/archive OpenSpec mappings, source locators, and evidence.
   Preserve raw results. Distinguish fact, inference, unverified claim and human
   confirmation; missing evidence narrows the claim instead of becoming PASS.
4. Apply justified updates to existing pages first, repair verified maintenance
   within scope, and update the index/log. Avoid a write when nothing changed.
5. Log the workflow ID when available, update ID, changed paths and evidence locators. Accumulate the evidence for the workflow completion hook. Return the Wiki result and any missing evidence.

The workflow agent owns automatic assessment after three newly completed workflow IDs. Use its batch ID to link the outcome to the relevant Wiki evidence. Keep isolated evaluation and version-specific activation under skill-evolution.
