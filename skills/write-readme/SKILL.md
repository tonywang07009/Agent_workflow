---
name: write-readme
description: Write, localize or inspect first-use project homepages and four-section module READMEs with linked inputs, horizontal Mermaid workflows and linked outputs. Use for README changes or review, including during workflow delivery.
metadata:
  version: "0.2.0"
---

# Write a project or module README

Use the requested directory and operation. Resolve `docs/output.md` and the template paths below
through [project context](../workflow/references/project-context.md#resource-locations).
Apply the README layout and language rules in that contract.
Use this layout for current product READMEs. Preserve historical snapshots, external packages, OpenSpec headings and detailed guides.

## Select the operation

- For an inspection, report findings in chat. Keep files and indexes unchanged.
- For a preview, show the requested sample in chat. Do not create pages.
- For an authorized edit, inspect the existing pages and inbound links first. Preserve unrelated work, useful content and established links.
- Apply [audit-sdd-docs](../audit-sdd-docs/SKILL.md) to the same scope. Use its baseline and preservation checks before edits and its verification afterward.
  When an audit or architecture review already owns the inspection, apply only the rules below. Return findings to that caller.
  Never restart a workflow, audit, architecture review or installation from this skill.

## Choose the pages

Default to English in `README.md` and Traditional Chinese in `README.zh-TW.md`.
Use the module templates in `management/readme/`. Preserve established filenames
and explicit project exceptions.
An existing language suffix alone does not establish the language of a page.

Accept a language name or language tag in the user's request. For example, “add Japanese” adds `README.ja.md`.
Keep the default pair and existing approved translations unless the user explicitly selects a different scope.
For a new locale, use a conventional language tag in `README.<tag>.md`. Use an established equivalent page when available.
Never insert raw user text into a path. Refuse path separators, traversal, invalid tags and filename collisions.
If only a country or an ambiguous language is given, ask which language or script the user wants.
Continue work on the known pages. Never infer a language from location.
Use natural translations, including headings, table descriptions, diagram labels and branch text.
Keep identifiers, commands, units, numerical limits, paths, logic and evidence consistent.
At the top of each page, link all available language versions with relative links and their own language names.
For a single-page edit, report any required companion edits outside scope. Never link a missing page.

## Select the layout

Identify the product root from project records. Use the homepage for its README and language versions.
Use the four sections for other active product READMEs. Preserve independent guide formats and exclusions.
Check the actual entry points, callers, definitions and tests before drafting either layout.
For a preview or inspection, use existing evidence. Never execute a campaign to verify prose.

## Project homepage

Use the language templates in `management/readme/project/`.
Use one H1, language links, and a short explanation of the audience, task and result.
Replace every placeholder and check each link from the destination page. Adapt the example to the current CLI.

1. Show a short horizontal Mermaid overview with numbered steps. Keep optional detail in `<details>`.
2. State setup requirements and working directory. Distinguish a fresh setup from an existing environment.
   Keep required instructions visible. Link to tested setup and troubleshooting guides. Flag missing evidence.
3. Put one reproducible bundled command first. Link its inputs and output definitions.
   Distinguish process success from the reader's actual acceptance check.
4. If an interactive route exists, explain when to use it and what it saves.
5. Link relevant architecture, module, data and testing guides. Separate optional dependencies.
6. End with a copyable prompt about the example, data flow and checks.

Verify the first command and any interactive path separately within the authorized environment.
Record what ran, which output the reader can check and any unverified setup. Keep example counts out of pass criteria.
Do not apply the module heading count to a homepage.

## Four sections

Apply this section only to module pages. Reuse an existing architecture brief when available.
Give the page one H1 and exactly four H2 sections.

1. **Features.** Use short bullets to describe what the reader can do.
2. **Input data structures.** Link each input to its definition or schema. Describe its purpose in a narrow table.
3. **Workflow.** Use a horizontal Mermaid `flowchart LR` and matching numbered steps.
   Show actual decisions, loops and failure paths. Split wide flows into smaller horizontal diagrams under H3 headings.
   Keep essential prerequisites and the expected result beside the steps.
4. **Output data structures.** Link each result to its definition. Explain what the caller receives.

For file or CLI interfaces, link to the actual file format or option definitions. State when a structure is absent.
Separate caller inputs from internal records. Never invent types, outputs or links.
Use real project-relative links. Replace template examples. Keep detailed dictionaries, tests, cleanup and recovery in linked guides.
Do not erase historical material to fit the layout. Report any preservation work outside the authorized scope.

## Review the result

Compare definitions, execution order, decisions and outcomes with the same sources for every locale.
Check links and anchors in both directions. Compare the diagram nodes and edges with the numbered steps.
Inspect rendered diagrams and narrow layouts when available. Report missing checks as `[Needs Verification]`.
For each difference, give the path, section, source, impact and smallest correction. Report blockers separately.
Keep human acceptance distinct from automated checks.
