<img src="assets/logo_symbol.svg" alt="uxcortex" width="100">

# Architecture

The goal of uxcortex is to help designers decide what to build and turn those decisions into working interfaces. Designers install **[uxcortex](SKILL.md) as a single [Agent Skill](https://agentskills.io/specification)**. The agent selects specialized **[Skills](references/catalog.md)** by task. Each one has its own workflow and supporting material. Designers can also consult the [Library](library/README.md) directly.

[Design Reasoning](references/design-reasoning/workflow.md) guides how the agent helps with each design decision, on its own or alongside other Skills. [Project Context](references/project-context/workflow.md) helps designers start and resume work. It stores project memory in **`~/.uxcortex/`**, independently of the installed skill and the Project Repositories.

## 01. Responsibilities

| Part | What it owns |
| --- | --- |
| [Manifesto](MANIFESTO.md) | Principles for making trade-offs and questioning decisions. |
| [Editorial Policy](editorial/guidelines.md) | How to organize, attribute, link, and review shared knowledge. |
| Library · `library/` | Reusable knowledge, including theories, frameworks, and methods. Each method has one entry that designers and agents can consult. |
| uxcortex · [`SKILL.md`](SKILL.md) | The single entry point that directs the agent to the instructions and references needed for the request. |
| [Skills](references/catalog.md) · `references/` | Internal workflows with a [common contract](references/skill-contract.md) for inputs, permitted actions, results, verification and handoffs. |
| Helpers · `scripts/` | Build, search and verify the Library index, resolve project identities, prepare briefs, check records for conflicts and write authorized updates. |
| [Project Context](#03-local-project-memory) · `~/.uxcortex/projects/<id>/` | A local brief, relevant constraints, open work and the history of one project. A project can start with a conversation. |
| Project Repository | The product’s code, components, tokens, tests, and existing documentation. Keep original artifacts with the product. |
| AI Agent | The host that interprets the request, follows the skill’s instructions, uses the available tools and checks the result. |

### One portable Agent Skill

The **uxcortex Core** consists of the instructions, knowledge and scripts bundled inside the skill. The package has the same layout wherever it is installed.

```text
uxcortex/
├── SKILL.md
├── MANIFESTO.md
├── library/
│   ├── README.md
│   ├── index.json
│   └── … (entries by type)
├── editorial/
├── references/
│   ├── catalog.md
│   ├── library-usage.md
│   ├── skill-contract.md
│   ├── design-reasoning/
│   │   ├── workflow.md
│   │   ├── design-phases.md
│   │   ├── interventions.md
│   │   └── autonomy.md
│   ├── design-review/
│   │   └── workflow.md
│   └── project-context/
│       ├── workflow.md
│       ├── onboarding.md
│       ├── decisions.md
│       ├── maintenance.md
│       └── records.md
├── scripts/
│   ├── library.py
│   ├── library_index.py
│   ├── library_markdown.py
│   ├── library_metadata.py
│   ├── library_search.py
│   ├── project.py
│   ├── project_decisions.py
│   ├── project_evidence.py
│   ├── project_revisions.py
│   ├── project_inspection.py
│   ├── project_store.py
│   └── project_transaction.py
├── agents/
└── assets/
```

Each host discovers one `SKILL.md` in its skills directory. It describes how to select Skills and sets boundaries that apply to all of them. The [catalog](references/catalog.md) maps tasks to workflows and expected results. For example, resuming a project takes the agent to [Project Context](references/project-context/workflow.md). The agent opens the onboarding guide only if the brief has a material gap.

Resolve bundled resources relative to the installed skill. Keep host-specific setup outside the core so the same package can serve Codex, Claude Code, Antigravity and other compatible agents. The Project Repository needs no uxcortex files.

The host controls tool and file access. An agent that can read Markdown can consult the Library. To manage persistent records through the helper, it also needs Python and access to the selected memory directory. If storage is unavailable, work from the conversation and tell the designer which updates remain unsaved.

### Library index and backlinks

Markdown entries own the knowledge and declare relationships by stable ID. The [Library Helper](scripts/library.py) validates them and inverts each declared relationship once. It produces a [directory for readers](library/README.md) and a [structured index for agents](library/index.json) from the same data. Each entry links back to its own section in the directory. Changing a relationship updates the affected backlinks on the [next build](editorial/linking-policy.md#regenerating-the-index).

Both files ship with the Agent Skill and can be read offline without running the Helper. The shared index contains only Library data. The private project index in `~/.uxcortex/` has a separate lifecycle.

### Applying Library knowledge

Every Skill can use the shared [Library protocol](references/library-usage.md). Its contract identifies what the Skill needs to learn and how to check the result. [Design Reasoning](references/design-reasoning/workflow.md#select-knowledge-for-the-decision) uses the phase of each decision to guide discovery. For example, a tension can help compare alternatives, while a method helps check the outcome of the chosen design.

The AI Agent translates the need into search terms. The optional [Helper](scripts/library.py) reads the bundled index locally. `search` returns a small set of candidates by words, type or direct relationship. `show` returns one full index record. Neither operation writes files or reads Project Context. Agents can also navigate the Markdown directly.

The AI Agent checks the relevant passages against project evidence, looks for competing explanations and adapts the result to the designer's request. When saving is authorized, [Project Context](references/project-context/decisions.md#trace-library-use) can preserve the entry IDs and how they influenced the decision separately from local observations.

### Common Skill contract

Each Skill has a stable ID and a `references/<id>/workflow.md` file. Its opening [contract](references/skill-contract.md#declare-a-workflow) describes when to use or skip it, the inputs and resources it needs, its authority, possible changes, expected result, checks, stopping conditions and handoffs. The procedure that follows belongs to that Skill. Register a new Skill in the [catalog](references/catalog.md) when its workflow is ready.

When [combining Skills](references/skill-contract.md#combine-skills), the AI Agent carries a focused brief between steps. Each Skill returns the requested result, the checks it performed and any unresolved question. For example, Project Context can supply earlier alternatives to Design Reasoning and later save an authorized recommendation while leaving the decision open. Passing a result between Skills preserves the designer’s limits on choosing, editing, saving and sharing.

## 02. Task and autonomy

Each design brief links to the [Manifesto](MANIFESTO.md). The phase of each design question helps the agent judge what kind of help would be useful. The designer decides how much authority to delegate at any phase.

### Recognizing the design phase

When design judgment is needed, the agent uses [`design-reasoning`](references/design-reasoning/workflow.md) to identify the open decision, infer the design phase and [choose how to help](#choosing-how-to-help) before selecting a specialized workflow. New evidence or constraints can bring the agent back to that decision. A standalone design question needs no project memory.

The [design phase guide](references/design-reasoning/design-phases.md) connects the designer’s intent, evidence and prior choices to the next useful intervention. The agent can start in any phase. The same prototype can support exploration of different interactions, convergence on a direction or evaluation of an expected outcome.

| Phase | Open question | How the agent can help |
| --- | --- | --- |
| Discovery | What are people trying to do, and what gets in their way? | Surface assumptions, identify gaps in the evidence, and suggest what to investigate. |
| Definition | Which problem should we address? | Reframe the problem, clarify constraints, and propose criteria for success. |
| Exploration | What else could meet the need? | Develop distinct alternatives and show what each could teach us. |
| Convergence | Which direction best serves the goal? | Compare alternatives against the same criteria and explain who benefits and who bears the costs. |
| Execution | How should the chosen direction work in practice? | Implement the design, resolve details within scope, and flag conflicts with earlier decisions. |
| Evaluation | What happened when people used it? | Compare observations with expectations, identify remaining uncertainties, and revisit assumptions. |

Different decisions can be in different phases at the same time. While implementing a price card, the agent might discover that the total depends on a fee the team assumed was fixed. It can continue checking the layout while helping the designer define which price shoppers need before choosing a plan. On resumption, the agent checks each recorded phase against the current evidence and request.

### Decisions and actions

The designer sets the goal and delegates decisions and actions separately. [Autonomy](references/design-reasoning/autonomy.md) can vary within an assignment. In facilitation, collaboration and consultation, the designer retains the choice of direction. Delegated curation lets the agent choose using agreed criteria. Delegated execution lets it implement a chosen direction and resolve details within scope. Saving to Project Context, publishing and sharing a lesson each require their own authorization.

| Request | What the agent should do | Where to stop |
| --- | --- | --- |
| “Challenge this price card.” | Identify assumptions, competing interpretations, and a question that could change the design. | Before redesigning the card. |
| “Explore two options. Implement the one I choose.” | Compare alternatives against the same criteria and wait for the designer’s choice. | After implementing and checking the chosen option. |
| “Choose the clearest option.” | Explain the trade-off and the strongest objection. Reject both if neither meets the requirements. | After recording the choice in the response. |
| “Choose, implement, and review the card locally.” | Select a direction, reuse the product’s components, test the change, and recheck any fixes. | At the verified local change, with outstanding questions identified. |

### Prototyping and front-end development

The planned prototyping Skill will let the agent build interactive versions of a flow around a question the designer wants to explore. For example, when people remove an item from a list, would they rather confirm first or have a chance to undo the action?

The planned front-end development Skill will let the agent implement a chosen design in the Project Repository using the product’s existing components and conventions. If the designer chooses Undo, the agent could verify that restoring an item puts it back in its original position. The designer can request either task independently and decides when to change the product code.

### Choosing how to help

The agent selects [interventions](references/design-reasoning/interventions.md) independently of autonomy. It can challenge a premise during delegated work by checking the evidence and considering alternatives. Ask a focused question when reflection is the goal or when the designer’s answer would change the work and an authorized investigation cannot resolve the gap.

Within the delegated scope, weigh the evidence, impact, cost of reversal and clarity of the criteria. Resolve routine details directly. For consequential choices, explain the trade-off and what would change the conclusion. If a decision needs the designer, continue independent work and revisit the affected checks once the choice is settled.

For example, a request to remove a confirmation before publishing raises a [tension between speed and deliberation](library/tensions/speed-or-deliberation.md). In a critique, the agent might ask, “If a writer posts to the wrong audience, what can deleting the post undo?” With authority to choose and implement, the agent could remove confirmations for routine edits, keep a [review step](library/patterns/review-before-commitment.md) only when the audience expands, and check that writers can return to editing without losing work.

### Learning from decisions

[Design Reasoning](references/design-reasoning/workflow.md#help-the-designer-learn) helps the designer examine a failed prediction, recognize a recurring tension or identify when a delegated choice should change. A useful lesson describes the conditions where it holds and where it could fail. The agent can invite the designer to apply that distinction to a new case when reflection is the goal. A successful task alone cannot demonstrate growth in judgment. Project lessons stay with their evidence and carry no permanent assessment of the designer.

A future Library entry could document Rodrigo Silva’s *Design Automatizado* as a reference for questioning assumptions.

## 03. Local project memory

**uxcortex Home** is the designer’s personal data directory. The default is `~/.uxcortex/`. The optional `UXCORTEX_HOME` environment variable selects a different directory. Resolve this location independently of the working directory. Keep it outside the installation, Git working trees and linked product directories. Updating, reinstalling or removing the skill leaves the designer’s data intact.

```text
~/.uxcortex/
├── config.json
├── index.json
└── projects/
    └── <id>/
        ├── PROJECT.md
        ├── context/
        │   ├── BUSINESS.md
        │   ├── AUDIENCE.md
        │   ├── DESIGN.md
        │   ├── ENGINEERING.md
        │   └── RESEARCH.md
        ├── tasks/
        ├── decisions/
        ├── history/
        │   └── evidence/
        └── changes/
```

The first project initializes `config.json` as an empty object reserved for personal preferences. Later project creation preserves it. Each `PROJECT.md` is the source of truth for the project’s stable ID, display name, aliases and repository links. The helper can rebuild the private `index.json` from those fields. It contains only the metadata needed to find a project. Briefs, evidence summaries and decisions stay in the project directory.

Local agents with access to the same data directory can resume each other’s work, even when each has its own copy of the skill. For example, a designer could start a project in Codex and open the same brief in Claude Code. Both agents must check for intervening edits before saving. A remote session needs access to the same storage to see those records.

The identity block in each `PROJECT.md` records the storage format version separately from source versions and file revisions. A missing version means format 1. The helper reads formats 1, 2 and 3 in place and writes format 4 on the next authorized update or binding change. Earlier decisions retain their history. An unsupported version stops the operation. Update each installation that shares the data before writing in a newer format.

### Identify the project

A design project can exist before it has code, span several repositories or cover a specific directory in a monorepo. Each link records the repository’s role, local path and, when available, a normalized Git remote without credentials. An optional path scope identifies the relevant part of a shared repository.

1. Start with an explicit ID, name or alias from the designer, or the project already established in the conversation.
2. Check the working directory against the actual Git root and prefer the most specific matching scope. Nested repositories have separate identities. A local link with a matching origin supports resumption. For a repository without a known remote, a common ancestor with the saved commit can establish continuity.
3. Return only relevant names, IDs and signals. A path alone or a matching remote at a new location suggests a candidate. A changed or missing origin on a previously linked checkout is a conflict. Ask about uncertain or conflicting signals before opening private records. If no match exists, offer to link an existing project or start onboarding.

Confirming the project for a conversation leaves persistent bindings unchanged. Adding or replacing a link requires separate authorization. Identifying a project grants no additional access to its repositories. The current request and the host’s permissions determine what the agent may read, change or share.

Lookup verifies each matching header against the private index without opening the rest of the brief. A mismatch stops automatic resumption. [Maintenance operations](references/project-context/maintenance.md#manage-a-project) can edit names, aliases and goals, remove a binding, archive a project or restore it. A project keeps its stable ID. Archiving hides it from lookup and keeps it available read-only by explicit ID.

### Start and resume a project

Start with an idea, an existing product or a question about work in progress. For example, “Our museum already sells tickets online. Help me understand why visitors leave before they buy. Keep track of our decisions and what we still need to test.”

During [onboarding](references/project-context/onboarding.md), the agent explores the need behind a new idea or inspects available evidence about an existing product. It checks its understanding with the designer and keeps reports, observations and hypotheses distinct. Work can begin as soon as there is enough context for the next decision or investigation.

`PROJECT.md` points to open tasks, design questions, current choices and relevant sources. Topic files summarize the current state. A task records its scope, progress, checks and next action. A change record explains which earlier assumptions or checks need another look.

On resumption, read the selected project’s `PROJECT.md` and follow only the links relevant to the task. Check the current request and the revisions behind earlier findings. Past permissions apply only to the assignment that granted them.

For a large project, [search](references/project-context/maintenance.md#find-the-records-that-matter) by terms, type, feature, flow, audience, platform or artifact. Search scans only the selected project's local records. An artifact can lead to a decision directly or via a linked task. Age identifies candidates for source verification. A focused brief omits the global summary and can retrieve individual evidence items while retaining the topic revision.

### Design decision lifecycle

Keep [one dated history per design question](references/project-context/decisions.md) in `decisions/<id>.md`. Record choices whose consequences, uncertainty, cost of reversal or effect on other work justify preserving the reasoning. The designer can request a record at any point. A question can begin with a single line, or the designer can bring an established choice.

| Dimension | What it describes |
| --- | --- |
| Design phase | The work currently needed on this question. Infer it from the [decision at hand](#recognizing-the-design-phase) and record it when useful. |
| Decision status | An `open` question becomes `active` when an authorized choice is made. A choice can need review, be superseded or be retired. An unanswered question can also be retired. |
| Implementation | How far the product reflects the choice. Track `not-started`, `in-progress`, `partial` or `implemented` with relevant artifact revisions. |
| Evaluation | How observations compare with the prediction. A result can be pending, supported, contradicted or inconclusive. A correction can require a fresh comparison. |

During investigation and exploration, preserve useful constraints, assumptions, tensions, alternatives and criteria. Keep an agent recommendation open until the person or agent with authority chooses. Append the choice, rationale, accepted consequences, expected outcome and conditions for review. During evaluation, compare observed results with the expectation. A deployed choice can remain implemented while the designer reconsiders it.

Several tasks can investigate or implement a decision, and one task can involve several decisions. The decision owns its [links](references/project-context/decisions.md#connect-records) to tasks, changes, Library entries and prerequisites. Artifacts stay in their original locations. Prerequisite links form an acyclic graph. Replacing, retiring or questioning a prerequisite flags affected choices for individual review, including indirect dependents.

[Evaluate a prediction](references/project-context/decisions.md#evaluate-a-prediction) by comparing the intended result with observations and recording the lesson within its scope. A change to the current `observed_in` reference flags the evaluation as `needs-recheck`. A change to a premise in `based_on` flags the decision itself. An authorized review can explicitly release obsolete premises while preserving them in history.

The [Library contribution](references/project-context/decisions.md#trace-library-use) includes a stable ID, a fingerprint of the cited Markdown and, when relevant, a note about the passage and its influence. Changed citations invalidate a pending preview. On resumption, compare selected references with this installation. A change signals a need to inspect the passage before reuse. Historical decisions stay accessible when a source is unavailable.

### Record and import updates

At a milestone, the agent can save tasks, decisions, changes and [context records](references/project-context/records.md#save-onboarding-context) together. If onboarding pauses, the open task keeps the question and next action visible in `PROJECT.md`.

Each brief supplies content revisions for the selected records and the editable parts of `PROJECT.md`. The helper checks these revisions before previewing a batch. The preview binds the proposed updates and their effects to those inputs. Applying it checks the inputs and effects again under the project lock. The generated index is rebuilt from current records so unrelated updates can proceed independently. On conflict, the agent reconciles changes before proposing another update.

Multi-file updates write a private undo journal under a process lock before replacing records. A failed write triggers rollback. After abrupt termination, the Helper blocks reads and writes until authorized [recovery](references/project-context/maintenance.md#check-and-recover). Recovery checks every affected file before restoring the prior batch and stops on independent edits. A read-only check validates the project summary, evidence archives, links and outstanding review signals. The separate Home index can be rebuilt from canonical headers after an interrupted identity change.

For imports, the agent records the source, version and wording. The helper skips identical imports and checks replacements against the previous account. Each item has a stable topic and ID and a sequence of internal revisions. A correction can advance this sequence even when the source version stays the same. Topic files show the current account. The archive retains earlier versions and known recording dates.

Decisions can cite specific internal revisions through `based_on`. Updating evidence flags affected choices as `needs-review` in the same batch. Affected questions stay open with a prompt to recheck the premise. An authorized [reassessment](references/project-context/decisions.md#reconsider-a-choice) can retain the choice as `active`, replace it with a new decision or retire it. The original reasoning and reviews stay in the decision record. Only explicit references support automatic impact detection.

Keep private records out of commits, shared indexes, skill packages and test fixtures. A designer can authorize a [separate Library contribution](#04-evidence-and-review).

### Using Project Context

Run the [helper](scripts/project.py) with Python 3.9 or later. Replace `<skill-root>` with the installed `uxcortex/` directory. A project can start anywhere. Run `link` from the product directory to associate it with the project when authorized.

```sh
python3 "<skill-root>/scripts/project.py" init museum --name "Museum" --goal "Help visitors choose a ticket date."
python3 "<skill-root>/scripts/project.py" link museum . --role storefront
python3 "<skill-root>/scripts/project.py" resolve
python3 "<skill-root>/scripts/project.py" brief museum
```

The [selection rules](references/project-context/workflow.md#find-the-starting-point) distinguish confirmed matches from candidates and conflicts. The [record guide](references/project-context/records.md#identify-and-link-a-project) covers aliases, scopes and rebuilding the private index. The helper reads Git metadata locally when available. It never writes a binding file in the product.

Use `--task`, `--topic`, `--decision` and `--change` with `brief` to include the records needed for the task. The [update command](references/project-context/records.md#save-a-milestone) takes the original brief revision in `--base` for a preview and the preview revision in `--base` for an authorized `--apply`. The brief links to the Manifesto in the active installation.

Legacy checkout-local `projects/` directories remain private and untouched. The helper does not import them automatically.

## 04. Evidence and review

A designer, an agent, or both can review a deliverable. Record what was inspected, what was tested, and what remains uncertain. For example, a screenshot can show two price labels. A browser can reveal whether either label disappears at a narrower width. Finding out which price a shopper expects to pay requires [observing the task](library/methods/usability-testing.md).

[Design Review](references/design-review/workflow.md) inspects an existing artifact against a task, prioritizes consequences and pairs each material finding with a way to check it. Design Reasoning guides the intervention and Project Context supplies relevant prior choices when needed. Review alone leaves the product and memory unchanged. The workflow consults the Manifesto and cites a principle when it helps explain a finding or trade-off. For example, if a form clears every field after one invalid entry, [principle 10](MANIFESTO.md#10-design-should-forgive-mistakes) supports keeping valid answers so the person can correct just the error.

Project decisions stay local. A designer may delegate the selection of reusable insights. Sharing one requires separate authorization and a draft that stands on its own without private material. Only a person can [mark a Library entry as reviewed](editorial/review-policy.md#01-responsibility-for-review).
