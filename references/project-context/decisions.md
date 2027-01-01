<img src="../../assets/logo_symbol.svg" alt="uxcortex" width="100">

# Design decisions in Project Context

Use a stable ID for a question worth revisiting. Keep the record as short as the decision allows. A question, a trade-off and the next check may be enough. A routine detail that follows the design system can stay in a task.

## Read before writing

Run [project.py](../../scripts/project.py) from the product directory. Read the selected project's brief, then expand it with `--decision <id>` for the decision you are updating. Include existing tasks, changes, dependencies and evidence topics you use. Extend your original reading with `--base` as you go.

Use the [milestone protocol](records.md#save-a-milestone) for every example below. Each JSON array is a separate milestone. Preview against the brief revision, inspect the effects, apply the same batch using the preview revision when authorized, then read the refreshed brief. Keep one update per decision ID in each batch.

Four independent questions guide the record.

| Question | Field | Values |
| --- | --- | --- |
| What work are we doing on this question? | `phase` | `discovery`, `definition`, `exploration`, `convergence`, `execution`, `evaluation` |
| Has someone made a choice, and is it still applicable? | `status` | `open`, `active`, `needs-review`, `superseded`, `retired` |
| How much of the choice is in the product? | `implementation` | `not-started`, `in-progress`, `partial`, `implemented` |
| How does the result compare with the prediction? | `evaluation` | `pending`, `supported`, `contradicted`, `inconclusive`, `needs-recheck` |

[Infer the phase](../design-reasoning/design-phases.md) for each question from the work at hand. On resumption, the brief shows the last phase recorded for that question. Reassess it against the current request and evidence. An approved choice can await implementation. A shipped choice can return to exploration.

When saving an authorized update, include `phase` only when useful. Use the phase of the work being recorded and put a future investigation or action in `next`. Omit an uncertain phase. A change of phase alone leaves the decision status and implementation intact.

## Open and explore

Use `kind: decision` with `status: open` and a `question`. The question becomes the heading unless you supply a stable `title`. Reframe the question later under the same ID. Keep recommendations distinct from authorized choices.

```json
[
  {
    "kind": "decision", "id": "publication-confirmation", "status": "open",
    "question": "When should we interrupt publication?",
    "context": "Writers can move a draft into a public group.",
    "intent": "Prevent accidental exposure while keeping routine edits quick.",
    "assumptions": ["Writers notice the selected audience."],
    "next": "Check what deleting a post can undo."
  }
]
```

Add dated entries as the investigation advances. Describe the cost of each alternative and why an option might be rejected. Cite relevant Library IDs and local evidence when available.

```json
[
  {
    "kind": "decision", "id": "publication-confirmation", "status": "open",
    "phase": "exploration",
    "constraints": ["Deleting a post cannot recall a delivered notification."],
    "tensions": ["Speed of editing versus the cost of unintended exposure."],
    "alternatives": [
      "Always confirm. Frequent interruptions may become routine.",
      "Confirm only when visibility expands. The product must detect the change.",
      "Offer undo. Notifications may already have reached other people."
    ],
    "criteria": ["Correct audience predictions", "Time spent on routine edits"],
    "recommendation": "Try confirmation when visibility expands.",
    "library": ["speed-or-deliberation", "review-before-commitment"],
    "library_notes": {
      "speed-or-deliberation": "From ‘Ways to decide’ we took a second measure, abandoned intended posts.",
      "review-before-commitment": "‘Conditions of use’ inspired the audience trigger. This draft example leaves effectiveness here untested."
    },
    "next": "Ask the designer which risk to prioritize."
  }
]
```

## Record the choice

Use the same ID, `status: active`, `choice`, `who` and `why`. Identify the agent when it chose within delegated authority. Include the relevant trade-offs and when to reconsider. Repeat current `based_on` references for previously cited evidence. A new record can start directly with a choice. Earlier records that use `title` for the selected direction remain readable.

```json
[
  {
    "kind": "decision", "id": "publication-confirmation", "status": "active",
    "choice": "Confirm only when the audience expands.",
    "who": "Designer", "why": "Undo cannot reverse exposure to a new audience.",
    "consequences": ["Maintain a comparison of old and new visibility."],
    "expected_outcome": "Writers predict the audience correctly without extra steps for routine edits.",
    "revisit": "Writers dismiss the prompt or visibility rules change.",
    "implementation": "not-started"
  }
]
```

## Follow implementation and results

Append `decision-update` entries after a choice. Keep artifact references local, with a version or revision. Describe discrepancies across platforms, checks and outstanding work. Use `expected_outcome` for a prediction and `observed_outcome` for results. The optional `observed_in` field cites specific [evidence revisions](records.md#reassess-a-decision) for the observation. The original basis of the choice stays intact.

```json
[
  {
    "kind": "decision-update", "id": "publication-confirmation",
    "phase": "execution", "implementation": "partial",
    "artifacts": ["Web release 4.2, publish dialog", "Mobile prototype v3"],
    "notes": "The web flow shipped. Mobile is still a prototype."
  }
]
```

```json
[
  {
    "kind": "decision-update", "id": "publication-confirmation",
    "phase": "evaluation",
    "observed_outcome": "Two of five writers missed the new audience on the web. Routine edits had no extra step.",
    "next": "Check whether the audience label is visible before the prompt."
  }
]
```

## Evaluate a prediction

Record the prediction before interpreting results. A new expectation or observation defaults to `pending`. Earlier records without an assessment remain unassessed. A test plan or a working prototype alone cannot establish success with people.

When evaluating, supply the observed outcome, a conclusion and a short `learning` together. Explain the comparison, the audience and version it covers and what remains uncertain. Use `supported` or `contradicted` for a clear comparison and `inconclusive` when the evidence cannot distinguish alternatives. For instance, after predicting that writers would identify the new audience before sending, an evaluation could read as follows.

```json
[
  {
    "kind": "decision-update", "id": "publication-confirmation", "phase": "evaluation",
    "observed_outcome": "Two of five writers missed the wider audience on web v4.",
    "observed_in": [{"topic":"research","id":"audience-test","revision":1}],
    "evaluation": "contradicted",
    "learning": "The prompt did not ensure recognition in this sample. We have not isolated the cause.",
    "next": "Check which audience label the two writers relied on."
  }
]
```

A revision to the current `observed_in` evidence flags the evaluation as `needs-recheck`. This signal belongs to the Helper. Reassess with current observation references before using the result. If the evidence is also a premise, its revision independently flags the choice for review. Keep implementation, prediction and earlier assessments in the history. A surprising observation can justify a [review](#reconsider-a-choice) without automatically reversing the choice. Use [Design Reasoning](../design-reasoning/workflow.md#help-the-designer-learn) to frame the next useful intervention.

## Connect records

Use lists of stable IDs. Each supplied list records the current set. Omitting a field preserves the previous links. Use an empty list to explicitly remove obsolete links. All prior entries remain in the decision file.

| Field | Use |
| --- | --- |
| `related_tasks` | Tasks investigating or executing the decision. Multiple decisions can share a task. |
| `related_changes` | Change records explaining a new constraint or why checks need repeating. |
| `depends_on` | Decisions this direction relies on. Set during inquiry, choice or an active review. Dependencies must be active before confirming a choice. Cycles and missing links stop the batch. |
| `library` | Current set of stable IDs for the [Library entries that influenced this decision](#trace-library-use). |

Use `based_on` for local evidence that supports a choice. Use objects with `topic`, `id` and numeric internal `revision`. The helper checks each revision. When a source changes, check the new version before confirming the direction. Use `artifacts` for a list of textual locators, including design files, repository paths, pull requests or releases. A reference grants no access to the original.

## Trace Library use

When authorized to save, include only entries you read that changed the framing, alternatives, choice or verification. A counterexample can matter as much as the option chosen. Keep search results and unused reading out of the record.

Use `library` for the current set of IDs. For a material contribution, explain it in the rationale or supply `library_notes` as in [Open and explore](#open-and-explore). This optional object maps IDs from the same update's `library` list to one line each. Name the relevant section, how it affected the decision and any material limit. Repeat the full current ID list when adding a note. Notes belong to the dated event and remain in the history if a later update changes the links.

New citations must resolve to indexed files in this installation. The brief lists current IDs and `--decision` shows the dated reasoning. Use `based_on` and `observed_in` for versioned project evidence. A Library entry cannot establish what happened locally.

The Helper fingerprints the Markdown of each newly supplied citation using SHA-256. An edit between preview and apply invalidates the preview. Repeating the full ID list preserves earlier fingerprints. Supply a new note for a previously cited entry when a new reading should replace its current fingerprint. The dated record keeps the fingerprints, rationale and notes. A fingerprint identifies the consulted text without keeping a private copy of the Library.

Use `brief museum --decision validity --check-library` to compare the current references. A result can be `unchanged`, `changed`, `unavailable` or `unversioned` for older records. A formatting change can also change the fingerprint. An ID points to the current edition of an entry. When relying on it again, [check the passage](../library-usage.md#judge-the-fit) against the recorded interpretation. If it changed or is missing, preserve the original rationale, flag the gap and reassess only the affected conclusion. Retrieval alone leaves the choice and history untouched.

## Reconsider a choice

A changed premise can affect several decisions. Changing cited evidence or putting a prerequisite under review, replacing it or retiring it flags dependent choices for review. The helper follows these links across decisions. Inspect the preview for downstream effects. Unanswered questions stay open. Check the reason and resolve prerequisites before confirming dependent choices.

To request reconsideration based on results, a changed audience or a designer's request, append a review. While investigating again, use `decision-update` with new assumptions, alternatives, criteria or a recommendation. The chosen direction and its implementation remain visible until explicitly changed.

```json
[
  {
    "kind": "review", "id": "publication-confirmation", "status": "needs-review",
    "who": "Designer", "why": "Some writers still missed the audience change."
  }
]
```

- **Retain** the direction with an `active` review, `who`, `why` and current revisions for all continuing evidence. Explicitly release obsolete premises as described below. Update `depends_on` if a prerequisite was replaced and `revisit` if the conditions have changed. Reassess downstream choices individually.
- **Replace** it with an authorized active decision under a new ID and `replaces` pointing to the earlier ID. Both files link to each other. The earlier choice becomes `superseded`.
- **Retire** an obsolete question or choice with a `retired` review, `who` and `why`. Retired and superseded records remain accessible with `--decision` and leave the current index.

Use `notes` and `next` for relevant context and follow-up. Keep the choice with the designer whenever they have retained it.

## Release an obsolete premise

When the direction still holds but its basis has changed, use an active review. Explain the change in `why`. List the exact previous references being removed in `release_evidence` and the complete remaining basis, including any replacements at their current revisions, in `based_on`. Include the affected topics in the brief. Use `based_on: []` only when releasing the entire prior basis. The Helper checks the difference and preserves the historical references.

```json
[
  {
    "kind": "review", "id": "publication-confirmation", "status": "active", "who": "Designer",
    "why": "The release policy now governs audience expansion. The prototype guide is obsolete.",
    "release_evidence": [{"topic":"design","id":"prototype-guide","revision":1}],
    "based_on": [{"topic":"business","id":"release-policy","revision":2}]
  }
]
```
