<img src="assets/logo_symbol.svg" alt="uxcortex" width="100">

# Architecture

You can use the [Design Library](library/disciplines/user-research.md) on its own. The [diagram](README.md#structure) also shows how an AI agent could use it to help with a single question or carry out a design task from exploration through implementation and review.

The Library, editorial policies, and [Git exclusion for local projects](.gitignore) are in place. The skills, automatic memory updates, and imports described below are planned.

### 01. Responsibilities

| Part | What it owns |
| --- | --- |
| [Design Manifesto](MANIFESTO.md) | Principles for making trade-offs and questioning decisions. |
| [Editorial policy](editorial/guidelines.md) | How to organize, attribute, link, and review shared knowledge. |
| Design Library · `library/` | Reusable knowledge, including theories, frameworks, and methods. Each method has one entry that designers and skills can consult. |
| Project Context · `projects/<id>/` | A local brief, relevant constraints, open work, and the history of one project. A project can start with a conversation. |
| Product repository | The product’s code, components, tokens, tests, and existing documentation. Keep original artifacts with the product. |
| Design Skills · `skills/<name>/SKILL.md` | Instructions for a particular task, including the inputs, permitted actions, expected result, and stopping conditions. |
| AI Agent | The host that selects and combines skills, uses the available tools, and checks the result against the designer’s request. |

### 02. Task and autonomy

Each design brief links to the [Design Manifesto](MANIFESTO.md) so any skill can consult it.

The designer sets the goal and delegates decisions and actions separately. In a partnership, the designer retains the choice of direction. With delegated curation, the agent can select a direction using the agreed criteria. Permission to choose, edit, publish, and share a lesson can vary independently.

| Request | What the agent should do | Where to stop |
| --- | --- | --- |
| “Challenge this price card.” | Identify assumptions, competing interpretations, and a question that could change the design. | Before redesigning the card. |
| “Explore two options. Implement the one I choose.” | Compare alternatives against the same criteria and wait for the designer’s choice. | After implementing and checking the chosen option. |
| “Choose the clearest option.” | Explain the trade-off and the strongest objection. Reject both if neither meets the requirements. | After recording the choice in the response. |
| “Choose, implement, and review the card locally.” | Select a direction, reuse the product’s components, test the change, and recheck any fixes. | At the verified local change, with outstanding questions identified. |

The agent can draw on design critique, curation, interface design, design engineering, usability review, and accessibility review as needed. A study question may require only a source and a concept. For a longer assignment, carry the goal, delegated scope, decisions, artifact revision, evidence, and open questions between steps. Recheck affected findings when the artifact changes.

### 03. Local project memory

Use one directory per project in the uxcortex checkout. Create records as needed. Each checkout has its own local history.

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

The planned project context skill will prepare a brief for the selected project and record authorized updates from other skills. On resumption, check the current request and the sources that matter to it. Past permissions apply only to the assignment that granted them. Future imports should identify the source and revision, skip duplicates, and surface conflicts with local edits before updating a fact.

Git ignores `/projects/` by default. Keep local records out of commits, shared indexes, skill packages, and test fixtures. Avoid force-adding them. Git ignore rules do not control what an AI host can read or transmit.

### 04. Evidence and review

A designer, an agent, or both can review a deliverable. Record what was inspected, what was tested, and what remains uncertain. For example, a screenshot can show two price labels. A browser can reveal whether either label disappears at a narrower width. Finding out which price a shopper expects to pay requires [observing the task](library/methods/usability-testing.md).

The planned design review skill will consult the Manifesto and cite a principle when it helps explain a finding or a trade-off. For example, if a form clears every field after one invalid entry, [principle 10](MANIFESTO.md#10-design-should-forgive-mistakes) supports keeping valid answers so the person can correct just the error.

Project decisions stay local. A designer may delegate the selection of reusable insights. Sharing one requires separate authorization and a draft that stands on its own without private material. Only a person can [mark a Library entry as reviewed](editorial/review-policy.md#01-responsibility-for-review).
