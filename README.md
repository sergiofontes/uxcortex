<img src="logo.svg" alt="uxcortex" width="400">

A design library and AI partner that helps you sharpen your judgment and get more done. Grounded in design theory and practice, it challenges assumptions, explores alternatives, and works alongside you from discovery to implementation.

[Read the design manifesto](MANIFESTO.md)

## Planned repository structure

The manifesto guides the library’s editorial policy and the framework’s design methods. The skill applies those methods within the scope you set. Product data and decisions stay in your repository. You choose which insights to share with the library.

```mermaid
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

    classDef human fill:#FDE68A,stroke:#B45309,stroke-width:2px,color:#451A03
    class designer,review human
    style manifesto stroke-width:2px
```
