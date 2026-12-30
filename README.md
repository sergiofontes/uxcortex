<img src="logo.svg" alt="uxcortex" width="400">

A design library and AI partner that helps you sharpen your judgment and get more done. Grounded in design theory and practice, it challenges assumptions, explores alternatives, and works alongside you from discovery to implementation.

[Read the Design Manifesto](MANIFESTO.md)

<details>
<summary>Planned repository structure</summary>

```mermaid
flowchart TD
    designer["Designer"] -->|Studies| library["Design Library<br/>library/"]
    designer -->|Sets the task and scope| skill["Design Skill<br/>SKILL.md"]
    editorial["Editorial policy<br/>editorial/"] -->|Organizes| library
    library -->|Informs| framework["Design Framework<br/>framework/"]
    manifesto["Design Manifesto<br/>MANIFESTO.md"] --->|Guides| framework
    framework -->|Methods and criteria| skill
    product["Product repository"] -->|Evidence and constraints| skill
    skill --> result["Deliverable"]
    result --> review["Designer review"]
    review -->|Selected insights| library

    classDef human fill:#FDE68A,stroke:#B45309,stroke-width:2px,color:#451A03
    class designer,review human
```

Product data and decisions stay in the product repository. The designer chooses which insights to share with the library.

</details>
