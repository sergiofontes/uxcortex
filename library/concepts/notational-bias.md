---
id: notational-bias
type: concept
title: Notational Bias
disciplines: [interaction-design, user-research]
sources: [design-for-cognitive-bias-2020]
questions:
  - What gets lost when a form forces people to choose one category?
  - Will a free-text response still mean the same thing after an analyst codes it?
applies_when:
  - A form, classification scheme or report may erase distinctions that affect a later decision.
limitations:
  - A single selection can be appropriate for an immediate choice such as where to send one receipt.
  - Collecting more detail can expose personal information the decision never required.
review_status: draft
human_reviewed: false
---

<img src="../../assets/logo_symbol.svg" alt="uxcortex" width="100">

# Notational Bias

Notational bias arises when a team assumes its way of representing something covers everything people need to express. A form, coding scheme or style rule can make a valid answer disappear.

### 01. Guiding question

> What experience cannot survive the journey from input to report?

### 02. How it works

An exclusive set of radio buttons encodes a [mental model](mental-models.md) of what can be true. People whose answer is missing must approximate, abandon or correct the record elsewhere. A free-text field moves some of that responsibility to whoever later groups the responses.

### 03. Perspectives and evidence

In [*Design for Cognitive Bias*](../works/books/design-for-cognitive-bias.md), [David Dylan Thomas](../authors/david-dylan-thomas.md) describes the Know Your Worth survey by Dan Singer, Lauren Halden and Anthony Nguyen (pp. 72–74). The team accepted extra work to interpret self-described gender in a city survey. His discussion of honorifics shows the opposite problem. A convention can repeatedly expose a personal fact irrelevant to the text (pp. 75–77).

### 04. Examples and counterexamples

Suppose a service asks for one preferred contact channel, although a person needs text during work and calls afterward. Letting people specify conditions preserves a real distinction. If the task is to choose where to send a single receipt now, a single selection may accurately represent the decision.

### 05. Design and implementation

1. **Justify the field.** Determine which decision needs the answer and [who needs to see it](../insights/collection-and-disclosure.md).
2. **Trace the record.** With people it describes, follow a difficult answer through validation, storage, export and reporting.
3. **Check meaning.** Ask whether the final interpretation still matches the intended answer. Revise the categories or drop the question if the distinction cannot be used responsibly.

[See related entries](../README.md#notational-bias)
