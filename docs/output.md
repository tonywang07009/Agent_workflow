# Output writing contract

Use this contract for agent instructions, skill instructions, OpenSpec, README,
CLI/chat explanations, reports, tutorials, Issue/PR text, and decision questions.

## Language and authority

Use the selected project's explicit language rules. When the project has no explicit rule, use these defaults.

| Content | Language |
|---|---|
| `agent.md`, `AGENTS.md`, skill instructions, management templates | English |
| OpenSpec, including new progress/handoff text and `discuss/` records | English |
| README | English and Traditional Chinese by default. Add requested languages under [README rules](#readme-layout-and-language-pairs). |
| Chat and decision questions | Use the user’s language |

Keep original user answers as quotations when needed. Keep source text,
identifiers, commands, code, raw logs, JSON, units, and normative schema terms.
Keep historical records in their original form. Add dated corrections.
Apply new rules to active entry files, shared writing rules, and templates now.
Apply them to product documents when those documents are next revised.
Keep archives and original historical sources unchanged.

Assume basic software-engineering knowledge and no familiarity with this change.
Help the reader understand the behavior, reason, impact, and evidence limits.
Requirements and acceptance come from approved OpenSpec; implementation claims
come from the actual diff, source, tests, and raw evidence. Keep existing
PR/Issue templates, diagrams, checklist states, lifecycle gates, and publication
authorization. Ordinary CLI answers need only the structure their question needs.

Source location: docs/output.md. Installed location:
.agents/workflow-kit/docs/output.md. Resolve through workflow project context.
Standalone skill copies need this resource and a valid pointer to it.

## ASD-STE100 and document length

Use ASD-STE100 Issue 9 for English prose. It includes writing rules and a dictionary.
Use approved words with their approved meaning and part of speech.
Use technical nouns and verbs only within the standard's permitted categories.
Keep one name for each project concept. Explain unfamiliar terms at first use.
Use active voice and simple verb forms. Put a required condition before its action.
Give one instruction per sentence and one topic per paragraph. Keep paragraphs within six sentences.
Keep procedural sentences within 20 words and descriptive sentences within 25 words.
Use the standard's word-count rules; a raw whitespace count is only a screening aid.
Keep steps in execution order. State the expected result and applicable recovery action.
For Chinese text, apply the same clarity principles in natural Traditional Chinese.
The English dictionary and word-count rules do not establish Chinese compliance.

Keep OpenSpec headings, SHALL/MUST, WHEN/THEN, requirement IDs, and checklist states.
Keep code and source quotations. Treat these as required syntax or evidence.
Use the official rules and dictionary to assess English conformance.
If that assessment is incomplete, report the gap as `[Needs Verification]`.
Short sentences and a line-count check alone do not prove STE conformance.

Aim for about 250 lines per agent instruction file, skill entry file, or OpenSpec Markdown file.
This is a concision target. Accurate and complete meaning takes precedence.
Remove repeated or stale text first. Link to details needed only for a specific task.
Keep mandatory actions and the conditions for opening references in the entry file.
Keep requirements, exceptions, evidence limits, and acceptance criteria even if more lines are necessary.
Use readable line breaks. Do not pack long lines or split files only to meet the target.

## Automatic repair

For a writing defect established by an approved rule, correct the affected passage without asking again.
Then repeat the affected checks.
Use the official dictionary and the actual sentence context.
Compare the original and revised meaning before applying the correction.
Keep requirements, numerical limits, exceptions, source evidence, and required syntax unchanged.
Keep quotations, identifiers, commands, and historical records intact.
Do not use a blanket word substitution across unrelated instructions.
Record the correction, evidence, checks, and any unverified claims.
Existing human acceptance, candidate activation, and publication rules still apply.

## Draft, inspect, revise

1. Identify the reader, document purpose, and what they must understand or do
   from confirmed context. Ask only about missing information that affects the
   content; reuse settled answers.
2. Choose the applicable format below, retain its template, and draft. For long
   content, lead with the conclusion, reason, and necessary action; follow with
   mechanisms, details, and evidence. Put limitations that change a decision
   beside that decision. Short answers can stay short.
3. Read as a newcomer, repair the concrete problems below, and compare the
   revision with the governing spec, diff, or source. Finish when purpose,
   rationale, applicable actions, and supporting evidence are findable and all
   material conditions, exceptions, and unknowns remain explicit. Report gaps.

The agent performs this process without CLM or an external scoring service.
These instructions alone establish neither model-specific quality nor reader
comprehension. When a substantial rewrite or unfamiliar tone needs a concrete
example, read [Traditional Chinese examples](output-examples.zh-TW.md).

## Decision questions

Apply this contract to chat questions and question-tool titles/options alike.
Before a consequential question, explain its purpose and give one relevant
example. Ask one unresolved decision with 2-3 distinguishable options, an explicit
recommendation with tradeoffs, and optional free-text notes/alternatives. Use
plain language; explain unfamiliar terms before asking the reader to choose.
Use the interview's existing facet/count limits. Save its answer. Reuse
settled answers and existing authorization; a clearer layout is not a new
approval gate. Keep meaningful uncertainty rather than forcing a false choice.

## Meaning and cohesion

- **Terminology:** explain the situation and purpose before introducing an
  unfamiliar term. Keep a stable name for each concept; retain technical names
  where the reader needs them to navigate code or operate the system.
- **Continuity:** build from the previous sentence's subject or result, then add
  new information. Make causal, temporal, and conditional relationships explicit;
  name ambiguous referents. Explain why a topic change matters. Use parallel
  phrasing for parallel ideas and natural repetition of key terms.
- **Rationale:** connect the observed problem or trigger, the actual change, and
  its user/reviewer impact. Name who does what under which conditions. Separate
  observations from suspected causes and expected benefits from measured results.
- **Evidence:** connect each conclusion to accessible evidence and its scope.
  Distinguish tests added, tests run, CI passed, human acceptance, and reviewer
  approval. For failure, explain what remains unproven, its delivery impact, and
  the next action. Label unsupported technical claims [Needs Verification].

## Layered presentation

Use coherent paragraphs with one developed point each. Keep required context
near the claim. Use tables for genuine comparisons or mappings, numbered steps
for ordered actions, and diagrams when they clarify relationships or data flow.
Replace wide tables or paragraph-sized cells with sections. Use descriptive
headings, sparse emphasis, parallel list items, and shallow nesting; avoid
fragmenting connected reasoning into isolated sentences or repeating summaries.

Put long evidence in later sections, supported details blocks, or descriptive
links. In terminals without folding, use a short explanation plus a document
link. Keep paths and commands copyable, label code blocks by language, and inspect
long rendered output in the available interface. Preserve necessary complexity;
shorter text is not automatically easier to understand.

## Format-specific focus

| Output | Reader's immediate need | Supporting content as applicable |
|---|---|---|
| CLI: what a change does | Improved situation and behavior | Reason, key flow, delivered scope |
| CLI: progress/results | Verified result and remaining work | Evidence, limits, actionable next step |
| OpenSpec | Situation, required behavior, acceptance | Boundaries, exceptions, design rationale, unresolved decisions; preserve schema and normative terms |
| README | Purpose, audience, quickest valid entry | Prerequisites, setup/use, success checks, limitations, detailed links |
| Tutorial/documentation | Learning goal or task | Ordered actions, checkable examples, expected results, failures and recovery |
| Issue | Observable problem and impact | Reproduction, expected behavior, acceptance, unconfirmed assumptions |
| PR | Actual behavior change and rationale | Reading entry, flow, dependencies, validation and acceptance status |

Write unadopted Issue alternatives as proposals. Describe the final PR diff;
keep intended outcomes distinct from delivered behavior.

## README layout and language pairs

Use `write-readme` from the active skill catalog. Keep English and Traditional Chinese
by default. Preserve explicit language exceptions and established filenames.
Use one title. For the [project homepage](../management/readme/project/README.md), show first use
and success checks before optional interactions. For [module pages](../management/readme/README.md),
put input definitions before the horizontal workflow and link the results.
Keep necessary setup and limitations beside the relevant steps. Link to supporting material.
Use portable Markdown and descriptive relative links. Give images useful alternative text.
Review all requested pages together during human trace. Compare behavior, commands, limits, sources and rendered layouts.
Separate automated checks from user feedback and acceptance. Repeat affected checks after repairs.
Reuse acceptance for unchanged content. Review meaning changes in the same trace process.

## Delivery check

Before delivery, revise until:

- The opening answers the current question; the reader and purpose are clear.
- Terms, referents, sentence relationships, paragraph focus, and change rationale
  can be followed without guessing or unsupported causal claims.
- Format-specific needs are covered: instructions include success checks,
  specifications retain testable acceptance, and PRs retain their approved layout.
- The reader can grasp the result before looking up details; layout avoids
  excessive emphasis, fragmented paragraphs, and unreadable tables.
- Rewriting preserves meaning, identifiers, commands, quantities, exceptions,
  diagram relationships, checkboxes, and actual verification/acceptance states.

This check supports writing; tests, code review, and human acceptance retain
separate responsibilities. Structural checks and working links do not prove
understanding. Assess effectiveness using real drafts and reader feedback,
including whether readers can explain the purpose, flow, and evidence.

## Sources and limits

[ASD-STE100 Issue 9](https://www.asd-ste100.org/assets/files/ASD-STE100_ISSUE9.pdf)
is the authority for English writing rules and approved vocabulary.
[The official FAQ](https://asd-ste100.org/STE_faq.html) explains terms and assessment limits.
[Markdown typography guide](https://www.markdowntools.com/blog/markdown-text-styling-formatting-complete-guide)
informs layout choices. It does not prove reduced cognitive load or platform support.
Use portable features and verify their rendering in the target interface.


[GMU: Cohesion and Coherence](https://writingcenter.gmu.edu/writing-resources/general-writing-practices/cohesion-and-coherence)
informs continuity, referents, parallel phrasing, and familiar-to-new information.
[AI Hero: Writing for Agents](https://www.aihero.dev/skills-writing-for-agents)
informs concise instructions, explicit pointers, conditional references, and
completion criteria; its reader is the agent. Human-facing language/layout rules
come from user-confirmed requirements and are a separate application.
[Nine article practices](https://notonlyblogger.com/how-to-write-the-perfect-blog-post/)
inform the adapted table, not universal engineering or SEO requirements.
