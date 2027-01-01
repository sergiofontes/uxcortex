---
id: ab-testing
type: method
title: A/B Testing
summary: Randomly assign visitors to different versions of a design and compare how often they complete the same action.
aliases:
  - Split testing
  - Split test
questions:
  - How can we test whether changing a button label leads to more ticket purchases?
  - What should we decide before we start comparing two live versions of a page?
  - If we change the whole page, can we tell which detail made a difference?
applies_when:
  - The team can randomly assign eligible visitors to viable alternatives.
  - Both versions measure the same outcome and traffic is sufficient to detect a meaningful change.
limitations:
  - An observed difference alone cannot explain why people chose to act.
  - Comparing two full redesigns leaves the contribution of individual changes uncertain.
  - More clicks can coincide with fewer completed purchases.
sources: [just-enough-research-2013]
review_status: draft
human_reviewed: false
works: [just-enough-research]
concepts: [research-questions, research-bias]
disciplines: [user-research]
---

<img src="../../assets/logo_symbol.svg" alt="uxcortex" width="100">

# A/B Testing

A split test randomly assigns traffic to competing designs and compares a specified outcome. It helps choose among versions people actually encounter. The team still has to decide which outcome matters.

Adapted from [Erika Hall’s *Just Enough Research*](../works/books/just-enough-research.md), [2013 edition](../sources/just-enough-research-2013.md#passage-guide), pp. 135, 137–142, fig. 9.1.

### 01. Purpose and scope

> Does a variation improve a defined outcome enough to justify changing the current experience?

Use this for a live comparison with sufficient traffic and a measurable action. For an unfamiliar problem or a question about motivation, start with [interviews](user-interviews.md) or observation.

Hall contrasts a landing page with one intended action and navigation that repeat visitors rely on (pp. 140–141). A landing page might vary a button label, image or offer. If the whole page changes, interpret the comparison at the page level. It leaves the individual contribution of each element open.

### 02. Preparation

Check the baseline with [web analytics](web-analytics.md). Identify the eligible audience, control, intended change, smallest useful improvement and available traffic. Consider the risk of disrupting repeat visits (pp. 138–141).

### 03. Procedure

| Step | What to do | What to record |
| --- | --- | --- |
| Specify the comparison | Choose a goal, define each version and verify that both measure the same action (pp. 138–139). | Hypothesis, primary rate, denominator, baseline and target. |
| Plan exposure | Estimate traffic needs and choose dates that cover ordinary patterns. Plan how to handle unusual publicity (pp. 139–140). | Required sample, analysis plan, stopping rule, calendar and known events. |
| Run | Assign eligible traffic randomly. Check exposure and event recording. Watch for disruption to the live experience (pp. 138–141). | Version, exposure count, outcomes, technical faults and traffic shifts. |
| Decide | Compare the observed difference with the target. Retain the control, adopt a variation or leave the question open (pp. 139–142). | Counts, rates, estimated difference, uncertainty, trade-offs and decision. |

### 04. Results and interpretation

Hall’s example aims to move ticket clicks from 5% to 7% (p. 139). That is a target of two percentage points. A lift in clicks could accompany fewer completed purchases. Check both before claiming an improvement in sales.

### 05. Variations and limits

Hall mentions A/B/n and multivariate testing alongside a two-version comparison (p. 138). Testing additional versions or combinations requires a plan for interpreting multiple comparisons.

Hall discusses a 95% confidence threshold and a two-week period as guidance (p. 139). As an editorial precaution, specify a suitable analysis and stopping plan before launch. A threshold alone cannot determine when to stop or guarantee the winner. [Revisit the underlying offer](../tensions/optimization-or-exploration.md) if incremental gains stall (pp. 141–142).

[See related entries](../README.md#ab-testing)
