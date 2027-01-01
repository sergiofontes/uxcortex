---
id: pattern-name
type: pattern
title: Pattern name
# summary: ""
# aliases: []
questions: []
applies_when: []
limitations: []
review_status: draft
human_reviewed: false
# concepts: []
# disciplines: []
# sources: []
# related_tensions: []
---

<img src="../../assets/logo_symbol.svg" alt="uxcortex" width="100">

# Pattern name

<!--
Ask about a recurring problem from the reader's perspective. Describe
when the response helps and when it could add effort or cause harm.

Use this template for a recurring design response or antipattern.
Copy it to library/patterns/<id>.md. Replace pattern-name with a unique
English ID in kebab-case. Match the title to the main heading.

Use IDs for relationships and plain text for discovery fields.
Use sources for bibliographic records. Link to concrete examples in the
text and cite the evidence behind any claims about outcomes.
Replace the prompts and remove these comments before human review.
-->

Describe the recurring problem and the response people encounter. Explain what they should be able to accomplish and what makes this pattern recognizable.

### 01. Conditions of use

> What needs to be true for this pattern to help someone complete the task?

Identify the audience, frequency of use, cost of mistakes, and information available at the moment of action. Describe a situation where another approach would be preferable.

### 02. Behavior and states

Walk through the interaction from the first cue to the outcome. Adapt the rows to the states the pattern supports.

| Situation | What the person can do | How the product responds |
| --- | --- | --- |
| Before the action | How can someone discover the action and anticipate its consequences? | Describe the label, available options, and initial state. |
| While it runs | Can the person pause, cancel, or continue elsewhere? | Explain what changes and how progress is communicated. |
| On completion | How can someone verify or undo the result? | Describe confirmation and the next available action. |
| On failure | How can the person correct the problem or retry? | Explain what is preserved and how recovery works. |

### 03. Risks and alternatives

What could someone misunderstand or lose? Explain when the pattern becomes harmful and who is most affected. Compare an alternative that addresses the same need and describe its costs.

<!-- For inline validation, compare a warning shown during typing with one shown after the person finishes the field. Consider when the input can be judged reliably. -->

### 04. Accessibility and implementation

Describe the semantics, labels, focus behavior, and feedback the interaction needs. Explain how people can complete the task using a keyboard or assistive technology. Which cues remain available without color, sound, or motion?

### 05. Verification

1. **Complete the task.** Define the starting conditions and the observable signs of success.
2. **Exercise an exception.** Trigger an error or interruption. Check what the person can understand, recover, and undo.
3. **Vary the conditions.** Repeat with a different input method or access need. Record the barriers you observe and what remains untested.

<!-- Replace this comment with the link below. Use the entry’s stable ID after #.
`[See related entries](../README.md#pattern-name)`
-->
