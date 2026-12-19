[English](README.md) | [繁體中文](README.zh-TW.md)

# {{Module name}}

## 1. What does this module do?

- {{Describe a supported action.}}
- {{Describe the result for the reader.}}

## 2. Input data structures

| Input | Purpose |
|---|---|
| {{Link to the input definition}} | {{Explain what the caller supplies.}} |

## 3. How does it work?

```mermaid
flowchart LR
    A([1. Read input]) --> B{2. Valid input?}
    B -->|Yes| C([3. Return result])
    B -->|No| D([Report error])
```

1. {{Read the input.}}
2. {{Describe the check and the response to failure.}}
3. {{Describe the expected result.}}

## 4. Output data structures

| Output | Contents |
|---|---|
| {{Link to the output definition}} | {{Explain what the caller receives.}} |
