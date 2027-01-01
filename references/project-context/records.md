<img src="../../assets/logo_symbol.svg" alt="uxcortex" width="100">

# Project Context records

Run [project.py](../../scripts/project.py) with Python 3.9 or later. It uses the standard library. Replace `<skill-root>` with the absolute directory containing the installed `SKILL.md`. The examples use fictional projects.

## Start and read

```sh
python3 "<skill-root>/scripts/project.py" init museum --name "Museum tickets" --alias Tickets --goal "Help visitors choose an admission date."
python3 "<skill-root>/scripts/project.py" brief museum
```

The first `init` creates `~/.uxcortex/config.json`, a private `index.json` and the project under `projects/<id>/` in that home. An absolute `UXCORTEX_HOME` overrides the default for all commands. Use the same home across agents. Keep it outside the installed skill and Project Repositories.

Use [project maintenance](maintenance.md#manage-a-project) to update the goal. Keep project notes in `PROJECT.md` above the generated index. The index links to topic files, active or waiting tasks, current decisions and unresolved changes. The helper creates records only as needed. Keep IDs stable. Use lowercase letters, digits and hyphens.

The project header carries `format_version`. A missing version means format 1. Reads and previews leave formats 1, 2 and 3 in place. The next authorized update or binding change writes format 4. Use compatible versions of the Helpers across agents before upgrading. Stop on an unsupported version.

## Identify and link a project

```sh
python3 "<skill-root>/scripts/project.py" resolve "Tickets"
python3 "<skill-root>/scripts/project.py" link museum . --role storefront --scope apps/tickets
python3 "<skill-root>/scripts/project.py" resolve --path apps/tickets
```

Run `resolve` from the product directory, with an optional ID, display name or alias. It returns relevant IDs, names and matching signals. Follow the [selection rules](workflow.md#find-the-starting-point) before reading a brief.

| Signal | Interpretation |
| --- | --- |
| `origin-matched` at the linked root or `shared-history` | The checkout matches. The most specific scope wins. |
| `other-checkout`, `path-only` or `history-unconfirmed` | Confirm a candidate when the designer has not already identified it. |
| `origin-changed`, `origin-missing`, `git-root-changed` or `git-root-missing` | Explain the discrepancy and ask which project to use. |

Use `link` only for an authorized association. It records the Git root, role, normalized origin and a local commit when available. Without Git it records the supplied directory. Omit `--scope` for the whole repository or supply a directory relative to its root. A nested Git repository needs its own link. The helper leaves the product untouched.

If the designer explicitly authorizes replacing the binding at the same path and scope, repeat `link` with `--replace --base "$brief_revision"`. A new checkout can be added separately. Keep the confirmed project ID in the conversation even if the designer declines to save a link.

The heading and first JSON block in each `PROJECT.md` hold the display name, stable ID, aliases and repository links. Use [project maintenance](maintenance.md) to change the goal, edit aliases, remove a binding or archive a project. Lookup checks the matching headers against the index before opening a brief. Stop on disagreement and repair the index from verified headers.

## Choose the relevant context

Include only the topics that could affect the current decision. Cite a fact once in its primary topic and link to it from related records. Distinguish observations, constraints and hypotheses in the wording. A missing fact is an open question.

| Topic | What to retain locally | What to check at the source |
| --- | --- | --- |
| `business` | Intended outcomes, policies and success criteria | Current terms, definitions and dates |
| `audience` | People, tasks, abilities and circumstances | Who the evidence covers and who may be missing |
| `design` | Interaction conventions, content, components and rationale | The current design system and prototype revision |
| `engineering` | Supported platforms, dependencies and technical constraints | The product code, tests and release in question |
| `research` | Findings, methods, limitations and open questions | Study scope, dates and original evidence, without copying participant records |

## Save onboarding context

Use the [onboarding guide](onboarding.md) to decide what matters for this assignment. Save only authorized material. Keep the goal in `PROJECT.md` and the supporting accounts in the relevant topics. The brief can be reconstructed from these records.

| What you have | How to record it |
| --- | --- |
| Verified fact | Use `fact` for a claim checked against the cited source within its scope. |
| Report | Use `report` for what a person or team says. Identify the account without copying personal details. |
| Observation | Use `observation` for behavior you inspected directly. Name the version and conditions. |
| Hypothesis | Use `hypothesis` for a possible explanation or prediction. Attribute its origin and keep the uncertainty visible. |
| Constraint | Use `constraint` for a confirmed limit on the work. A suspected limit can remain a report or hypothesis. |
| Design decision | [Track a meaningful choice](decisions.md) from the open question through selection, implementation and evaluation. A known choice can be recorded directly. |
| Open question | Use the task's `question` and `next` for missing information or a pending action. For a paused intake without a task, use a task with the ID `onboarding`. |

The first five kinds share the same fields. Use a stable ID per account within a topic. Cite the source and revision. For a conversation, use its actual date or turn reference. For an inference, identify who proposed it and which material prompted it. A citation on a hypothesis identifies its origin.

For example, an idea can start with a report and a provisional interpretation. This fictional designer wants to understand a recurring difficulty before choosing a solution.

```json
[
  {"kind":"report","topic":"audience","id":"spending-recall","text":"Friends say they cannot account for their spending.","source":"Designer conversation","revision":"2026-12-01"},
  {"kind":"hypothesis","topic":"research","id":"interpretation","text":"People may struggle to interpret recorded purchases.","source":"Agent interpretation of the designer conversation","revision":"2026-12-01"},
  {"kind":"task","id":"onboarding","title":"Understand spending difficulties","status":"waiting","scope":"Understand the problem before selecting a solution.","progress":"Identified recall and interpretation as possible issues.","checks":"Only a secondhand account so far.","question":"What happened the last time someone reviewed a purchase?","next":"Ask for one recent example."}
]
```

For an existing product, keep conflicting accounts under separate IDs. For instance, store a support team's account as a `report` and the observed checkout behavior as an `observation`. Identify the release and audience for each. Put the discrepancy that affects the next decision in the task's `question`. If a new source verifies a claim, give the evidence its own ID. Preserve what the team originally believed.

Use `waiting` when the next move belongs to someone else and `active` when work can continue. On resumption, read the latest task snapshot and relevant topics. After an answer, record the update, omit the resolved question in the next snapshot and mark a finished task `done`. Earlier questions remain in the task history. Leave unrelated gaps for later.

## Save a milestone

Read the brief **before** starting work. Keep the JSON after the final `Revision ` prefix private and pass it back unchanged as one argument. Each revision covers the project header, goal, notes and selected files. Include existing files you will change or cite, including decisions to replace. For a new file, the first preview checks that it is still absent.

Extend a prior reading with `brief museum --base "$brief_revision" --task date-picker --topic business` when those records exist. Also use `--decision <id>` and `--change <id>` as needed. Save the returned revision. If a file changed, compare the current record with your earlier reading and reevaluate the work before preparing a fresh batch.

The following shell example starts with the empty museum project created above. Inspect the brief, then preview a JSON array on standard input. The preview shows the changes, including any automatic flags on dependent decisions.

```sh
helper="<skill-root>/scripts/project.py"
brief=$(python3 "$helper" brief museum)
printf '%s\n' "$brief"
brief_revision=${brief##*Revision }
batch=$(cat <<'JSON'
[
  {"kind":"fact","topic":"business","id":"validity","text":"A ticket covers one calendar day.","source":"Admission guide, section 2","revision":"v1"},
  {"kind":"task","id":"date-picker","title":"Compare date pickers","status":"waiting","scope":"Compare two options. The designer chooses.","progress":"Compared a calendar and a list.","artifact":"Prototype v2","checks":"Inspected keyboard order. No visitor sessions yet.","question":"Do visitors know the exact day?","next":"Ask the designer to choose a prototype to test."},
  {"kind":"decision","id":"show-validity","title":"Show ticket validity before payment","who":"Designer","why":"Visitors need to know when the ticket expires.","evidence":"Admission guide v1, section 2","based_on":[{"topic":"business","id":"validity","revision":1}],"revisit":"The museum introduces flexible tickets."},
  {"kind":"change","id":"late-hours","title":"New evening hours","status":"open","source":"Opening hours","revision":"v3","impact":"Last admission moved later.","recheck":"Check the time shown in both prototypes."}
]
JSON
)
preview=$(printf '%s\n' "$batch" | python3 "$helper" update museum --base "$brief_revision")
printf '%s\n' "$preview"
```

After checking the preview and confirming that the write is authorized, use the **preview** revision with the same batch. A change to the inputs, proposed records or automatic effects requires reconciliation and a new preview. Independent updates can proceed together. The helper rebuilds the generated index under the project lock.

```sh
preview_revision=${preview##*Revision }
printf '%s\n' "$batch" | python3 "$helper" update museum --base "$preview_revision" --apply
```

After applying that batch, resume with `python3 "<skill-root>/scripts/project.py" brief museum --task date-picker --topic business`. The brief shows the latest task entry. Its Markdown file preserves older updates. Read the decision and change files for the full reasoning.

## Update rules

Use one record per topic and ID for evidence, and one update per task, change or decision in a batch. Text fields are single lines of Markdown. In the example, `artifact`, `question` and `based_on` are optional. Keep task and change titles stable.

| Kind | What an update does |
| --- | --- |
| `task` | Appends a dated snapshot. Use `active`, `waiting` or `done`. Include the artifact revision when checks depend on it. |
| `decision` | [Open or extend a design question](decisions.md), select a direction on the same ID, or record an established choice directly. Use a new ID and `replaces` to change a choice. |
| `decision-update` | Record implementation progress, artifacts, expectations or measured outcomes without changing the choice. |
| `review` | Request a review or record the outcome of [reassessing a decision](#reassess-a-decision) with the responsible person or agent and rationale. |
| `change` | Records the effect of a new revision or constraint. Append a `resolved` snapshot with recheck results to close an `open` change. |
| [Topic records](#save-onboarding-context) | Store each sourced statement under `business`, `audience`, `design`, `engineering` or `research`. Keep the same kind, topic and ID when updating a source revision. |

## Import a revision

Extract only relevant information from material the designer has made available. Use source locators and real revisions. Preserve uncertainties and leave originals in place. An identical import makes no changes. For a new revision of any topic record provide the **last imported** values in `previous` so a local edit is visible as a conflict.

For a verified fact, check the revised source or a supplied excerpt before replacing the current wording. If the designer describes a change and the source is unavailable, preserve their account as a separate `report`. Record the discrepancy and the decision to recheck in a `change` when relevant. Keep the previous fact attributed to its original version until verification.

```json
[
  {"kind":"fact","topic":"business","id":"validity","text":"A ticket covers two consecutive days.","source":"Admission guide, section 2","revision":"v2","previous":{"text":"A ticket covers one calendar day.","source":"Admission guide, section 2","revision":"v1"}}
]
```

The string `revision` on a topic record identifies its source version. The numeric **Evidence revision** counts local versions of the same topic and ID. For a correction to the same source version, include the exact `previous` fields and a one-line `correction` explaining why the interpretation changed. A different source gets its own ID.

Read earlier versions on demand with `python3 "<skill-root>/scripts/project.py" history museum business validity`. Each entry preserves the wording, source version and recording date. An unknown date on an older record stays unknown. If a local edit conflicts with the archive or the baseline is unavailable, compare the accounts with the designer. Never invent a matching baseline or rewrite history to force an import.

## Reassess a decision

Use a list of objects in `based_on` with `topic`, `id` and the **numeric internal revision**. Each must match current evidence, including evidence recorded in the same batch. Preserve the prose `evidence` field for the reasoning. Free text alone cannot trigger automatic review.

When an item changes, the helper marks dependent choices `needs-review` and lists them in the brief. Unanswered questions remain open with a reminder to recheck the premise. Use `--decision` and the relevant `--topic` options to check the rationale, current evidence and what needs retesting. Compare previous revisions when relevant. Follow the [decision guide](decisions.md#reconsider-a-choice) for changes to other decisions and manual review requests.

- To retain the choice, record an `active` review that cites the current revisions of all continuing dependencies and [explicitly releases](decisions.md#release-an-obsolete-premise) any obsolete ones. This can also connect an older decision to evidence for the first time.
- To supersede it, create a new decision with `replaces`. The previous decision becomes `superseded`.
- To retire it, record a `retired` review without `based_on`. Retired and superseded decisions keep their history and leave the current brief.

For example, after the change to two days, an authorized review could retain the decision to display validity.

```json
[
  {"kind":"review","id":"show-validity","status":"active","who":"Designer","why":"Visitors still need the expiry date. Recheck both dates in the prototype.","based_on":[{"topic":"business","id":"validity","revision":2}]}
]
```

The script owns the index between the comments in `PROJECT.md`. Keep record markers and field labels intact. Write additional topic notes outside record markers. Standalone notes can always remain in Markdown.
