<img src="../assets/logo_symbol.svg" alt="uxcortex" width="100">

# Editorial Taxonomy

The [Editorial Policy](guidelines.md) explains how to write and revise the Library. This taxonomy helps you decide where an idea belongs, what to record, and how readers can reach it from different disciplines.

### 01. Entry types

Choose the type that best describes what the reader will find. Organize files by type so several disciplines can point to the same entry.

| Type | Directory under `library/` | What belongs here |
| --- | --- | --- |
| `discipline` | `disciplines/` | A field of study, its guiding questions, and a suggested reading order. |
| `author` | `authors/` | One person’s contributions, influences, and areas of practice. |
| `source` | `sources/` | A bibliographic record identifying a publication, edition, or version. |
| `work` | `works/` | Notes on a single work, organized by [reading depth](guidelines.md#02-progressive-reading). |
| `concept` | `concepts/` | One idea explained through definitions, evidence, and perspectives from different works. |
| `theory` | `theories/` | An explanation of how or why something happens, the evidence behind it, and its limits. |
| `framework` | `frameworks/` | A published model that organizes the dimensions, relationships, or stages of a problem. |
| `method` | `methods/` | A reusable procedure for answering a question or producing a result. Includes individual techniques and methods that combine them. |
| `insight` | `insights/` | An original observation or interpretation and the reasoning behind it. |
| `research` | `research/` | A synthesis of studies addressing the same question. |
| `tension` | `tensions/` | A question that brings competing perspectives, evidence, and trade-offs together. |
| `pattern` | `patterns/` | A recurring design problem, a response, and the conditions under which it helps or fails. |
| `example` | `examples/` | One annotated detail that illustrates an idea in practice. |
| `case-study` | `case-studies/` | A project’s context, alternatives, decisions, and outcomes. |
| `personal-note` | `personal-notes/` | A dated reflection on what you believed, what you observed, and what changed. |

### 02. When to create a separate entry

Catalog a paper as a **source**. If you write about its argument and findings, create a **work** entry in `library/works/papers/`. When you compare findings across studies, write a **research** entry around the question they share. Create each entry only when you have something distinct to add.

Add a new perspective to an existing **concept** when it answers the same question. Give an **insight** its own entry when it needs a separate argument or applies across several topics. Use a **tension** when the disagreement itself deserves closer study.

Classify the specific formulation you consulted. A [**theory**](templates/theory.md) explains a relationship and what might challenge it. A [**framework**](templates/framework.md) helps readers organize a decision. A [**method**](templates/method.md) tells them how to carry out an activity. Preserve the author’s terms in the text. If a framework calls for a method, link to its procedure. Keep techniques under `method`, even when they form part of a larger method.

For example, the [mental models](../library/concepts/mental-models.md) entry defines an idea. The [usability testing](../library/methods/usability-testing.md) entry explains how to observe someone attempting a task. The notes on [*Just Enough Research*](../library/works/books/just-enough-research.md) explain how Erika Hall uses both in her argument.

Keep a method’s published variants together and identify the sources for each. Record project-specific choices in [Project Context](../ARCHITECTURE.md#03-local-project-memory). Skills can consult the same Library entry as the designer. Instructions for an agent belong with the skill.

### 03. Identity and relationships

Start each Library entry with YAML front matter. Include `id`, `type`, `title`, `review_status`, and `human_reviewed`. Author profiles use `name` in place of `title`.

The [index generator](linking-policy.md#regenerating-the-index) reads a flat subset of YAML. Use one top-level key per line and one-line strings, lowercase `true` or `false`, or `null` for an unknown edition. Write flat lists in brackets or with one dash per item. Quote text containing a colon followed by a space, a comment marker or a comma inside a bracketed list. Use single quotes with doubled apostrophes or JSON-style double quotes. Keep comments on separate lines.

Give each entry a unique English ID in kebab-case. Save it as `<id>.md` and keep the ID when the title changes. If you also catalog a specific edition of a work, include the edition in the source ID so the two records remain distinct.

The table lists type-specific identity, attribution and relationship fields. [Discovery metadata](#discovery-metadata) has separate requirements for review. Store relationships as lists of IDs for the corresponding entry type. For example, `authors` lists author IDs in credit order and `related_tensions` lists tension IDs. Omit optional fields that do not apply.

| Type | Required fields | Optional fields |
| --- | --- | --- |
| `discipline` | — | `sources` |
| `author` | — | `disciplines`, `sources` |
| `source` | `citation`, `source_access` | `source_url`, `edition_consulted`, `locator` |
| `work` | `format`, `authors`, `concepts`, `source_access`, `edition_consulted` | `disciplines`, `sources`, `source_url`, `related_tensions` |
| `concept` | `disciplines` | `sources`, `related_tensions` |
| `theory` | `authors`, `sources` | `works`, `concepts`, `disciplines` |
| `framework` | `authors`, `sources` | `works`, `concepts`, `disciplines`, `theories`, `methods` |
| `method` | `sources` | `authors`, `works`, `concepts`, `disciplines`, `theories`, `methods` |
| `insight` | — | `concepts`, `works`, `sources`, `related_tensions` |
| `research` | `sources` | `works`, `concepts`, `disciplines`, `methods` |
| `tension` | `sources` | `works`, `concepts`, `disciplines`, `theories`, `frameworks`, `methods` |
| `pattern` | — | `concepts`, `disciplines`, `sources`, `related_tensions` |
| `example` | — | `concepts`, `patterns`, `sources` |
| `case-study` | — | `concepts`, `patterns`, `examples`, `sources`, `frameworks`, `methods` |
| `personal-note` | `date` | `concepts`, `works`, `sources` |

For a work, use `book`, `article`, `paper`, `talk`, or `interview` as its `format`. The matching directory is plural, as in `works/books/` or `works/talks/`.

For a method, include `authors` only when the sources establish authorship of the procedure or version described. Credit people who explain or use it through their [works and sources](source-policy.md#01-bibliographic-records).

#### Discovery metadata

Use these five top-level YAML fields for [discovery](guidelines.md#writing-for-discovery). Write plain English text, preserving names and recognized translations. Each list contains distinct, nonempty strings. Keep relationship IDs in their own fields.

| Field | Value | Editorial intent |
| --- | --- | --- |
| `summary` | String | A one- or two-sentence override for the opening paragraph. |
| `aliases` | List | Equivalent names for this entry, including established acronyms or published title variants. |
| `questions` | List | Additional questions a reader could bring to the entry. Each should address a different need and end with a question mark. |
| `applies_when` | List | Recognizable conditions, prerequisites or decisions that make the entry relevant. |
| `limitations` | List | Exceptions, risks or limits on what a reader can infer or transfer to another setting. |

**D** means derived by default, **R** required to complete human review, **O** optional and **—** normally omitted. Drafts can omit any discovery field. In templates such as [Method](templates/method.md), fill the active discovery lists before review and uncomment optional fields as needed. Remove unused placeholders when saving an entry.

| Type | `summary` | `aliases` | `questions` | `applies_when` | `limitations` | Focus for discovery |
| --- | --- | --- | --- | --- | --- | --- |
| `discipline` | D | O | R | O | O | Problems the field investigates and where to start learning. |
| `author` | D | O | O | — | — | Documented name variants and the person’s contributions. |
| `source` | D | O | — | — | — | The specific publication, edition or version in the citation. |
| `work` | D | O | R | O | O | Arguments covered by the material actually consulted. |
| `concept` | D | O | R | R | O | A phenomenon a designer can recognize and the choices it affects. |
| `theory` | D | O | R | R | R | The explanation, its assumptions and competing accounts. |
| `framework` | D | O | R | R | R | The problem it organizes, necessary inputs and gaps in coverage. |
| `method` | D | O | R | R | R | The result sought, resources required and conclusions the procedure supports. |
| `insight` | D | O | R | R | R | The interpretation, its circumstances and what could challenge it. |
| `research` | D | O | R | R | R | The comparison, populations, settings, outcomes and gaps in the studies. |
| `tension` | D | O | R | R | R | Both priorities, who bears the costs and what could favor either side. |
| `pattern` | D | O | R | R | R | The recurring problem, conditions for success and risks of applying it. |
| `example` | D | O | R | O | O | One observable detail and what the artifact leaves uncertain. |
| `case-study` | D | O | R | R | R | The decision, observed results and conditions for transferring the lesson. |
| `personal-note` | D | O | O | O | O | A dated, personal change of judgment cleared for sharing. |

**Derived content.** Use the first prose paragraph after the main heading as plain text, retaining link labels and skipping comments. An explicit `summary` takes precedence. For example, [Cognitive Fluency](../library/concepts/cognitive-fluency.md) uses its introduction, while [Four Ds of Design Ethnography](../library/frameworks/four-ds-of-design-ethnography.md) supplies a shorter description of the framework.

Preserve the central question separately for discovery. Use the quoted question in the opening section, or the final review question for an `insight`. A `source` needs no central question. Leave it absent if the draft has none. Keep this question in the body only. Count only additional editorial questions toward the `questions` requirement.

### 04. Source access and review

In a source record, use `citation` for the bibliographic reference and `locator` for a page, section, or timestamp. Use `source_access` to describe what you consulted.

- For direct access, use `full` for the entire work, `partial` for selected sections, or `excerpt` for a passage supplied separately.
- For indirect access, use `publisher-description`, `related-work`, or `secondary-source`. Cite the material you actually used.

Set `edition_consulted` to `null` if you have not consulted an edition or cannot identify it.

Start with `review_status: draft` and `human_reviewed: false`. After a person checks the entry’s accuracy, attribution, discovery metadata and links under the [Review Policy](review-policy.md), use `review_status: reviewed` and `human_reviewed: true`. Record the reviewer in `reviewed_by` and the date in `reviewed_on`. A review confirms the entry’s accuracy within the stated limits of access.

### 05. One work across disciplines

Suppose you read an excerpt on grids from *Graphic Design: The New Basics* with no edition listed. Record both authors in a single draft at `library/works/books/graphic-design-the-new-basics.md`.

```yaml
---
id: graphic-design-the-new-basics
type: work
format: book
title: "Graphic Design: The New Basics"
authors: [ellen-lupton, jennifer-cole-phillips]
disciplines: [layout, visual-design]
concepts: [grids]
source_access: excerpt
edition_consulted: null
review_status: draft
human_reviewed: false
---
```

Both authors’ bibliographies can now draw on the same work. The `grids` entry lists `layout` and `visual-design` in its own `disciplines` field, so both indexes lead to the same explanation. Derive bibliographies and backlinks from these relationships to avoid maintaining duplicate lists.
