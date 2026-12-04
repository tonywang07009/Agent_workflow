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
