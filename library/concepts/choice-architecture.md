---
id: choice-architecture
type: concept
title: Choice Architecture
disciplines: [interaction-design]
sources: [design-for-cognitive-bias-2020]
questions:
  - Could the order of options make one appear more authoritative?
  - How can we tell whether people realize they can skip an email field?
applies_when:
  - Grouping, prominence or the effort required to decline could steer people toward a choice.
limitations:
  - A screenshot can show the arrangement of options. Its effect on someone’s interpretation needs a separate check.
  - A familiar cue can carry different meanings across settings.
review_status: draft
human_reviewed: false
---

<img src="../../assets/logo_symbol.svg" alt="uxcortex" width="100">

# Choice Architecture

Choice architecture is the arrangement of options and cues around a decision. A designer can influence what someone considers by changing order, prominence, effort or timing while keeping the available options fixed.

### 01. Guiding question

> Whose purpose does the easiest action serve?

### 02. How it works

A first position may suggest authority. A familiar visual grouping may suggest obligation. These inferences depend on the [mental model](mental-models.md) a person brings to the task. A cue that genuinely predicts importance in one setting can mislead in the next.

### 03. Perspectives and evidence

In [*Design for Cognitive Bias*](../works/books/design-for-cognitive-bias.md), [David Dylan Thomas](../authors/david-dylan-thomas.md) credits Richard Thaler and Cass Sunstein’s *Nudge* and illustrates the idea with a grocer deciding which fruit goes on top (p. 8). He compares historical review layouts that emphasize recency, helpfulness or opposing views (pp. 24–25). Those screenshots document alternatives. They leave the reader’s interpretation to be tested.

### 04. Examples and counterexamples

In Thomas’s example an optional email field sits between two familiar requirements (p. 87, fig. 4.6). Grouping would help if all three really were prerequisites. When an email serves a separate marketing purpose, the same grouping can invite accidental disclosure. Compare a [review before commitment](../patterns/review-before-commitment.md) for choices that need a moment of reflection.

### 05. Design and implementation

1. **Name the choice.** List what the person must do and what they may decline.
2. **Inspect each route.** Check grouping, reading order and labels. Try proceeding without optional information.
3. **Test both intentions.** Ask different people to complete the task with or without the optional service. Record predicted consequences and successful refusals as well as acceptances.

[See related entries](../README.md#choice-architecture)
