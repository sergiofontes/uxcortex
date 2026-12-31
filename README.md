<img src="assets/logo.svg" alt="uxcortex" width="400">

A design library and AI partner that helps you sharpen your judgment and get more done. Grounded in design theory and practice, it challenges assumptions, explores alternatives, and works alongside you from discovery to implementation.

## Manifesto

The [Manifesto](MANIFESTO.md) reflects the author’s convictions about what good design should do for people. Its eleven principles guide what we design, how we work, and what we prioritize when goals conflict. [Read it](MANIFESTO.md)

## Structure

The **Design Library** connects design concepts, methods, and patterns to their sources. Designers can consult it directly and reuse that knowledge across projects. The **Design Manifesto** guides design decisions and shapes the **Editorial Policy** for writing and reviewing Library entries.

In the [planned architecture](ARCHITECTURE.md), the **AI Agent** combines knowledge from the Library with **Project Context**, a local record of one project’s goals, constraints, and decisions. The agent identifies the current design phase and selects **Design Skills** based on the task and the authority the designer has delegated.

| Part | How it works with the others |
| --- | --- |
| **Designer** | Sets the goal and specifies what the agent may decide and what it may do. |
| [Design Manifesto](MANIFESTO.md) | Gives designers and agents shared principles for weighing trade-offs. |
| [Editorial policy](editorial/guidelines.md) | Defines how contributors credit sources, connect related ideas, and verify Library entries. |
| [Design Library](library/disciplines/user-research.md) | Helps designers and agents weigh [competing priorities](library/tensions/speed-or-deliberation.md) and find [patterns](library/patterns/review-before-commitment.md) and [methods](library/methods/usability-testing.md) that fit the task. |
| **Product repository** | Holds the code, components, tests, and original evidence that Project Context references. |
| [Project Context](ARCHITECTURE.md#03-local-project-memory) | Links the brief and past decisions to supporting evidence and records when to reconsider them. |
| [Design Skills](ARCHITECTURE.md#recognizing-the-design-phase) | Define task instructions and stopping points. The planned `design-reasoning` skill helps the agent decide when to ask, recommend, or act. |
| [AI Agent](ARCHITECTURE.md#02-task-and-autonomy) | Uses skills to challenge assumptions, compare options, or implement a solution, then checks the result against the brief. |
| [Review](ARCHITECTURE.md#04-evidence-and-review) | The designer, the agent, or both assess the deliverable. Decisions stay local. Sharing a lesson with the Library requires the designer’s permission. |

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
    accDescr: The designer consults the Library and sets the agent's scope. The agent combines design principles, Library references, skills, and project context to produce work for review.
    subgraph topLevel[" "]
        designer["Designer"]
        manifesto["Design Manifesto"]
        product["Product repository"]
    end
    style topLevel fill:none,stroke:none

    designer --->|Consults| library["Design Library"]
    designer -->|Scope and autonomy| agent["AI Agent"]
    manifesto -.->|Guides| editorial["Editorial policy"]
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
