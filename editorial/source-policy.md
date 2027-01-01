<img src="../assets/logo_symbol.svg" alt="uxcortex" width="100">

# Source Policy

Readers should be able to [trace an idea to its source](guidelines.md#03-intellectual-traceability) and judge how well the evidence supports it. Cite what you consulted, identify whose interpretation you’re presenting, and make the limits of your access clear.

### 01. Bibliographic records

Look in `library/sources/` for the publication, edition, or version you consulted. Reuse its record when it exists. For a new edition, use the [source template](templates/source.md) and give it its own [stable ID](taxonomy.md#03-identity-and-relationships) so readers can find the passages you cite.

In `citation`, credit all authors in the published order. Include the title, edition or version, publisher or venue, and date when available. Use `source_url` for a direct link to the material and `locator` for a chapter, page, section, or timestamp. If you cannot verify a detail, say what’s missing.

Keep reading notes in `library/works/`. In entries that [support these relationships](linking-policy.md#02-relationship-ownership), list bibliographic IDs in `sources` and reading note IDs in `works`. When citing several passages from the same edition, reuse the source ID and give the precise location beside each claim.

Distinguish the origin of a theory, framework, or method from the account you read. For example, cite Erika Hall for the [usability testing procedure](../library/methods/usability-testing.md) she describes. A claim about who first developed the method would need its own evidence.

### 02. Scope of access

Choose the `source_access` value that describes how much of the work you consulted and whether you encountered it directly.

| Value | What you consulted | What you can attribute |
| --- | --- | --- |
| `full` | The complete work. | The author’s argument in context, with references to the relevant passages. |
| `partial` | Selected chapters or sections of the work. | Claims made in the sections you consulted. |
| `excerpt` | A passage supplied separately. | What the passage says, with any missing context identified. |
| `publisher-description` | A publisher’s listing or synopsis. | The publisher’s account of the work and its publication details. |
| `related-work` | Another work by the same author, such as a talk on the topic. | What the author said in that particular work. |
| `secondary-source` | A review, commentary, or summary by someone else. | The other writer’s account of the original work. |

### 03. Cataloging a book before reading it

Suppose you have only the publisher’s description of the third edition of *Thinking with Type*. You can catalog it in `library/sources/thinking-with-type-3rd-edition.md` before creating reading notes.

```yaml
---
id: thinking-with-type-3rd-edition
type: source
title: Thinking with Type
citation: "Ellen Lupton. Thinking with Type. 3rd ed. Princeton Architectural Press. Publisher’s description."
source_url: "https://papress.com/products/thinking-with-type-3-edition"
source_access: publisher-description
edition_consulted: null
review_status: draft
human_reviewed: false
---
```

The citation identifies the edition the publisher describes. Set `edition_consulted` to `null` when you haven’t consulted the work or can’t identify the edition. Explain which of these applies in the text.

### 04. Claims, evidence, and interpretation

Place a citation close to the claim it supports. Use quotation marks for exact wording and credit paraphrases as well. Explain what the evidence shows, where your interpretation begins, and why a proposed application might fit a particular context.

Keep a project’s source references and revisions in [local project memory](../ARCHITECTURE.md#03-local-project-memory). When a lesson is cleared for sharing, cite the evidence readers can consult and label any illustrative details you invent. If the supporting evidence is private, disclose that limit and leave unverified claims open.

In this fictional example, you read an entire review of a book on form design. The book itself was unavailable. Use `full` for the review’s own record and `secondary-source` for the book. Cite the reviewer when discussing the book.

- **Claim.** In section 2 of *Rethinking Form Errors*, reviewer Alex Lee argues that preserving valid answers reduces repeated work.
- **Evidence.** Lee’s screenshots show that the address remains visible after a postal code error. The review reports no completion times.
- **Interpretation.** I think retaining the address could help people see which field still needs attention.
- **Application.** Test two checkout forms, one that preserves valid answers and one that clears them. Compare how long shoppers take to correct a postal code.

### 05. Updating an attribution

When you gain access to the original work, check the relevant passage before attributing the idea to its author. Update the access level, edition, and location for that work. If the author and reviewer disagree, preserve [both perspectives](guidelines.md#04-critical-plurality) and cite each one separately.

A [human review](taxonomy.md#04-source-access-and-review) can confirm that an entry accurately describes a publisher’s listing. It leaves the scope of access unchanged.
