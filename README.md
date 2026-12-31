<img src="https://img.shields.io/badge/in%20progress-1e1e1e" alt="In progress" />
<img src="assets/logo.svg" alt="uxcortex" width="400">

### A design library and AI partner that helps you sharpen your judgment and get more done. Grounded in design theory and practice, it challenges assumptions, explores alternatives, and works alongside you from discovery to implementation.

## Design Manifesto

The [Design Manifesto](MANIFESTO.md) reflects convictions about what good design should do for people. Its eleven principles guide what we design, how we work, and what we prioritize when goals conflict. [Read it](MANIFESTO.md)

## Structure

The **Design Library** connects design concepts, methods, and patterns to their sources. Designers can consult it directly and reuse that knowledge across projects. The **Design Manifesto** guides design decisions and shapes the **Editorial Policy** for writing and reviewing Design Library entries.

Designers install [uxcortex](SKILL.md) as a single Agent Skill. The **AI Agent** uses a [catalog of Design Skills](references/catalog.md) to find instructions for the task. The first workflow, `project-context`, helps the designer start or resume work. It saves **Project Context** in `~/.uxcortex/` so agents with access to the same directory can retrieve the brief, constraints and decisions from any linked repository.

| Part | How it works with the others |
| --- | --- |
| **Designer** | Sets the goal and specifies what the agent may decide and what it may do. |
| [Design Manifesto](MANIFESTO.md) | Gives designers and agents shared principles for weighing trade-offs. |
| [Editorial Policy](editorial/guidelines.md) | Defines how contributors credit sources, connect related ideas, and verify Design Library entries. |
| [Design Library](library/disciplines/user-research.md) | Helps designers and agents weigh [competing priorities](library/tensions/speed-or-deliberation.md) and find [patterns](library/patterns/review-before-commitment.md) and [methods](library/methods/usability-testing.md) that fit the task. |
| **Product repository** | Holds the code, components, tests, and original evidence that Project Context references. |
| [Project Context](ARCHITECTURE.md#03-local-project-memory) | Links the brief and past decisions to supporting evidence and records when to reconsider them. |
| [Design Skills](references/catalog.md) | Give the agent instructions and stopping points for specific tasks. Each workflow can be developed and reviewed independently. |
| [AI Agent](ARCHITECTURE.md#02-task-and-autonomy) | Combines the selected workflow with the Design Library and Project Context within the scope the designer sets. |
| [Review](ARCHITECTURE.md#04-evidence-and-review) | The designer, the agent, or both assess the deliverable. Decisions stay local. Sharing a lesson with the Design Library requires the designer’s permission. |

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
    accDescr: The designer consults the Design Library and sets the agent's scope. The agent uses the Design Manifesto, Design Library, Design Skills and Project Context to produce work for review.
    subgraph topLevel[" "]
        designer["Designer"]
        manifesto["Design Manifesto"]
        product["Product repository"]
    end
    style topLevel fill:none,stroke:none

    designer --->|Consults| library["Design Library"]
    designer -->|Scope and autonomy| agent["AI Agent"]
    manifesto -.->|Guides| editorial["Editorial Policy"]
    editorial -->|Organizes| library
    manifesto -.->|Principles| agent
    library -->|References| agent
    product --->|Code and evidence| context["Project Context"]
    context <-->|Brief and decisions| agent
    skills["Design Skills"] -->|Task instructions| agent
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

To package a committed version from the repository root, run

```sh
git archive --prefix=uxcortex/ --output=../uxcortex.zip HEAD \
  SKILL.md MANIFESTO.md ARCHITECTURE.md README.md LICENSE agents assets editorial library references scripts
```
