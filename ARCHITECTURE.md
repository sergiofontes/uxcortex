<img src="assets/logo_symbol.svg" alt="uxcortex" width="100">

# Architecture

You can use the [Design Library](library/disciplines/user-research.md) on its own. The [diagram](README.md#structure) also shows how an AI agent could use it to help with a single question or carry out a design task from exploration through implementation and review.

The Library, editorial policies, and [project-context skill](skills/project-context/SKILL.md) are available in this checkout. The other design skills described below are planned.

### 01. Responsibilities

| Part | What it owns |
| --- | --- |
| [Design Manifesto](MANIFESTO.md) | Principles for making trade-offs and questioning decisions. |
| [Editorial policy](editorial/guidelines.md) | How to organize, attribute, link, and review shared knowledge. |
| Design Library · `library/` | Reusable knowledge, including theories, frameworks, and methods. Each method has one entry that designers and skills can consult. |
| [Project Context](skills/project-context/SKILL.md) · `projects/<id>/` | A local brief, relevant constraints, open work, and the history of one project. A project can start with a conversation. |
| Product repository | The product’s code, components, tokens, tests, and existing documentation. Keep original artifacts with the product. |
| Design Skills · `skills/<name>/SKILL.md` | Instructions for a particular task, including the inputs, permitted actions, expected result, and stopping conditions. |
| AI Agent | The host that identifies the decision at hand, selects and combines skills, uses the available tools, and checks the result against the designer’s request. |

### 02. Task and autonomy

Each design brief links to the [Design Manifesto](MANIFESTO.md) so any skill can consult it. For each open decision, the design phase helps the agent judge what kind of help would be useful. The designer decides how much authority to delegate at any phase.

#### Recognizing the design phase

The planned `design-reasoning` skill (`skills/design-reasoning/SKILL.md`) will help the agent identify the open decision, infer the design phase, and [choose how to help](#choosing-how-to-help) within the delegated scope. The agent will use it before selecting specialized skills and whenever new evidence or constraints call an earlier decision into question.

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

At any phase, use the project evidence and relevant Library entries to identify competing priorities. Ask the designer a focused question when the answer could change the direction and the available evidence leaves it open. When the designer retains the choice, explain the alternatives and recommend a direction if useful. When the choice is delegated, apply the agreed criteria, explain the trade-off, and say what would change the decision.

For example, a request to remove a confirmation before publishing raises a [tension between speed and deliberation](library/tensions/speed-or-deliberation.md). In a critique, the agent might ask, “If a writer posts to the wrong audience, what can deleting the post undo?” With authority to choose and implement, the agent could remove confirmations for routine edits, keep a [review step](library/patterns/review-before-commitment.md) only when the audience expands, and check that writers can return to editing without losing work.

A future Library entry could document Rodrigo Silva’s *Design Automatizado* as a reference for questioning assumptions. The `design-reasoning` skill would guide the agent in deciding when to draw on that approach.

The agent can combine design critique, curation, interface design, design engineering, usability review, and accessibility review as needed. A study question may require only a source and a concept. For a longer assignment, carry the goal, delegated scope, decisions, artifact revision, evidence, and open questions between steps. Recheck affected findings when the artifact changes.

### 03. Local project memory

Start with an idea, an existing product or a question about work in progress. For example, “Our museum already sells tickets online. Help me understand why visitors leave before they buy. Keep track of our decisions and what we still need to test.”

An agent that reads [AGENTS.md](AGENTS.md) can use the [project-context skill](skills/project-context/SKILL.md) to create one directory per project in this checkout, prepare a brief, and record authorized updates. The agent can also work from the conversation alone.

During [onboarding](skills/project-context/references/onboarding.md), the agent explores the need behind a new idea or inspects available evidence about an existing product. It checks its understanding with the designer and keeps reports, observations and hypotheses distinct. Work can begin as soon as there is enough context for the next decision or investigation.

```text
projects/<id>/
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

`PROJECT.md` points to active tasks, current decisions, and the sources of relevant facts. Topic files summarize the current state. A task records its scope, progress, checks, and next action. A decision preserves who chose what, why, and when to reconsider. Link its replacement if the choice changes. A change record explains which earlier assumptions or checks need another look.

#### Start and resume a project

The agent uses a [local helper](skills/project-context/scripts/project.py) that you can also run with Python 3.9 or later from the checkout root. These commands create a project and read its brief.

```sh
python3 skills/project-context/scripts/project.py init museum --name "Museum" --goal "Help visitors choose a ticket date."
python3 skills/project-context/scripts/project.py brief museum
```

The helper creates topic files as needed. Add `--task <id>` or `--topic research` to the brief command to include the latest task update or relevant evidence. On resumption, check the current request and the sources that matter to it. Past permissions apply only to the assignment that granted them.

#### Record and import updates

At a milestone, the agent can save tasks, decisions, changes and [context records](skills/project-context/references/records.md#save-onboarding-context) together. If onboarding pauses, the open task keeps the question and next action visible in the project index. The `update` command previews a batch by default. With `--apply`, it writes the records and refreshes the index.

For imports, the agent extracts relevant information from the supplied source and records its revision. The helper skips identical records. A replacement must identify the previous source, revision and wording on file. If local edits conflict, the batch stops for reconciliation. Each checkout keeps its own history.

Git ignores `/projects/` by default. Keep local records out of commits, shared indexes, skill packages, and test fixtures. Avoid force-adding them. Git ignore rules do not control what an AI host can read or transmit.

### 04. Evidence and review

A designer, an agent, or both can review a deliverable. Record what was inspected, what was tested, and what remains uncertain. For example, a screenshot can show two price labels. A browser can reveal whether either label disappears at a narrower width. Finding out which price a shopper expects to pay requires [observing the task](library/methods/usability-testing.md).

The planned design review skill will consult the Manifesto and cite a principle when it helps explain a finding or a trade-off. For example, if a form clears every field after one invalid entry, [principle 10](MANIFESTO.md#10-design-should-forgive-mistakes) supports keeping valid answers so the person can correct just the error.

Project decisions stay local. A designer may delegate the selection of reusable insights. Sharing one requires separate authorization and a draft that stands on its own without private material. Only a person can [mark a Library entry as reviewed](editorial/review-policy.md#01-responsibility-for-review).
