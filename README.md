<img src="assets/logo.svg" alt="uxcortex" width="400">

A design library and AI partner that helps you sharpen your judgment and get more done. Grounded in design theory and practice, it challenges assumptions, explores alternatives, and works alongside you from discovery to implementation.

## Manifesto

The [Manifesto](MANIFESTO.md) reflects the author’s convictions about what good design should do for people. Its eleven principles guide what we design, how we work, and what we prioritize when goals conflict. [Read it](MANIFESTO.md)

## Structure

Both the Library’s editorial policy and the Framework’s design methods draw on the [Manifesto](MANIFESTO.md). The Skill applies those methods within the scope you set. Product data and decisions stay in your repository. You choose which insights to share with the library.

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
    designer -->|Sets the task and scope| skill["Design Skill"]
    manifesto -.->|Guides| editorial["Editorial policy"]
    editorial -->|Organizes| library
    library -->|Informs| framework["Design Framework"]
    manifesto -->|Guides| framework
    framework -->|Methods and criteria| skill
    product["Product repository"] -->|Evidence and constraints| skill
    skill --> result["Deliverable"]
    result --> review["Designer review"]
    review -->|Selected insights| library

    classDef human fill:#000000,stroke:#000000,stroke-width:2px,color:#FFFFFF
    class designer,review human
    style manifesto stroke-width:2px
```
