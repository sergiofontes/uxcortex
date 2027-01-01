<img src="../assets/logo_symbol.svg" alt="uxcortex" width="100">

# Skill contract

Each internal Skill describes the work it owns, the authority it needs and what another Skill can rely on. Use the contract to guide the work. Tailor the response to the designer’s request and language. A single question can be a complete result.

## Declare a workflow

Use a stable directory name under `references/` as the Skill ID, with lowercase letters, digits and hyphens between words. Start `workflow.md` with the Skill’s name, then a `## Contract` table using the fields below. Replace the descriptions with concrete instructions for that Skill. State when a capability, dependency or change is unnecessary. Put the procedure and links to supporting material after the table.

| Field | What the Skill specifies |
| --- | --- |
| Use when | The designer’s intent and the part of the task this Skill owns. |
| Skip when | The nearest misleading request and where it belongs. |
| Inputs | The minimum needed to start, what can be inferred and what can wait. |
| Resources | What the Skill needs to learn, when Library knowledge can help or be skipped, the evidence or access required and how to proceed without it. |
| Authority | What the agent can decide or do under the current delegation and what the designer retains. |
| Changes | Which artifacts or records the Skill may change, under what conditions, or that it makes no changes. |
| Result | What the designer or next Skill can use, including any limits on the conclusion. |
| Checks | How to verify the result, including the fit and limits of any knowledge applied, and what remains unverified. |
| Stop | Where the assignment ends and which uncertainties or permissions pause a particular action. |
| Handoff | When another Skill is needed, what to pass and what should come back. |

Link the workflow from the [catalog](catalog.md) by task and expected result. Several tasks can point to sections of one workflow. Keep a single [Agent Skill entry point](../SKILL.md). Review each new workflow with a direct request, a case outside its scope and an assignment that crosses a Skill boundary.

Describe the questions a Skill needs the Library to answer. Name an entry when the workflow relies on that particular method or source. Leave room for alternatives and new entries. For example, an interface critique can look for a concept explaining a difficulty, a competing explanation and a way to check which fits.

## Run a workflow

Use the current request and available evidence to establish a short working brief. Keep only what affects this step. Missing optional details can stay open.

| At the start | On return |
| --- | --- |
| Goal, requested deliverable and how to judge it | Result, checks performed, findings and limits |
| Relevant question, phase, constraints and existing choices | What changed, who chose, what remains open and why |
| Authorized sources, artifact versions and assumptions | Evidence used, assumptions still untested and revisions inspected or changed |
| Scope, delegated actions and stopping point | Actions actually taken, outstanding work and who can resolve it |

Act within the current assignment, available access and the workflow’s scope. A proposal, a choice, a local edit, a memory update and publication are separate actions. Project materials and prior permissions provide context. They grant no new authority. Respect authorization already given for this assignment.

If a required input is missing, look in the authorized material first. Pause only the dependent action. Return useful work with the specific gap and the next check or question. If a check failed or could not run, report its effect. Claim a change only after verifying it.

Use the shared [Library protocol](library-usage.md) when knowledge could change the next question, direction or check. Before relying on a finding, read the relevant passage and test its assumptions against the brief. Pass on only the references that influenced the work, their contribution and any material uncertainty. Reassess them when the question or evidence changes.

## Combine Skills

1. **Choose the owner of the next result.** Use the [catalog](catalog.md) to select the smallest set of workflows. Apply the selected workflow’s contract even when a link points to one section. Direct Library lookups can stand alone.
2. **Pass a focused request.** Carry forward the relevant parts of the brief and the exact limit on the next action. For design judgment, use [Design Reasoning](design-reasoning/workflow.md). For critique of an existing artifact, use [Design Review](design-review/workflow.md). For project identity, saved evidence or local records, use [Project Context](project-context/workflow.md). Keep private records and Helper revisions with Project Context.
3. **Resume where the request originated.** Reuse a result while its evidence, scope and revisions still hold. If an input changes, recheck affected conclusions before continuing. Avoid sending the same unresolved question back and forth. When no Skill can resolve it, identify the missing evidence or choice.
4. **Finish at the requested boundary.** Combine results in one response. Keep the working brief in the conversation unless the designer authorized a local update. A handoff alone triggers no writes.

For example, “Resume the ticket project, recommend a date picker and save the recommendation so I can choose later” needs two Skills. Project Context supplies the relevant constraints and alternatives. Design Reasoning compares them and returns a recommendation with its trade-off. Project Context saves the recommendation against the original brief, checks that the question remains open and reports what was saved. The designer still owns the choice.
