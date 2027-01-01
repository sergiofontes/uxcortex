---
id: review-before-commitment
type: pattern
title: Review Before Commitment
summary: Give people a chance to check and change a consequential action before it takes effect. A hypothetical publishing flow illustrates how to handle a change of audience.
questions:
  - How can writers catch a change in who will see a post before publishing it?
  - How can someone return to editing without losing the draft or attachments?
  - What should happen if a writer submits a post but never receives confirmation?
applies_when:
  - The service can show a specific consequence while the person can still change course.
  - Undoing the action later cannot reverse every consequence, such as someone having seen a private post.
limitations:
  - For a reversible private edit, immediate feedback and undo may cost less.
  - A generic prompt can become routine, especially when it adds no information.
disciplines: [interaction-design]
concepts: [choice-architecture, framing-effect]
related_tensions: [speed-or-deliberation]
sources: [design-for-cognitive-bias-2020]
review_status: draft
human_reviewed: false
---

<img src="../../assets/logo_symbol.svg" alt="uxcortex" width="100">

# Review Before Commitment

Before a consequential action, show what is about to happen while the person can still change it. This is an editorial adaptation of the friction-positive examples in [David Dylan Thomas’s *Design for Cognitive Bias*](../works/books/design-for-cognitive-bias.md), pp. 34–39. The interaction below is hypothetical.

### 01. Conditions of use

> What could someone learn at this point that would change their decision?

Consider publishing a private draft to a public group. Review helps when someone could miss the audience change and later removal would leave some exposure. For a reversible edit visible only to the author, immediate feedback and undo may cost less.

### 02. Behavior and states

| Situation | What the person can do | What the product does |
| --- | --- | --- |
| Before publication | Check the text and intended audience. | Show the audience next to the publishing control. |
| Audience expands | Choose “Publish to everyone” or “Return to draft”. | Name who can read the post. Keep the text and attachments intact. |
| Request pending | Check whether publication has finished. | Indicate progress and prevent duplicate submission. |
| Published | Inspect the post and change visibility where possible. | Confirm the actual audience and explain the limits of removal. |
| Failed or uncertain | Recover the draft and check status before retrying. | Preserve input and distinguish known failure from missing confirmation. |

### 03. Risks and alternatives

A generic prompt soon becomes routine. A warning based on inferred intent may discourage valid speech. Prefer a concrete consequence the service knows, such as public visibility. If a persistent audience label suffices, [avoid the extra interruption](../tensions/speed-or-deliberation.md).

### 04. Accessibility and implementation

Use explicit action labels and programmatically associate the audience with the review. For a dialog, give it an accessible name, move focus inside, allow keyboard dismissal back to editing and restore focus to the initiating control. Announce completion or failure without relying on color. Keep the return action as easy to reach as publication.

### 05. Verification

1. **Publish intentionally.** Ask a writer to identify the audience before acting and verify the resulting visibility.
2. **Change course.** Return to editing, confirm the draft survives and simulate a lost response after submission. Check for duplicate posts.
3. **Repeat.** Try keyboard, screen reader and repeated use. Record mistaken publications and intended posts that people could no longer complete.

[See related entries](../README.md#review-before-commitment)
