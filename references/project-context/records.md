# Project Context records

Run [project.py](../../scripts/project.py) with Python 3.9 or later. It uses the standard library. Replace `<skill-root>` with the absolute directory containing the installed `SKILL.md`. The examples use fictional projects.

## Start and read

```sh
python3 "<skill-root>/scripts/project.py" init museum --name "Museum tickets" --alias Tickets --goal "Help visitors choose an admission date."
python3 "<skill-root>/scripts/project.py" brief museum
```

The first `init` creates `~/.uxcortex/config.json`, a private `index.json` and the project under `projects/<id>/` in that home. An absolute `UXCORTEX_HOME` overrides the default for all commands. Use the same home across agents. Keep it outside the installed skill and product repositories.

Edit the goal and project notes in `PROJECT.md` above the generated index. The index links to topic files, active or waiting tasks, current decisions and unresolved changes. The helper creates records only as needed. Keep IDs stable. Use lowercase letters, digits and hyphens.

## Identify and link a project

```sh
python3 "<skill-root>/scripts/project.py" resolve "Tickets"
python3 "<skill-root>/scripts/project.py" link museum . --role storefront --scope apps/tickets
python3 "<skill-root>/scripts/project.py" resolve --path apps/tickets
```

Run `resolve` from the product directory, with an optional ID, display name or alias. It returns matching IDs and names only. Follow the [selection rules](workflow.md#find-the-starting-point) before reading a brief. A Git remote alone suggests a candidate. Confirm with the designer before saving a link to another checkout.

Use `link` only for an authorized association. It records the Git root and role, plus the normalized origin when available. Without Git it records the supplied directory. Omit `--scope` for the whole repository or supply a directory relative to its root. Repeat for other repositories. The helper leaves the product untouched.

The heading and first JSON block in each `PROJECT.md` hold the display name, stable ID, aliases and repository links. To correct a name, add an alias or remove an obsolete link, edit those fields with permission, preserve the ID and run `python3 "<skill-root>/scripts/project.py" reindex`. This explicitly rebuilds the private lookup index from the project headers, excluding briefs and evidence. Use it to repair a missing index as well.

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
| Decision | Use a `decision` record only for an actual choice. Include who made it, why and when to revisit it. |
| Open question | Use the relevant task's `question` and `next`. For a paused intake without a task, use a task with the ID `onboarding`. |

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

Send a JSON array to `update` on standard input. Running it without `--apply` previews the Markdown diff. Add `--apply` to the same command for an authorized write. A validation error or conflict stops the entire batch before any record is written. Use a quoted heredoc to keep the shell from interpreting values.

```sh
python3 "<skill-root>/scripts/project.py" update museum <<'JSON'
[
  {"kind":"fact","topic":"business","id":"validity","text":"A ticket covers one calendar day.","source":"Admission guide, section 2","revision":"v1"},
  {"kind":"task","id":"date-picker","title":"Compare date pickers","status":"waiting","scope":"Compare two options. The designer chooses.","progress":"Compared a calendar and a list.","artifact":"Prototype v2","checks":"Inspected keyboard order. No visitor sessions yet.","question":"Do visitors know the exact day?","next":"Ask the designer to choose a prototype to test."},
  {"kind":"decision","id":"show-validity","title":"Show ticket validity before payment","who":"Designer","why":"Visitors need to know when the ticket expires.","evidence":"Admission guide v1, section 2","revisit":"The museum introduces flexible tickets."},
  {"kind":"change","id":"late-hours","title":"New evening hours","status":"open","source":"Opening hours","revision":"v3","impact":"Last admission moved later.","recheck":"Check the time shown in both prototypes."}
]
JSON
```

After applying that batch, resume with `python3 "<skill-root>/scripts/project.py" brief museum --task date-picker --topic business`. The brief shows the latest task entry. Its Markdown file preserves older updates. Read the decision and change files for the full reasoning.

## Update rules

Use one record per ID and kind per batch. Text fields are single lines of Markdown. All fields in the example are required for their respective kinds except `artifact` and `question`. Keep task and change titles stable.

| Kind | What an update does |
| --- | --- |
| `task` | Appends a dated snapshot. Use `active`, `waiting` or `done`. Include the artifact revision when checks depend on it. |
| `decision` | Creates a decision. To replace one, use a new ID and add `"replaces":"show-validity"`. Both files link to each other. |
| `change` | Records the effect of a new revision or constraint. Append a `resolved` snapshot with recheck results to close an `open` change. |
| [Topic records](#save-onboarding-context) | Store each sourced statement under `business`, `audience`, `design`, `engineering` or `research`. Keep the same kind, topic and ID when updating a source revision. |

## Import a revision

Extract only relevant information from material the designer has made available. Use source locators and real revisions. Preserve uncertainties and leave originals in place. An identical import makes no changes. For a new revision of any topic record provide the **last imported** values in `previous` so a local edit is visible as a conflict.

```json
[
  {"kind":"fact","topic":"business","id":"validity","text":"A ticket covers two consecutive days.","source":"Admission guide, section 2","revision":"v2","previous":{"text":"A ticket covers one calendar day.","source":"Admission guide, section 2","revision":"v1"}}
]
```

If the baseline is unavailable, the source changed or the local wording differs, inspect the source and the local record together. Keep both accounts visible to the designer. Never manufacture a matching baseline to bypass a conflict. After an explicit resolution, reconcile the Markdown locally and record the impact as a change. Check which decisions and tests the new fact affects.

The script owns the index between the comments in `PROJECT.md`. Keep record markers and field labels intact. Write additional topic notes outside record markers. Standalone notes can always remain in Markdown.
