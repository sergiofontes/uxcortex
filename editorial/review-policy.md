<img src="../assets/logo_symbol.svg" alt="uxcortex" width="100">

# Review Policy

A review tells readers who checked a Library entry and when. It covers the current version of the entry within the [stated limits of source access](source-policy.md#02-scope-of-access). A reader should be able to tell what the evidence supports and which questions remain open.

### 01. Responsibility for review

Start every entry with `review_status: draft` and `human_reviewed: false`. This applies whether you wrote the entry yourself or used AI to help draft it.

Automated checks can flag missing fields, duplicate IDs, and broken links. AI can suggest corrections or point out a claim that needs evidence. Only a person who has checked the entry against its sources can mark it as reviewed.

This policy covers Library entries. A designer can delegate [curation or review of a deliverable](../ARCHITECTURE.md#02-task-and-autonomy) to an agent. A project decision or a successful automated check leaves the Library review fields unchanged.

### 02. What to check

Read the entry alongside the material it cites. Use the questions that apply to the [entry type](taxonomy.md#01-entry-types).

| Area | Questions for the reviewer |
| --- | --- |
| Purpose | Does the entry answer a clear question? Does it add something distinct to the Library? |
| Discovery | Are the [fields required for this type](taxonomy.md#discovery-metadata) complete? Does the summary work on its own? Are the aliases equivalent names? Can you point to a passage that addresses each additional question, condition and limitation? |
| Attribution | Does the entry credit every author, identify what was consulted, and disclose any gaps in access? Can you find the passage behind each attribution? |
| Theories, frameworks, and methods | Does the entry distinguish an explanation, an organizing model, and a procedure? Can readers tell which version the source describes and where an adaptation begins? |
| Evidence | Do quotations and paraphrases preserve the original meaning? Can readers distinguish [claims, evidence, interpretation, and application](source-policy.md#04-claims-evidence-and-interpretation)? |
| Context | Where does the idea apply? Does the entry explain relevant limitations and represent [competing perspectives](guidelines.md#04-critical-plurality) fairly? |
| Relationships | Do the [required fields](taxonomy.md#03-identity-and-relationships) match the entry type? Does each ID resolve to the intended entry? Do the [links and section references](linking-policy.md#05-keeping-links-intact) work? |
| Project insights | Is sharing authorized? Can a reader understand the lesson and its limits without access to private artifacts, local records, or participant data? |

### 03. Review decisions

Keep the entry in draft if required discovery fields are missing or empty, a claim exceeds the evidence, an attribution is unclear or a link is broken. Identify the passage or field that needs attention and explain what would resolve the issue. Check the correction before changing the status.

An open question can remain in a reviewed entry. Suppose two studies favor different times to display a form error. Check that the entry describes each study’s participants, task, and findings accurately. If the evidence leaves the timing question open, the entry should say so.

### 04. Recording the review

Once the checks pass, update the [review fields](taxonomy.md#04-source-access-and-review) together. Use the reviewer’s name in `reviewed_by` and the date they completed the review in `reviewed_on`, written as `YYYY-MM-DD`.

In this example, a fictional reviewer checks the [catalog record for *Thinking with Type*](source-policy.md#03-cataloging-a-book-before-reading-it) against the publisher’s description.

```yaml
source_access: publisher-description
edition_consulted: null
review_status: reviewed
human_reviewed: true
reviewed_by: "Jordan Lee"
reviewed_on: "2026-12-30"
```

The reviewer confirmed the catalog details using only the publisher’s description. Both `source_access` and `edition_consulted` stay unchanged.

### 05. Reopening an entry

Return a reviewed entry to draft when a change affects its claims, evidence, attribution, or recommendations. This includes discovery edits that change what the entry promises or where it applies. Do the same if a reference breaks or you discover an error that calls the previous review into question. Keep the existing review for spelling or formatting fixes that leave the meaning intact.

Set `review_status` to `draft` and `human_reviewed` to `false`. Remove `reviewed_by` and `reviewed_on` from the current front matter. Git preserves the earlier review. When your [judgment changes](guidelines.md#05-evolution-of-judgment), add a dated note explaining the earlier position, the new evidence, and why you reconsidered.

Check the revised entry and any conclusions that depend on the change. Record a fresh review once the issues are resolved.
