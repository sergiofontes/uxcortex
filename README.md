<img src="https://img.shields.io/badge/in%20progress-1e1e1e" alt="In progress" />
<img src="assets/logo.svg" alt="uxcortex" width="400">

### A design library and AI partner that helps you sharpen your judgment and get more done. Grounded in design theory and practice, it challenges assumptions, explores alternatives, and works alongside you from discovery to implementation.

## Manifesto

The [Manifesto](MANIFESTO.md) reflects convictions about what good design should do for people. Its eleven principles guide what we design, how we work, and what we prioritize when goals conflict. [Read it](MANIFESTO.md)

## Structure

The **Library** connects design concepts, methods, and patterns to their sources. Designers can consult it directly and reuse that knowledge across projects. The **Manifesto** guides design decisions and shapes the **Editorial Policy** for writing and reviewing Library entries.

Designers install [uxcortex](SKILL.md) as a single Agent Skill. The **AI Agent** uses the [Skills catalog](references/catalog.md) to select workflows for the task. [Design Reasoning](references/design-reasoning/workflow.md) guides when to question an assumption, recommend a direction or act on the Designer’s behalf. [Design Review](references/design-review/workflow.md) examines existing work and identifies what to verify. [Project Context](references/project-context/workflow.md) keeps the brief, evidence and decisions in `~/.uxcortex/` so agents with access to the same directory can resume work from any linked repository.

| Part | How it works with the others |
| --- | --- |
| **Designer** | Sets the goal and specifies what the agent may decide and what it may do. |
| [Manifesto](MANIFESTO.md) | Gives designers and agents shared principles for weighing trade-offs. |
| [Editorial Policy](editorial/guidelines.md) | Defines how contributors credit sources, connect related ideas, and verify Library entries. |
| [Library](library/README.md) | Helps designers and agents weigh [competing priorities](library/tensions/speed-or-deliberation.md) and find [patterns](library/patterns/review-before-commitment.md) and [methods](library/methods/usability-testing.md) that fit the task. |
| **Project Repository** | Holds the code, components, tests, and original evidence that Project Context references. |
| [Project Context](ARCHITECTURE.md#03-local-project-memory) | Links the brief to tasks and evidence. Tracks [design decisions](references/project-context/decisions.md) from open questions through implementation, evaluation and review. |
| [Skills](references/catalog.md) | Follow a [common contract](references/skill-contract.md) that defines what each workflow needs, what it can change and how to verify and pass on its result. |
| [AI Agent](ARCHITECTURE.md#02-task-and-autonomy) | Combines the selected workflow with the Library and Project Context within the scope the designer sets. |
| [Review](ARCHITECTURE.md#04-evidence-and-review) | The designer, the agent, or both assess the deliverable. [Design Review](references/design-review/workflow.md) connects each finding to evidence and a check. Decisions stay local. Sharing a lesson with the Library requires the designer’s permission. |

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
