---
id: mental-models
type: concept
title: Mental Models
disciplines: [user-research, interaction-design]
sources: [just-enough-research-2013, design-for-cognitive-bias-2020]
questions:
  - Why might someone mistake saving an event for reserving a seat?
  - How can we check whether a familiar label leads people to predict the wrong result?
applies_when:
  - A feature behaves as specified but people expect a different outcome based on prior experience.
limitations:
  - A person who understands a policy may still struggle to find the next step.
  - A diagram across several accounts may hide differences between individuals.
review_status: draft
human_reviewed: false
---

<img src="../../assets/logo_symbol.svg" alt="uxcortex" width="100">

# Mental Models

A mental model is a person’s working explanation of how something behaves. It helps them predict what an action will do. Designers can use those predictions to decide when a familiar convention helps and when a consequence needs to be explicit.

### 01. Guiding question

> What does someone expect to happen next, and where does the system behave differently?

Imagine a visitor who saves a museum event to a calendar and arrives expecting a reserved seat. The calendar and the ticket service may both work as designed while leaving the visitor with a mistaken expectation.

### 02. How it works

People bring experience from similar situations to a new task. A familiar label can prompt a useful prediction or carry an assumption into a setting where it fails. A [research question](research-questions.md) about that prediction can reveal more than a count of successful clicks.

A team can [diagram the activities, expectations and concerns](../methods/mental-model-diagramming.md) it hears across interviews. That diagram is a shared interpretation. Keep the observations behind it available so the team can revise the model when someone takes a different route.

### 03. Perspectives and evidence

| Work and author | Perspective | Evidence and limits |
| --- | --- | --- |
| [*Just Enough Research*](../works/books/just-enough-research.md) by [Erika Hall](../authors/erika-hall.md), pp. 78, 126–127 | Prior experience shapes expectations. | Hall recalls difficulty starting a rented hybrid car. Her experience illustrates a mismatch without showing how often it occurs. |
| [Hall on modeling](../works/books/just-enough-research.md#turn-observations-into-a-model-the-team-can-question), pp. 127–130 | Compare a diagram of people’s activities with what a service supports. | A hypothetical commuter needs to revise a route when conditions change. A route planner built around ideal conditions misses that need. |
| [*Design for Cognitive Bias*](../works/books/design-for-cognitive-bias.md) by [David Dylan Thomas](../authors/david-dylan-thomas.md), pp. 72–74 | Form controls can encode the designer’s model of a person. | A compensation survey invited self-description. The [categories used in analysis](notational-bias.md) could still lose distinctions. |

Hall credits Indi Young for work on mental model diagrams ([2013 edition](../sources/just-enough-research-2013.md), pp. 127, 151). The account of Young’s work here comes through Hall. A useful test of a team’s diagram is whether it helps predict where someone will be surprised. Thomas’s example suggests a second check. Which assumptions in the interface belong to the team?

### 04. Examples and counterexamples

In the hypothetical museum flow, “Added to calendar” could leave a visitor unsure whether booking is complete. A separate message explaining that tickets are still required could help them take the next step.

For a free event with open admission, that same instruction would invent a barrier. The message must reflect the actual admission policy for the event.

### 05. Design and implementation

1. **Set a criterion.** After saving an event, a visitor can explain whether they have a seat and what remains to be done.
2. **Compare confirmations.** Keep the event and calendar action fixed. Add a sentence about reservation status to one version. Make the status available when the confirmation is read aloud.
3. **Check the prediction.** Ask what the visitor would do next and what they expect at the door. If they know a ticket is required but cannot find where to get one, investigate the route to booking. Another explanation of the policy may add little.

[See related entries](../README.md#mental-models)
