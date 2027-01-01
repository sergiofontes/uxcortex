---
id: task-analysis
type: method
title: Task Analysis
sources: [just-enough-research-2013]
questions:
  - Where does a buyer need information from another person before continuing checkout?
  - Which steps must survive a pause or a change of device?
applies_when:
  - A real episode can reveal decisions and dependencies beyond the screens in a proposed flow.
limitations:
  - One successful path may hide branches or interruptions.
  - For handoffs between staff roles, examine the operational workflow as well.
review_status: draft
human_reviewed: false
works: [just-enough-research]
concepts: [mental-models]
disciplines: [user-research]
---

<img src="../../assets/logo_symbol.svg" alt="uxcortex" width="100">

# Task Analysis

Break a goal into the actions and decisions required to reach it. Look on both sides of the interface for steps that change the information or tools someone needs.

Adapted from [Erika Hall’s *Just Enough Research*](../works/books/just-enough-research.md), [2013 edition](../sources/just-enough-research-2013.md#passage-guide), pp. 130–132, fig. 8.5.

### 01. Purpose and scope

> What must be true at each step for someone to finish the real task?

Use this to move an activity online, change devices or diagnose a complex flow. For the movement of work between organizational roles, see [workflow mapping](workflow-mapping.md).

### 02. Preparation

Choose a concrete goal and gather episodes from [interviews](user-interviews.md) or [contextual inquiry](contextual-inquiry.md). Define the initial state and the event that starts the activity (pp. 130–131).

### 03. Procedure

| Step | What to do | What to record |
| --- | --- | --- |
| Reconstruct | List each observed or reported step, including decisions and physical actions outside the product (pp. 130–131). | Source, actor, starting state, trigger, step and result. |
| Decompose | Expand complex steps. Identify required information, tools, other people and possible interruptions (p. 131). | Subtask, dependency, decision, interruption and resumption point. |
| Connect | Draw paths in order. Account for different routes and show what happens after the transaction (pp. 131–132). | Sequence, branches, alternative routes and actual end state. |
| Inspect support | Locate places where a person needs content or functionality to proceed (p. 131). | Missing input, proposed support and way to verify it. |

### 04. Results and interpretation

In Hall’s ticket diagram, the buyer checks numbers with friends before paying and distributes tickets afterward (fig. 8.5). A proposed design check is to pause at quantity selection and resume after a reply. Verify whether the person can recover the chosen event and date.

### 05. Variations and limits

A linear list can capture a single episode. A branching diagram makes dependencies easier to discuss. If the model represents only the intended interface path, compare it with a second real episode before using it as a requirement.

[See related entries](../README.md#task-analysis)
