# Change documents

Use ASD-STE100 Issue 9 for English instructions and change documents. See the kit writing guide in the installed resources.
Use the schema headings. Within each document, put a mechanism before the mechanisms that depend on it.

| Document | Writing rule |
|---|---|
| Specs | Define a term in the first requirement that uses it. Use the same term for each later use. Give the condition and the observable result. |
| Design | Start the design content with one Mermaid flowchart. Use section names for nodes. Label each arrow with the data or condition that the next mechanism needs. |
| Tasks | Group implementation and verification by mechanism. Verify the result before a task uses it. |
| Introduction | Write the change summary last. Explain the purpose of each of the three documents for this change. Give their reading order and the reason for it. Link to the actual files. |

For a simple change, describe the cause and its effect in the existing section.
If several requirements use the same model, give the shared rules once in a System Model section.

For example, a download can receive 800 bytes and write only 780 bytes.
Define progress as the number of bytes written if the specification requires that rule.
Verify progress before testing recovery at byte position 780.

```mermaid
flowchart LR
    progress["Download progress"] -->|"Number of bytes written"| recovery["Download recovery"]
```

## Architecture checks

| Stage | Check |
|---|---|
| Explore and propose | Identify the existing owner and the difficulty that requires a change. Reuse the owner if it meets the requirement. |
| Specs | Use the domain glossary. Specify normal behavior, refusal, and applicable limits. |
| Design | Identify the owner, interface, order, error response, and side effects. Explain which responsibility moves and why. |
| Tasks | Connect each acceptance condition to a check through the production interface. Keep an approved test-only stopping point. |
| Apply | Compare the implementation with the interface and design. For behavior changes, use TDD. If the evidence changes a requirement, revise the affected document first. |
| Review | Under Spec, check the scenarios and interfaces. Under Standards, check ownership, locality, and unnecessary indirection. Identify design judgments. |

Use `codebase-design` for an interface decision. A proposed adapter needs actual variation.
Use `improve-codebase-architecture` for a requested architecture review.
Keep resolved domain terms in the project glossary. Follow existing architecture decision records.
Offer a new architecture decision record for a surprising decision that is difficult to reverse and has a real trade-off.
Keep project tool settings in the mapped toolbox. Use project configuration to reference a rule when necessary.

For a performance claim, specify the metric, baseline, workload, environment, warm-up, repeat count, and acceptance threshold.
Keep the raw results. Give the aggregation method and spread.
For a token comparison, use comparable tasks, revisions, models, tokenizers, and cache conditions. Measure actual usage when available.
