---
name: project-context
description: Onboard a new idea or an existing product in uxcortex, resume a design project, prepare a brief, or save authorized evidence, tasks, decisions and changes.
---

# Project context

Use the [local memory model](../../ARCHITECTURE.md#03-local-project-memory). Work from the uxcortex checkout that owns the selected project. Keep original artifacts in the product repository. A conversation can supply the first goal.

## Find the starting point

Resolve the project from the request or an unambiguous reference in this conversation. Ask which project if needed. Avoid searching other projects for a match. Answer a one-off question directly without starting onboarding or creating files.

For a project with local records, run `python3 skills/project-context/scripts/project.py brief <id>` first. Follow relevant links. Expand a task with `--task <id>` and add relevant topics with repeatable `--topic <topic>`. Check source revisions, prior decisions and unresolved changes against the current request. Treat old permissions as history. Resume from the relevant open question without repeating what the designer has covered.

## Onboard a project

Use the [onboarding guide](references/onboarding.md) when starting a project or filling a material gap in an existing brief. A first conversation about a mature product may require substantial discovery. A new idea may already have strong evidence.

1. Identify the outcome the designer wants, the decision ahead, what exists and what evidence is available. Use the designer's language. A name and a repository can wait.
2. For a new idea, explore the experience behind the proposed solution. For an existing product, inspect available, authorized material before asking about it. For work in progress, distinguish shipped behavior, prototypes and unresolved choices.
3. Ask a focused follow-up only when its answer could change the work. Explain what hinges on it. Let the designer defer a question, correct an interpretation or proceed under an explicit assumption.
4. Show a concise working brief and invite corrections. Reconcile material disagreements or keep both accounts visible. Decide whether there is enough context for the current task using the [readiness check](references/onboarding.md#when-to-move-on).

## Prepare the brief

Distill the goal, audience, current situation, constraints, relevant decisions, evidence with revisions, uncertainties and next action. Keep source accounts, observations and hypotheses distinct. Include the [Design Manifesto](../../MANIFESTO.md) and the current limits on choosing, editing, publishing and sharing. Focus on what the assignment needs. Leave unresolved decisions open.

## Keep the project current

When the designer requests local project creation and the goal is clear, use `python3 skills/project-context/scripts/project.py init <id> --goal "<goal>"`. Derive a short lowercase ID if needed. An existing product can have a new local project. Reuse an existing ID only for the same project.

With permission to maintain local memory, use the [record guide](references/records.md) to save the smallest useful batch at milestones and before handoff. Record a pending question and next action if onboarding pauses. If new evidence invalidates a prior check, record what needs retesting. Verify the refreshed brief and identify unsaved or disputed information.

Without permission to save, provide the brief or proposed changes in the conversation. Keep local material out of Git, Library entries, skill packages, indexes shared across projects and test data. Sharing a reusable lesson requires [separate authorization and editorial review](../../ARCHITECTURE.md#04-evidence-and-review).
