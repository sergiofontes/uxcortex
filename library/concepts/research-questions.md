---
id: research-questions
type: concept
title: Research Questions
disciplines: [user-research]
sources: [just-enough-research-2013]
questions:
  - How do we turn a proposed feature into something we can investigate?
  - Why should a participant hear a different question from the one guiding our study?
applies_when:
  - Several explanations of an episode would lead the team to make different design choices.
limitations:
  - Asking about an imagined future choice can suggest the answer.
  - A recalled account may be too indirect when the question concerns finding a specific control.
review_status: draft
human_reviewed: false
---

<img src="../../assets/logo_symbol.svg" alt="uxcortex" width="100">

# Research Questions

A research question names something a team needs to learn to make a decision. It guides whom to involve, what to observe, and which conclusions the evidence can support.

### 01. Guiding question

> What could we learn that would change what we design next?

A museum is considering a reminder service. Families may forget events, or they may remember them and struggle to coordinate a visit. The team needs to discover where plans break down before deciding what to build.

### 02. How it works

Work backward from the decision. Identify the assumption that makes the proposed solution useful, then find an occasion when that assumption might fail. Give the participant a concrete experience to describe.

| Layer | Museum example |
| --- | --- |
| Decision | Should we prototype event reminders? |
| Assumption | Families miss events because they forget the dates. |
| Research question | At what point do plans for a family outing fall through? |
| Interview prompt | “Tell me about the last outing you considered but skipped.” |
| Evidence that could change the decision | The family remembered the date but could not agree on a time. |

The example adapts the museum scenario in [Hall’s 2013 book](../sources/just-enough-research-2013.md), pp. 116–118. The [coordination explanation](../insights/coordination-before-reminders.md) is hypothetical.

### 03. Perspectives and evidence

| Work and author | Perspective | Evidence and limits |
| --- | --- | --- |
| [*Just Enough Research*](../works/books/just-enough-research.md) by [Erika Hall](../authors/erika-hall.md), pp. 34–39 | Start with the consequences of being wrong and define an answer the team can use. | The museum scenarios illustrate how to narrow a question. They leave the actual cause of a missed visit open. |
| [Hall on interviews](../works/books/just-enough-research.md#follow-what-people-already-do), pp. 80–82, 85–89 | Ask for concrete events in language the participant can answer naturally. | A detailed recollection can suggest an explanation. Direct observation may reveal steps the person omits. |

These passages cover two different tasks. The team needs a precise question to guide analysis. A participant needs room to bring up facts the team did not anticipate.

### 04. Examples and counterexamples

Asking whether a parent would use reminders suggests the solution and invites a prediction. Asking about a missed outing can reveal that two adults had conflicting schedules. A follow-up about how they shared plans may uncover different [mental models](mental-models.md) of what counts as a confirmed visit.

If the decision concerns whether someone can cancel an existing reminder, an account of a missed outing is too indirect. Give the person a cancellation task in a [usability test](../methods/usability-testing.md) and watch what happens.

### 05. Design and implementation

1. **Set a criterion.** The team should be able to describe the point at which a plan changed and explain which evidence supports that account.
2. **Choose the approach.** Compare a recent outing that went ahead with one that fell through. Ask the same open questions about timing, people involved, and next steps.
3. **Check the outcome.** If plans repeatedly fail after everyone remembers the date, reconsider the reminder proposal. If accounts conflict, record what remains uncertain and which observation could distinguish the explanations.

[See related entries](../README.md#research-questions)
