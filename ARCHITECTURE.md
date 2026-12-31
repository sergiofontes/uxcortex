<img src="assets/logo_symbol.svg" alt="uxcortex" width="100">

# Architecture

Designers install **[uxcortex](SKILL.md) as a single [Agent Skill](https://agentskills.io/specification)**. The agent selects specialized **[Design Skills](references/catalog.md)** by task. Each one has its own workflow and supporting material. Designers can also consult the [Design Library](library/disciplines/user-research.md) directly.

The first workflow, [Project Context](references/project-context/workflow.md), helps designers start and resume work. It stores project memory in **`~/.uxcortex/`**, independently of the installed skill and the product repositories.

### 01. Responsibilities

| Part | What it owns |
| --- | --- |
| [Design Manifesto](MANIFESTO.md) | Principles for making trade-offs and questioning decisions. |
| [Editorial Policy](editorial/guidelines.md) | How to organize, attribute, link, and review shared knowledge. |
| Design Library · `library/` | Reusable knowledge, including theories, frameworks, and methods. Each method has one entry that designers and agents can consult. |
| uxcortex · [`SKILL.md`](SKILL.md) | The single entry point that directs the agent to the instructions and references needed for the request. |
| [Design Skills](references/catalog.md) · `references/` | Internal instructions for specific tasks, including inputs, permitted actions, expected results and stopping conditions. |
| Local helpers · `scripts/` | Resolve project identities, prepare briefs, check records for conflicts and write authorized updates. |
| [Project Context](#03-local-project-memory) · `~/.uxcortex/projects/<id>/` | A local brief, relevant constraints, open work and the history of one project. A project can start with a conversation. |
| Product repository | The product’s code, components, tokens, tests, and existing documentation. Keep original artifacts with the product. |
| AI Agent | The host that interprets the request, follows the skill’s instructions, uses the available tools and checks the result. |

#### One portable Agent Skill

The **uxcortex Core** consists of the instructions, knowledge and scripts bundled inside the skill. The package has the same layout wherever it is installed.

```text
uxcortex/
├── SKILL.md
├── MANIFESTO.md
├── library/
├── editorial/
├── references/
│   ├── catalog.md
│   └── project-context/
│       ├── workflow.md
│       ├── onboarding.md
│       └── records.md
├── scripts/
│   ├── project.py
│   └── project_store.py
├── agents/
└── assets/
```

Each host discovers one `SKILL.md` in its skills directory. It describes how to select Design Skills and sets boundaries that apply to all of them. The [catalog](references/catalog.md) maps tasks to workflows and expected results. For example, resuming a project takes the agent to [Project Context](references/project-context/workflow.md). The agent opens the onboarding guide only if the brief has a material gap.

Each of the Design Skills has its own `references/<id>/` directory. Its `workflow.md` defines the inputs, actions, expected result and stopping conditions. Add a catalog entry and a workflow directory when a new specialization is ready. A task can involve several Design Skills. Pass along only the relevant evidence, decisions, permissions and open questions between steps.

Resolve bundled resources relative to the installed skill. Keep host-specific setup outside the core so the same package can serve Codex, Claude Code, Antigravity and other compatible agents. The product repository needs no uxcortex files.

The host controls tool and file access. An agent that can read Markdown can consult the Design Library. To manage persistent records through the helper, it also needs Python and access to the selected memory directory. If storage is unavailable, work from the conversation and tell the designer which updates remain unsaved.

### 02. Task and autonomy

Each design brief links to the [Design Manifesto](MANIFESTO.md). For each open decision, the design phase helps the agent judge what kind of help would be useful. The designer decides how much authority to delegate at any phase.

#### Recognizing the design phase

The planned `design-reasoning` instructions will help the agent identify the open decision, infer the design phase, and [choose how to help](#choosing-how-to-help) within the delegated scope. The agent will consult them before selecting a specialized workflow and whenever new evidence or constraints call an earlier decision into question.

Use the designer’s intent, the work so far, and the available evidence to recognize which question needs attention.

| Phase | Open question | How the agent can help |
| --- | --- | --- |
| Discovery | What are people trying to do, and what gets in their way? | Surface assumptions, identify gaps in the evidence, and suggest what to investigate. |
| Definition | Which problem should we address? | Reframe the problem, clarify constraints, and propose criteria for success. |
| Exploration | What else could meet the need? | Develop distinct alternatives and show what each could teach us. |
| Convergence | Which direction best serves the goal? | Compare alternatives against the same criteria and explain who benefits and who bears the costs. |
| Execution | How should the chosen direction work in practice? | Implement the design, resolve details within scope, and flag conflicts with earlier decisions. |
| Evaluation | What happened when people used it? | Compare observations with expectations, identify remaining uncertainties, and revisit assumptions. |

Different decisions can be in different phases at the same time. While implementing a price card, the agent might discover that the total depends on a fee the team assumed was fixed. That finding reopens the question of which price the shopper needs to see before choosing a plan.

#### Decisions and actions

The designer sets the goal and delegates decisions and actions separately. In a partnership, the designer retains the choice of direction. With delegated curation, the agent can select a direction using the agreed criteria. Permission to choose, edit, publish, and share a lesson can vary independently.

| Request | What the agent should do | Where to stop |
| --- | --- | --- |
| “Challenge this price card.” | Identify assumptions, competing interpretations, and a question that could change the design. | Before redesigning the card. |
| “Explore two options. Implement the one I choose.” | Compare alternatives against the same criteria and wait for the designer’s choice. | After implementing and checking the chosen option. |
| “Choose the clearest option.” | Explain the trade-off and the strongest objection. Reject both if neither meets the requirements. | After recording the choice in the response. |
| “Choose, implement, and review the card locally.” | Select a direction, reuse the product’s components, test the change, and recheck any fixes. | At the verified local change, with outstanding questions identified. |

#### Choosing how to help

At any phase, use the project evidence and relevant Design Library entries to identify competing priorities. Ask the designer a focused question when the answer could change the direction and the available evidence leaves it open. When the designer retains the choice, explain the alternatives and recommend a direction if useful. When the choice is delegated, apply the agreed criteria, explain the trade-off, and say what would change the decision.

For example, a request to remove a confirmation before publishing raises a [tension between speed and deliberation](library/tensions/speed-or-deliberation.md). In a critique, the agent might ask, “If a writer posts to the wrong audience, what can deleting the post undo?” With authority to choose and implement, the agent could remove confirmations for routine edits, keep a [review step](library/patterns/review-before-commitment.md) only when the audience expands, and check that writers can return to editing without losing work.

A future Design Library entry could document Rodrigo Silva’s *Design Automatizado* as a reference for questioning assumptions. The `design-reasoning` instructions would guide the agent in deciding when to draw on that approach.

The agent can combine design critique, curation, interface design, design engineering, usability review, and accessibility review as needed. For a longer assignment, carry the goal, delegated scope, decisions, artifact revision, evidence, and open questions between steps. Recheck affected findings when the artifact changes.

### 03. Local project memory

**uxcortex Home** is the designer’s personal data directory. The default is `~/.uxcortex/`. The optional `UXCORTEX_HOME` environment variable selects a different directory. Resolve this location independently of the installed skill and the current working directory. Updating, reinstalling or removing the skill leaves the designer’s data intact.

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
        └── changes/
```

The first project initializes `config.json` as an empty object reserved for personal preferences. Later project creation preserves it. Each `PROJECT.md` is the source of truth for the project’s stable ID, display name, aliases and repository links. The helper can rebuild the private `index.json` from those fields. It contains only the metadata needed to find a project. Briefs, evidence summaries and decisions stay in the project directory.

Local agents with access to the same data directory can resume each other’s work, even when each has its own copy of the skill. For example, a designer could start a project in Codex and open the same brief in Claude Code. Both agents must check for intervening edits before saving. A remote session needs access to the same storage to see those records.

#### Identify the project

A design project can exist before it has code, span several repositories or cover a specific directory in a monorepo. Each link records the repository’s role, local path and, when available, a normalized Git remote without credentials. An optional path scope identifies the relevant part of a shared repository.

1. Start with an explicit ID, name or alias from the designer, or the project already established in the conversation.
2. Use the working directory, repository root and relevant path scope to check the match or find a candidate. Prefer the most specific matching scope. A matching remote can help identify a moved repository or another checkout.
3. Return only relevant matches. If signals conflict or several projects fit, ask the designer before loading private records. If no match exists, offer to link an existing project or start onboarding.

Identifying a project grants no additional access to its repositories. The current request and the host’s permissions determine what the agent may read, change or share.

#### Start and resume a project

Start with an idea, an existing product or a question about work in progress. For example, “Our museum already sells tickets online. Help me understand why visitors leave before they buy. Keep track of our decisions and what we still need to test.”

During [onboarding](references/project-context/onboarding.md), the agent explores the need behind a new idea or inspects available evidence about an existing product. It checks its understanding with the designer and keeps reports, observations and hypotheses distinct. Work can begin as soon as there is enough context for the next decision or investigation.

`PROJECT.md` points to open tasks, current decisions and relevant sources. Topic files summarize the current state. A task records its scope, progress, checks and next action. A decision preserves who chose what, why and when to reconsider. Link its replacement if the choice changes. A change record explains which earlier assumptions or checks need another look.

On resumption, read the selected project’s `PROJECT.md` and follow only the links relevant to the task. Check the current request and the revisions behind earlier findings. Past permissions apply only to the assignment that granted them.

#### Record and import updates

At a milestone, the agent can save tasks, decisions, changes and [context records](references/project-context/records.md#save-onboarding-context) together. If onboarding pauses, the open task keeps the question and next action visible in `PROJECT.md`.

For imports, the agent extracts relevant information from the supplied source and records its revision. The helper skips identical records. A replacement must identify the previous source, revision and wording on file. If local edits conflict, the batch stops for reconciliation.

Keep private records out of commits, shared indexes, skill packages and test fixtures. A designer can authorize a [separate Design Library contribution](#04-evidence-and-review).

#### Using Project Context

Run the [helper](scripts/project.py) with Python 3.9 or later. Replace `<skill-root>` with the installed `uxcortex/` directory. A project can start anywhere. Run `link` from the product directory to associate it with the project when authorized.

```sh
python3 "<skill-root>/scripts/project.py" init museum --name "Museum" --goal "Help visitors choose a ticket date."
python3 "<skill-root>/scripts/project.py" link museum . --role storefront
python3 "<skill-root>/scripts/project.py" resolve
python3 "<skill-root>/scripts/project.py" brief museum
```

The [selection rules](references/project-context/workflow.md#find-the-starting-point) distinguish confirmed matches from candidates and conflicts. The [record guide](references/project-context/records.md#identify-and-link-a-project) covers aliases, scopes and rebuilding the private index. The helper reads Git metadata locally when available. It never writes a binding file in the product.

Use `--task <id>` or `--topic research` with `brief` to include the latest task update or relevant evidence. The [update command](references/project-context/records.md#save-a-milestone) previews a batch by default. With `--apply`, it writes the records and refreshes `PROJECT.md`. The brief links to the Design Manifesto in the active installation.

Legacy checkout-local `projects/` directories remain private and untouched. The helper does not import them automatically.

### 04. Evidence and review

A designer, an agent, or both can review a deliverable. Record what was inspected, what was tested, and what remains uncertain. For example, a screenshot can show two price labels. A browser can reveal whether either label disappears at a narrower width. Finding out which price a shopper expects to pay requires [observing the task](library/methods/usability-testing.md).

The planned design review workflow will consult the Design Manifesto and cite a principle when it helps explain a finding or a trade-off. For example, if a form clears every field after one invalid entry, [principle 10](MANIFESTO.md#10-design-should-forgive-mistakes) supports keeping valid answers so the person can correct just the error.

Project decisions stay local. A designer may delegate the selection of reusable insights. Sharing one requires separate authorization and a draft that stands on its own without private material. Only a person can [mark a Design Library entry as reviewed](editorial/review-policy.md#01-responsibility-for-review).
