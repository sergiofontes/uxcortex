<img src="https://img.shields.io/badge/in%20progress-1e1e1e" alt="In progress" />
<img src="assets/logo.svg" alt="uxcortex" width="400">

### A design library and AI partner that helps you sharpen your judgment and get more done. Grounded in design theory and practice, it challenges assumptions, explores alternatives, and works alongside you from discovery to implementation.

## Manifesto

The [Manifesto](MANIFESTO.md) reflects convictions about what good design should do for people. Its eleven principles guide what we design, how we work, and what we prioritize when goals conflict. [Read it](MANIFESTO.md)

## Structure

You and your **AI Agent** can draw on the **Library** for design knowledge and on [Project Context](references/project-context/workflow.md) for what you’ve learned about your product. Say you’re rethinking a confirmation step. The Library can help you weigh [the cost of interrupting people against the risk of a mistake](library/tensions/speed-or-deliberation.md). Project Context can remind you why you added that step and what happened when people tried it.

Sometimes a quick look through the Library is enough. If you’d like a second opinion, your agent can combine **Skills** as needed, using [Design Reasoning](references/design-reasoning/workflow.md) to question whether the prompt really prevents mistakes and [Design Review](references/design-review/workflow.md) to check how easily someone can recover from one.

We’re also planning [Skills for prototyping and front-end development](ARCHITECTURE.md#prototyping-and-front-end-development). You could ask your agent to build two interactive prototypes, one that asks for confirmation and another that lets people undo the action. Once you’ve tried both, you could have your agent implement the version you choose in your product’s codebase.

| Part | How it fits into your work |
| --- | --- |
| **Designer** | You set the goal and decide which choices and actions to delegate. |
| [AI Agent](ARCHITECTURE.md#02-task-and-autonomy) | Your agent draws on the Library and relevant project evidence to ask questions, recommend a direction, or carry out a choice. |
| [Skills](references/catalog.md) | You install [uxcortex](SKILL.md) as a single Agent Skill. Its specialized workflows share a [common contract](references/skill-contract.md) so one can pick up where another leaves off. |
| [Manifesto](MANIFESTO.md) | Its principles help you and your agent weigh competing goals. They also guide the Editorial Policy. |
| [Editorial Policy](editorial/guidelines.md) | Contributors follow it when they check sources, connect ideas, and review Library entries. |
| [Library](library/README.md) | You can follow a design concept to its sources, explore a [pattern](library/patterns/review-before-commitment.md), or find a [method](library/methods/usability-testing.md) to test it. |
| **Project Repository** | Your code, components, tests, and original evidence stay here. Project Context points back to them. |
| [Project Context](ARCHITECTURE.md#03-local-project-memory) | Your brief, evidence summaries, and [decisions](references/project-context/decisions.md) live in `~/.uxcortex/`. Agents with access to that directory can resume work from any linked repository. |
| [Review](ARCHITECTURE.md#04-evidence-and-review) | You can review the work yourself, delegate the review, or do it together. Lessons stay private unless you choose to share them with the Library. |

```mermaid
---
config:
  theme: base
  themeVariables:
    primaryColor: "#FFFFFF"
    primaryTextColor: "#000000"
    primaryBorderColor: "#000000"
    lineColor: "#000000"
    edgeLabelBackground: "#FFFFFF"
---
flowchart TD
    accTitle: How designers and AI agents use uxcortex
    accDescr: The designer consults the Library and sets the agent's scope. The agent uses the Manifesto, Library, Skills and Project Context to produce work for review.
    subgraph topLevel[" "]
        designer["Designer"]
        manifesto["Manifesto"]
        product["Project Repository"]
    end
    style topLevel fill:none,stroke:none

    designer --->|Consults| library["Library"]
    designer -->|Scope and autonomy| agent["AI Agent"]
    manifesto -.->|Guides| editorial["Editorial Policy"]
    editorial -->|Organizes| library
    manifesto -.->|Principles| agent
    library -->|References| agent
    product --->|Code and evidence| context["Project Context"]
    context <-->|Brief and decisions| agent
    skills["Skills"] -->|Task instructions| agent
    agent -->|Produces| result["Deliverable"]
    result --> review["Designer review"]
    result --> aiReview["AI review"]
    aiReview -.->|Findings| agent
    review -.->|Approved lessons| library

    classDef human fill:#000000,stroke:#000000,stroke-width:2px,color:#FFFFFF
    class designer,review human
    style agent fill:#9B111E,stroke:#9B111E,stroke-width:2px,color:#FFFFFF
    style manifesto stroke-width:2px
```

## Installation

Place the `uxcortex/` folder in a personal skills directory supported by your agent, with [SKILL.md](SKILL.md) at its root. Compatible agents can share one installation or use separate copies. The [Project Context helper](ARCHITECTURE.md#using-project-context) uses Python 3.9 or later and initializes local storage when you create your first project.

To verify the [Library index](editorial/linking-policy.md#regenerating-the-index) and package the latest commit, run these commands from the root of a clean checkout.

```sh
python3 scripts/library.py index --check &&
git archive --prefix=uxcortex/ --output=../uxcortex.zip HEAD \
  SKILL.md MANIFESTO.md ARCHITECTURE.md README.md LICENSE agents assets editorial library references scripts
```
