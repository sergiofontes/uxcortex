---
id: interaction-design
type: discipline
title: Interaction Design
sources: [design-for-cognitive-bias-2020]
aliases:
  - IxD
questions:
  - Where should I start when designing how controls communicate consequences?
  - How can someone download a guide without agreeing to marketing emails?
applies_when:
  - A flow combines several choices or makes an optional action look required.
limitations:
  - An extra review step can be unnecessary when separating the choices makes the consequence clear.
review_status: draft
human_reviewed: false
---

<img src="../../assets/logo_symbol.svg" alt="uxcortex" width="100">

# Interaction Design

Interaction design concerns what people can do with a product or service, how they anticipate each consequence and how the system responds. The order of a few controls can shape what someone believes they have agreed to.

### 01. Guiding question

> How can a person tell what will happen before committing to a choice?

Consider a reader trying to download a guide. An email field might deliver the file, subscribe the reader to updates or do both. Its purpose matters before the reader enters anything.

### 02. Foundations

- [Mental models](../concepts/mental-models.md) shape what a familiar control leads someone to expect.
- [Choice architecture](../concepts/choice-architecture.md) explains why grouping and order can make one action appear obligatory.
- [Cognitive fluency](../concepts/cognitive-fluency.md) helps separate a screen’s apparent simplicity from the effort of understanding its consequences.
- [Notational bias](../concepts/notational-bias.md) raises a prior question about whether the choices represent what the person wants to say.

### 03. Suggested reading order

Read [*Design for Cognitive Bias*](../works/books/design-for-cognitive-bias.md) by [David Dylan Thomas](../authors/david-dylan-thomas.md) in three passes.

| Step | Passage | What to look for |
| --- | --- | --- |
| Predict | pp. 8, 24–25 | What does first position imply to the person making a choice? |
| Compare | pp. 34–39 | When would a pause let someone change a decision? |
| Challenge | pp. 72–77, 87–89 | Which assumptions have the controls already made for the person? |

### 04. Design applications

A [review before commitment](../patterns/review-before-commitment.md) lets someone correct a consequential action. For a simple download, separating optional enrollment may be enough. Decide [whether a pause earns its cost](../tensions/speed-or-deliberation.md) by looking at what can go wrong and how readily someone can recover.

### 05. Practice exercise

1. **Sketch a choice.** Make a fictional download available with or without newsletter enrollment.
2. **Vary the grouping.** Use the [book exercise](../works/books/design-for-cognitive-bias.md#05-design-application) to compare two arrangements with the same labels.
3. **Follow each route.** Record what readers expect before acting and whether the confirmation matches. Check the order when navigating by keyboard.
4. **Reconsider.** If both versions create confusion, separate enrollment from file delivery and test the two tasks independently.

[See related entries](../README.md#interaction-design)
