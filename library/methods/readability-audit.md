---
id: readability-audit
type: method
title: Readability Audit
disciplines: [interaction-design, user-research]
concepts: [cognitive-fluency]
methods: [usability-testing]
sources: [design-for-cognitive-bias-2020]
works: [design-for-cognitive-bias]
questions:
  - How can we test whether readers understand instructions that look easy?
  - How do we compare two layouts while keeping the information constant?
applies_when:
  - A reader can attempt a task with a checkable answer after giving a first impression of the material.
limitations:
  - Changing the amount of information alongside the layout obscures which change helped.
  - A comprehension check leaves the accuracy of the underlying information open.
review_status: draft
human_reviewed: false
---

<img src="../../assets/logo_symbol.svg" alt="uxcortex" width="100">

# Readability Audit

Separate a reader’s first impression of difficulty from their ability to use the information. Thomas describes the two audit criteria. The following task-based procedure is an editorial adaptation.

Based on [David Dylan Thomas’s *Design for Cognitive Bias*](../works/books/design-for-cognitive-bias.md), [2020 edition](../sources/design-for-cognitive-bias-2020.md#passage-guide), pp. 12–17, figs. 2.1–2.5.

### 01. Purpose and scope

> Does the content discourage people before they start, or fail them once they begin?

Use this for instructions, schedules or help pages. If accuracy is disputed, verify the information separately before testing how it reads.

### 02. Preparation

Choose one task with a checkable answer. Prepare the content in its usual setting, including the headings and reading order people encounter with assistive technology. Choose readers familiar with the task. Use a fresh first encounter for each version.

### 03. Procedure

| Step | What to do | What to record |
| --- | --- | --- |
| Preview | Let the reader orient themselves as usual. Ask what effort they expect before they work through the material (pp. 12–15). | Expected difficulty and cues they mention. |
| Apply | Run a [task without hints](usability-testing.md). Ask the person to use the material to solve the problem (pp. 15–16). | Chosen action, errors, assistance and where they stopped. |
| Compare | Separate expected effort from correctness and confidence. | A record for each reader and version. |
| Revise | Change presentation or wording first, keeping the other stable. Repeat with new readers. | What changed and whether the same obstacle recurred. |

### 04. Results and interpretation

Suppose a traveler expects a timetable to be hard but finds the right train. Test clearer grouping. If the page looks inviting and the traveler selects a weekday departure for Sunday, inspect labels and exceptions. When both judgments are favorable, check a less common trip before generalizing.

### 05. Variations and limits

Thomas’s timetable and app show different amounts of information (figs. 2.1–2.2). To isolate typography, hold content and task fixed. A short preview may itself encourage attention, so use separate sessions to investigate spontaneous engagement. For screen reader users, ask about the initial spoken structure instead of requiring a visual glance.

[See related entries](../README.md#readability-audit)
