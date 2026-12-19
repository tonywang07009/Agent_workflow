# PR structure and review template

Read this reference when writing a PR. Replace examples with actual changes.
Merge sections into the project's required PR template and keep its existing headings.
Use the project's required output language. These instructions are English.
Scale detail to the actual change.

## Delivered behavior and module purpose

State who can do what, under which condition, and why the change is needed.
Give the few review decisions that determine acceptance.
For staged delivery, state this part's number, purpose, prior PR, and remaining dependencies.

### Reading order

1. Main entry or service: observable behavior.
2. Query or rule: authorization or business decision.
3. Tests: success and refusal evidence.

Explain generated files and which details can be read later.

## Module flow

These names are examples. Replace them with verified functions and relationships.

```mermaid
flowchart TD
  A[Receive request: api.create_item] --> B[Check access and coordinate transaction: services.create_item]
  B --> C[Calculate initial data: domain.initial_data]
  C --> D[Save and record operation: services.create_item]
  E[Read data: api.get_item] --> F[Query permitted scope: selectors.get_item]
```

## Validation

Give the revision, commands, results, and material limits. Include only applicable checks.
Mark unexecuted checks as unverified. Link CI to the evaluated commit.

### Manual checks

State the environment, role or site, synthetic data, and operation entry.
Link a complete example when a module guide already owns it.

- [ ] Success: Perform the main operation with a permitted role; compare the response with a later read.
- [ ] Refusal: Use invalid input or state; verify the error and data that must remain unchanged.
- [ ] Isolation: Where access scope matters, compare permitted and refused visibility.

Record branch SHA, role, input, expected result, actual result, and evidence links.
Adapt these checks to the delivered behavior.

<details>
<summary>Automated checks and material limits</summary>

| Behavior | Test or evidence | Result |
|---|---|---|
| Rule being evaluated | Actual test or run | Passed, failed, or unverified |

Retain limits that affect scope, confidence, or reproduction.

</details>

## Related modules

| Module or owner | Interface, use in this change, or later handoff |
|---|---|
| Actual dependency | Actual responsibility and delivery status |

## Delivery checklist

Keep the project's PR checklist. Separate automated results, human acceptance, and reviewer approval.
Mark an item complete only when evidence supports it.
