---
id: rare-barriers
type: insight
title: A Rare Failure Can Expose a Missing Test Condition
questions:
  - Should we investigate an accessibility barrier if only one participant encountered it?
  - Which participants belong in the denominator when only some used a keyboard?
applies_when:
  - An important task failed for someone who used a route few other participants tried.
limitations:
  - A single failure cannot establish prevalence or identify the precise cause.
  - A temporary service outage could affect several input methods. Check the service state before blaming the interaction.
review_status: draft
human_reviewed: false
concepts: [research-bias, research-questions]
works: [just-enough-research]
sources: [just-enough-research-2013]
---

<img src="../../assets/logo_symbol.svg" alt="uxcortex" width="100">

# A Rare Failure Can Expose a Missing Test Condition

A failure observed once may be the only evidence about a specific way of using a product. Check who actually encountered the condition before using overall frequency to set priority.

### 01. Origin and context

This is an editorial interpretation of [Erika Hall’s *Just Enough Research*](../works/books/just-enough-research.md), [2013 edition](../sources/just-enough-research-2013.md). Hall discusses sampling and tool experience (pp. 28, 43), then combines severity, frequency and task importance to rank problems (pp. 113–114). The example below extends that guidance to access needs.

### 02. Evidence and reasoning

Suppose one of eight participants uses a keyboard alone and cannot pay. The issue affected one person in the round. Only one person tried that route, leaving its reliability uncertain.

| Evidence | Interpretation | What remains uncertain |
| --- | --- | --- |
| Hall recommends recruiting for relevant experience and tools (pp. 41–44). | A missing condition can hide a barrier. | Equipment alone tells us little about how it was used. |
| Her priority scheme weighs blocking failures and core tasks (pp. 108, 113–114). | A blocked payment warrants direct investigation. | One session cannot establish a population rate or the precise cause. |

### 03. Design implications

1. **Identify the condition.** Record the input method, task, interface version and point where progress stopped.
2. **Reproduce the failure.** Try the same route and inspect focus order, visible state and keyboard operation.
3. **Check the revision.** Repeat the task with people who use that route. Check neighboring steps for regressions.

### 04. Exceptions and counterpoints

A temporary outage could produce the same failure across all input methods. Check service state before attributing it to a specific interaction. Report the original observation even if it cannot be reproduced.

### 05. Review question

> Does the obstacle follow the access condition, the task or a transient fault?

Repeat the [usability test](../methods/usability-testing.md) under comparable conditions. Record affected counts alongside the number who attempted each route. Change the explanation if the barrier follows a different condition.

[See related entries](../README.md#rare-barriers)
