---
id: metric-interpretation
type: insight
title: The Same Metric Can Reward Opposite Experiences
questions:
  - How can I tell whether more pageviews mean visitors are getting lost?
  - Could a higher click rate reward a misleading headline?
  - What should we observe alongside analytics to tell whether people reached their goal?
applies_when:
  - The same recorded behavior could indicate either interest or difficulty.
  - The team has an incentive to increase a count that stands in for a user outcome.
limitations:
  - A verified count may suffice when the question is simply how often an event occurred.
  - Page depth alone cannot establish what a visitor came to do.
review_status: draft
human_reviewed: false
concepts: [research-questions]
works: [just-enough-research, design-for-cognitive-bias]
sources: [just-enough-research-2013, design-for-cognitive-bias-2020]
---

<img src="../../assets/logo_symbol.svg" alt="uxcortex" width="100">

# The Same Metric Can Reward Opposite Experiences

A metric can rise when a design helps people explore and when it makes an answer harder to find. Decide which behavior would distinguish the two before treating the increase as success.

### 01. Origin and context

This is an editorial interpretation of [Erika Hall’s *Just Enough Research*](../works/books/just-enough-research.md), [2013 edition](../sources/just-enough-research-2013.md). Hall separates organizational priorities from conversion counts and offers competing explanations for rising pageviews (pp. 135–137).

### 02. Evidence and reasoning

An [analytics report](../methods/web-analytics.md) captures a sequence of events. The missing element is the person’s goal. An improvement in a proxy can conceal a failure on that goal.

| Evidence | Interpretation | What remains uncertain |
| --- | --- | --- |
| A visitor may browse for interest or struggle to locate information (p. 136). | Page depth needs a task-specific interpretation. | The aggregate cannot distinguish the two motivations. |
| A split test compares the versions offered (pp. 138–142). | A better click rate can settle a narrow comparison. | The experiment may omit a better way to serve the need. |
| [David Dylan Thomas](../works/books/design-for-cognitive-bias.md#find-the-reward-behind-the-brief) connects click targets to attention-grabbing headlines (pp. 48–50). | Rewarding the count gives teams a reason to change how they obtain it. | A higher count alone cannot distinguish a clearer headline from a misleading one. |

Hall asks what a recorded action means. Thomas adds a question about [incentives](../methods/goal-alignment.md). Once a team is rewarded for that action, how might its design choices change the meaning of the count?

### 03. Design implications

1. **Specify the goal.** On a hypothetical museum site, separate choosing an exhibit from looking up closing time.
2. **Try a change.** Put today’s hours on the entry page while keeping a route to the full calendar.
3. **Check the outcome.** Ask visitors to determine when they must leave. Compare correct answers and effort alongside page depth. Check whether exhibit discovery suffers.

### 04. Exceptions and counterpoints

When the question is simply how often a recorded event occurred, a verified count may suffice. The ambiguity arises when the team infers value or intention from it.

### 05. Review question

> Would fewer pageviews count as an improvement for this audience?

Pair entry-page data with [task observations](../methods/usability-testing.md). Revise the interpretation if the visitors reading more pages consistently achieve the intended goal with less effort.

[See related entries](../README.md#metric-interpretation)
