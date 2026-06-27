# AGENTS.md

## Goal

This repository contains guidance for creating effective AI skills. A skill should be small, focused, easy to trigger, and structured for progressive loading.

A good skill is not a large prompt library. It is a task-specific operating guide for an agent.

---

## Core Principles

1. **One skill, one job**

   Each skill should solve one clear task.

   Good examples:

   ```text
   write-prd/
   summarize-meeting/
   review-python-tests/
   format-brand-deck/
   ```

   Avoid broad skills such as:

   ```text
   business-helper/
   writing-assistant/
   general-agent/
   ```

2. **The description determines whether the skill is used**

   The `description` in `SKILL.md` is critical. It should clearly state:

   * What the skill does
   * When to use it
   * What phrases or task types should trigger it

3. **Keep `SKILL.md` short**

   `SKILL.md` should act as the entry point, not the full manual.

   It should contain:

   * Skill name and description
   * Purpose
   * High-level workflow
   * Core rules
   * Links to supporting files

4. **Use progressive disclosure**

   Put detailed instructions in supporting files under `references/`.

   The agent should only read extra files when needed.

5. **Write executable rules, not vague advice**

   Avoid generic instructions like:

   ```md
   Be careful and professional.
   ```

   Prefer decision rules:

   ```md
   If required information is missing:
   - Infer it only when strongly implied by the user.
   - Otherwise mark it as an assumption.
   - Ask a question only if proceeding would materially change the result.
   ```

6. **Use scripts only for deterministic work**

   Scripts are useful for:

   * Validation
   * File parsing
   * Data extraction
   * Batch conversion
   * Fixed-format generation
   * Running tests

   Do not use scripts for subjective writing, simple summarization, or style judgment.

---

## Recommended Skill Structure

Use this structure for most skills:

```text
skill-name/
  SKILL.md
  references/
    workflow.md
    output-format.md
    edge-cases.md
    examples.md
  scripts/
    validate.py
  assets/
    template.md
```

For simple skills:

```text
skill-name/
  SKILL.md
  references/
    examples.md
```

For file-processing skills:

```text
skill-name/
  SKILL.md
  references/
    workflow.md
    file-handling.md
    output-format.md
  scripts/
    inspect_file.py
    validate_output.py
  assets/
    sample-output.xlsx
```

For writing skills:

```text
skill-name/
  SKILL.md
  references/
    workflow.md
    style-guide.md
    examples.md
```

For coding skills:

```text
skill-name/
  SKILL.md
  references/
    workflow.md
    conventions.md
    testing.md
  scripts/
    lint_or_validate.py
```

---

## `SKILL.md` Template

```md
---
name: skill-name
description: Performs a specific task. Use when the user asks for trigger phrase A, trigger phrase B, trigger phrase C, or related task D.
---

# Skill Name

## Purpose

One sentence describing the job of this skill.

## Workflow

1. Determine the user’s task type.
2. Follow `references/workflow.md`.
3. Apply `references/output-format.md`.
4. Handle ambiguity using `references/edge-cases.md`.
5. Use scripts only when deterministic validation or transformation is needed.

## Core Rules

- Do not invent missing facts.
- Preserve user-provided terminology.
- State assumptions clearly.
- Keep the output in the required format.
- Do not ask for clarification unless the missing information materially changes the result.

## Supporting Files

- `references/workflow.md`: Main process.
- `references/output-format.md`: Required output structure and formatting rules.
- `references/edge-cases.md`: Ambiguity, missing information, and exception handling.
- `references/examples.md`: Representative examples.
- `scripts/`: Deterministic helpers.
- `assets/`: Templates and static resources.
```

---

## Writing a Strong `description`

Bad:

```yaml
description: Helps with documents.
```

Better:

```yaml
description: Creates and revises product requirement documents, PRDs, feature specs, acceptance criteria, user stories, and engineering handoff documents. Use when the user asks for a PRD, product spec, feature requirements, implementation-ready plan, or acceptance criteria.
```

Rules for descriptions:

* Be specific.
* Include real user trigger phrases.
* Mention both creation and revision if both are supported.
* Avoid broad, generic wording.
* Narrow the description if the skill triggers too often.
* Add trigger phrases if the skill does not trigger when it should.

---

## Reference File Guidance

### `references/workflow.md`

Use this for the main task process.

It should answer:

* What should the agent do first?
* What branches exist?
* What should happen before final output?
* When should the agent read other files?

### `references/output-format.md`

Use this for output requirements.

Include:

* Required sections
* Heading structure
* Tables or schemas
* Formatting rules
* Language or tone constraints

### `references/edge-cases.md`

Use this for ambiguity and exceptions.

Include rules for:

* Missing information
* Conflicting user instructions
* Unsupported inputs
* When to infer
* When to ask a question
* When to state assumptions

### `references/examples.md`

Use 3–5 high-quality examples.

Each example should include:

```md
## Example: Short name

User:
> Example user request

Expected behavior:
- Rule 1
- Rule 2
- Rule 3

Good output:
...
```

Do not build a large example library. Examples should calibrate behavior, not cover every possible case.

---

## Script Guidance

Use `scripts/` only when code improves consistency.

Good script use cases:

```text
validate.py
extract_fields.py
convert_doc.py
inspect_file.py
run_tests.py
```

Avoid scripts for:

```text
style judgment
subjective rewriting
simple summaries
basic formatting advice
ordinary reasoning
```

Scripts should be:

* Small
* Deterministic
* Easy to run
* Documented
* Independent of unnecessary dependencies

If a script needs dependencies, document them clearly.

---

## Asset Guidance

Use `assets/` for static resources such as:

```text
template.md
template.docx
sample-output.xlsx
brand-guidelines.pdf
schema.json
```

Do not store long instructions in `assets/`. Put instructions in `references/`.

---

## Testing a Skill

Test every skill with four request types:

1. **Should trigger**

   ```text
   Create a PRD for a user invitation feature.
   ```

2. **Should not trigger**

   ```text
   Summarize this sales email.
   ```

3. **Boundary case**

   ```text
   Turn this idea into a technical plan.
   ```

4. **Revision case**

   ```text
   Improve this PRD for engineering handoff.
   ```

If the skill does not trigger when it should, improve `description`.

If the skill triggers too often, narrow `description`.

If the output is inconsistent, improve `workflow.md`, `output-format.md`, or `edge-cases.md`.

---

## Common Mistakes

Avoid these patterns:

* Creating one broad skill for many unrelated tasks
* Writing a vague `description`
* Making `SKILL.md` too long
* Splitting files into too many tiny documents
* Writing principles instead of decision rules
* Adding scripts where instructions are enough
* Adding too many examples
* Creating deep chains of references between files
* Duplicating the same rule in multiple places
* Forgetting to test trigger behavior

---

## Final Checklist

Before finalizing a skill, verify:

* The skill has one clear job.
* `description` includes realistic trigger phrases.
* `SKILL.md` is short and acts as an entry point.
* Detailed rules are placed in `references/`.
* Scripts are used only for deterministic work.
* Examples are few and representative.
* Edge cases are handled with clear decision rules.
* The skill has been tested for both triggering and non-triggering cases.

---

## Summary

A strong skill follows this pattern:

```text
one clear task
+ strong description
+ short SKILL.md
+ focused reference files
+ scripts only when needed
+ tested trigger behavior
```

The best skill is not the longest one. It is the one the agent selects correctly, reads quickly, and executes consistently.
