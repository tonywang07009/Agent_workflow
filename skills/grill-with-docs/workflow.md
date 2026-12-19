# VDPF interview stages

Use Variation–Dependency–Problem Formulation (VDPF) to find the first decision that lacks evidence.
Use the applicable stages in this order. One source or answer can satisfy several stages.
Return to an earlier stage when new evidence changes its result.

| Stage | Sufficient information |
|---|---|
| Baseline | Current behavior and the reason for change. |
| Parameter identification | Relevant inputs, states, values, and units. |
| Variation | The condition that changes and the conditions that stay fixed. |
| Dependency | The effect, its cause, and the conditions that connect them. |
| Feasibility | Evidence that the target system can give the required result under these conditions. |
| Trade-off | Benefits and costs that can change the choice. |
| Problem discovery | An observable problem and the conditions that cause it. |
| Problem formulation | The required result, available choices, and limits. |
| Model revision | The affected parts of the model and the reason for each revision. |
| Validation | An observable check that can confirm or reject the result. |

For example, an agreed progress rule can resolve both dependency and validation.
If the user gives only a byte position, check whether the spec gives the general rule.
If several rules still fit, ask which rule applies to other partial writes.

## Architecture-aware OpenSpec

Use these checks from specification writing through implementation and review.
Read `codebase-design` for module, interface, depth, seam, adapter, leverage,
and locality. Read the applicable domain glossary and ADRs; use
`domain-modeling` when terms or relationships need resolution. Scale the work
to the change: an existing adequate design needs only a reuse decision.

| Stage / artifact | Required result when relevant |
|---|---|
| Explore / proposal | Scope the affected behavior before scanning. Identify concrete friction and the existing owner. Apply the deletion test: complexity that disappears indicates a pass-through; complexity redistributed to callers indicates useful depth. Reuse the owner when it suffices. |
| Specs | Use canonical domain terms. State observable behavior, invariants, normal/refusal cases, and applicable edge cases. Keep implementation choices in design. |
| Design | Identify the owning module and its interface, including caller obligations, ordering, errors, and side effects. Explain seam placement, hidden complexity, and expected locality/leverage. For a proposed deepening, show a concise before/after and why deletion or reuse alone is insufficient. Do not invent an adapter merely to justify a seam; one adapter is hypothetical, two actual adapters establish real variation. |
| Tasks | Link acceptance scenarios to runnable checks through the same interface used by production callers. Order implementation by dependencies and preserve explicitly authorized RED-only stopping points. |
| Apply | After reading the CLI-resolved context files, check terminology, ownership, interface obligations, and the production/test entry against design. Use TDD for behavior changes. If evidence invalidates the design or acceptance, return to the affected artifacts before implementing the changed behavior. |
| Review | Under Spec, compare implementation and tests with the approved scenarios and interface decisions. Under Standards, assess ownership, locality, and unnecessary indirection against applicable guidance; label design heuristics as judgments. Keep the two axes separate. |

Use `improve-codebase-architecture` principles for scoped friction analysis.
Its full scan, temporary HTML report, candidate selection, and grilling loop
remain an explicit architecture-exploration route; ordinary OpenSpec work does
not automatically invoke that route or parallel interface-design agents.
Honor existing ADRs; identify evidence before proposing to revisit a decision.

Keep document authority distinct:

- `CONTEXT.md` (or the project's mapped glossary) holds resolved domain terms
  and relationships, without implementation details.
- OpenSpec specs hold behavioral requirements; `design.md` holds this change's
  design decisions; tasks link acceptance to implementation and evidence.
- Offer an ADR only for a hard-to-reverse, surprising decision with a real
  trade-off. Reuse existing records and follow project file-creation policy.

When integrating this workflow into a project's OpenSpec configuration, use
its existing `context` and per-artifact `rules` to reference these skills and
project records. Preserve schema templates and CLI-resolved artifact paths;
do not copy entire skills into configuration or every artifact. The propose,
apply, and review entrypoints read this section so the checks also apply when
invoked directly. Configuration changes require that project to be in scope.

Example: for a resource-admission change, specs define insufficient resources
and no send on refusal; design assigns admission to the existing owning module;
tasks exercise insufficient, exact, and excess capacity through the production
interface; apply and review verify refusal has no send side effect. This is an
acceptance example, not evidence that a particular implementation passes.
