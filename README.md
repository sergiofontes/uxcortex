<img src="assets/logo.svg" alt="uxcortex" width="400">

A design library for designers and AI agents. Start with a [research question](library/concepts/research-questions.md), trace an idea to its source, or try a [usability test](library/methods/usability-testing.md).

## Manifesto

The [Manifesto](MANIFESTO.md) reflects the author’s convictions about what good design should do for people. Its eleven principles guide what we design, how we work, and what we prioritize when goals conflict. [Read it](MANIFESTO.md)

## Structure

You can [explore the Library](library/disciplines/user-research.md) directly. Its [editorial policy](editorial/guidelines.md) draws on the [Manifesto](MANIFESTO.md) to guide how we organize and review entries. In the [planned architecture](ARCHITECTURE.md), an AI agent follows the same principles and combines specialized skills with Library references and local project context. You decide when to delegate curation, implementation, or review.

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
    subgraph topLevel[" "]
        designer["Designer"]
        manifesto["Design Manifesto"]
    end
    style topLevel fill:none,stroke:none

    designer --->|Studies| library["Design Library"]
    designer -->|Sets scope and autonomy| agent["AI Agent"]
    manifesto -.->|Guides| editorial["Editorial policy"]
    editorial -->|Organizes| library
    manifesto -.-> agent
    library -->|Knowledge and methods| agent
    product["Product repository"] -->|Code and evidence| context["Project Context"]
    context <-->|Brief and decisions| agent
    agent -->|Selects and combines| skills["Design Skills"]
    skills --> result["Deliverable"]
    result --> review["Designer review"]
    result --> aiReview["AI review"]
    aiReview -.->|Findings| agent
    review -.->|Approved lessons| library

    classDef human fill:#000000,stroke:#000000,stroke-width:2px,color:#FFFFFF
    class designer,review human
    style agent fill:#9B111E,stroke:#9B111E,stroke-width:2px,color:#FFFFFF
    style manifesto stroke-width:2px
```
