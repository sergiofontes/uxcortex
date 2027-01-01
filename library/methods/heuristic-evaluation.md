---
id: heuristic-evaluation
type: method
title: Heuristic Evaluation
sources: [just-enough-research-2013]
questions:
  - What usability problems can reviewers find in a prototype before we recruit users?
  - How should we handle disagreement about the severity of a missing recovery path?
applies_when:
  - Evaluators can inspect the same version independently against a defined task and set of principles.
limitations:
  - An inspection can document a missing exit. Predicting how often people will abandon the task requires further evidence.
  - States the prototype cannot display remain untested.
review_status: draft
human_reviewed: false
works: [just-enough-research]
concepts: [mental-models]
disciplines: [user-research]
---

<img src="../../assets/logo_symbol.svg" alt="uxcortex" width="100">

# Heuristic Evaluation

Inspect an interface against usability principles to identify potential barriers early. Hall credits Jakob Nielsen and Rolf Molich for the method and describes Nielsen’s ten heuristics (pp. 103–104).

Adapted from [Erika Hall’s *Just Enough Research*](../works/books/just-enough-research.md), [2013 edition](../sources/just-enough-research-2013.md#passage-guide), pp. 102–104.

### 01. Purpose and scope

> Where might the interface break a familiar convention or make recovery difficult?

Use an inspection on a sketch, prototype or working flow before testing. A reviewer can demonstrate a missing exit. The consequences for users still need observation.

### 02. Preparation

Choose a version, starting condition and task. Hall suggests two or three evaluators working independently (p. 103). Agree on a scale and how to flag states the prototype cannot demonstrate. The grouping below is an editorial aid.

### 03. Procedure

| Step | What to do | What to record |
| --- | --- | --- |
| Inspect orientation | Check feedback about current state, familiar language and consistency across controls (p. 103). | Screen, action, visible response and conflicting convention. |
| Inspect control | Try leaving, undoing, preventing a mistake and recovering from it. Read the error in context (pp. 103–104). | Trigger, cost, recovery path and lost work. |
| Inspect effort | Check whether options are visible, common actions are efficient and irrelevant content competes with the task (pp. 103–104). | Memory demand, shortcut, distracting element and affected task. |
| Inspect help | Look for instructions where someone might get stuck. Rate each principle independently before comparing findings (pp. 103–104). | Criterion, evidence, rating, disagreement and untested states. |

### 04. Results and interpretation

Consolidate repeat findings by state and consequence. An unexplained error code is visible evidence. A prediction that people will abandon the form remains a hypothesis. Propose a recovery instruction and check it with [usability testing](usability-testing.md).

### 05. Variations and limits

A fast review can catch obvious omissions. An expert may overestimate an unfamiliar feature’s difficulty or miss a problem that only arises in context. Keep conflicting ratings visible and choose an observation that could resolve them (p. 104).

[See related entries](../README.md#heuristic-evaluation)
