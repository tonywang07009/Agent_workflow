---
name: grill-with-docs
description: Sharpen a repository-grounded plan or design through a one-question-at-a-time interview and retain conclusion-bearing results.
disable-model-invocation: true
---

# Grill with docs

Read the applicable project rules, mapped specification, and sources supplied by the user.
For an unclear project mapping, use the [project context guide](../workflow/references/project-context.md).

1. Use the [VDPF stages](workflow.md) to select the first open decision.
   Follow the [interview record](references/interview.md) for six facets, question IDs,
   and the limit of ten questions per facet across sessions. Reuse settled answers.
   For research decisions use the [evidence guide](references/literature.md).
2. For an open technical fact, search for the applicable standard, official documentation, or original research with a browser. Check its version, conditions, and supporting passage.
3. If the evidence resolves the decision, state the result and cite the source. Continue to the next open decision.
4. If a choice changes the requirement or its acceptance, give one concrete example. Ask one question and wait for the answer.
5. Return the scope, owner, acceptance conditions, stop conditions, and open issues to the caller. Save decisions in the existing project record for authorized interviews.

A standard can permit a feature that a specific endpoint does not support. Check endpoint documentation or a test for that capability.
Mark a missing technical fact `[Needs Verification]`. If the product response remains open, ask the user to select it.
Use stage names during teaching or on request. Otherwise, give the conclusion briefly.
For an unresolved ownership question, use `improve-codebase-architecture`. For a disputed domain term, use `domain-modeling`.
