---
id: collection-and-disclosure
type: insight
title: Collecting a Fact and Showing It Are Separate Decisions
concepts: [notational-bias, choice-architecture]
sources: [design-for-cognitive-bias-2020]
works: [design-for-cognitive-bias]
questions:
  - Can we check for unequal outcomes without showing sensitive details to reviewers?
  - When would removing context erase evidence of someone’s qualifications?
applies_when:
  - A service uses personal information for both individual assessments and an audit of outcomes across groups.
limitations:
  - A linked profile or a report on a small group may reveal details the service promised to withhold.
  - An apparently balanced shortlist leaves earlier exclusion open.
review_status: draft
human_reviewed: false
---

<img src="../../assets/logo_symbol.svg" alt="uxcortex" width="100">

# Collecting a Fact and Showing It Are Separate Decisions

A team may need a fact to investigate unequal outcomes while a reviewer has no reason to see it during an individual decision. Decide separately whether to ask, who can use the answer and when.

### 01. Origin and context

This editorial interpretation pairs two examples in [David Dylan Thomas’s *Design for Cognitive Bias*](../works/books/design-for-cognitive-bias.md). Philadelphia masked personal details in hiring (pp. 28–29). Know Your Worth invited people to describe their gender to study compensation (pp. 72–74). The examples concern different projects.

### 02. Evidence and reasoning

| Evidence | Interpretation | What remains uncertain |
| --- | --- | --- |
| A linked profile could restore details hidden on the résumé (p. 29). | Reviewers’ access extends beyond the first screen. | Which other details still identify someone? |
| The survey team accepted extra analysis work for self-description (pp. 72–74). | The categories used downstream also deserve scrutiny. | How much meaning survived grouping? |
| Thomas points to unequal access before screening (pp. 33–34). | An equal-looking shortlist can coexist with earlier exclusion. | Who never reached the application? |

### 03. Design implications

1. **Name each use.** For a hypothetical grants service, separate assessing proposals from studying who receives funding.
2. **Limit exposure.** Test a review view without irrelevant personal details. Check linked files and notifications with synthetic records. Explain any separate, voluntary analysis to applicants.
3. **Trace the result.** Verify that reviewers can still assess relevant work and that reporting cannot single out applicants in small groups. Reconsider collecting a field if these conditions fail.

### 04. Exceptions and counterpoints

Context can be essential to assessing a proposal. Removing every reference to a community could erase the experience that makes an applicant qualified. Agree on relevance with people affected by the decision.

### 05. Review question

> Does separating access still allow people to explain their work and challenge unfair outcomes?

Compare decisions on fictional samples with and without the disputed cue. Revisit the separation if reviewers lose relevant context or the service cannot keep its stated commitments.

[See related entries](../README.md#collection-and-disclosure)
