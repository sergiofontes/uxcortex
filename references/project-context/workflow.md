<img src="../../assets/logo_symbol.svg" alt="uxcortex" width="100">

# Project Context

## Contract

| Field | Project Context |
| --- | --- |
| Use when | Identify, onboard or resume a project, retrieve a brief or decision history, link a repository or maintain local records. |
| Skip when | For a standalone design question that needs no project memory, use [Design Reasoning](../design-reasoning/workflow.md) directly. |
| Inputs | A goal can start onboarding. Use a name, ID or repository signal to find existing work. Establish the project before opening private records. |
| Resources | Use the conversation, authorized evidence and [Helpers](../../scripts/project.py). Retrieve existing rationale without searching the Library. Consult cited entries when checking whether their reasoning still applies. Work from supplied context if storage is unavailable. |
| Authority | Read the selected project within scope. Establish separate authority for creating a project, saving records and linking or replacing a repository binding. |
| Changes | Write only authorized updates in the local memory directory. Keep original artifacts in the Project Repository. |
| Result | Return the requested identity, brief, history or verified update with unresolved questions and the next action when relevant. |
| Checks | Check project identity and evidence revisions. Keep Library contributions distinct from local observations. Verify cited IDs, the preview and the refreshed brief for authorized updates. Flag unsaved work. |
| Stop | Stop at the requested result. Pause private reads on uncertain identity and writes on conflicts, missing permission or unsupported formats. |
| Handoff | Supply only the relevant brief to [Design Reasoning](../design-reasoning/workflow.md) when a choice needs judgment. Preserve the distinction between a recommendation and an authorized choice on return. |

## Access local memory

Follow the [local memory model](../../ARCHITECTURE.md#03-local-project-memory) and the [common contract](../skill-contract.md#combine-skills) when other Skills need context. Keep Helper revisions in this workflow for the duration of the assignment.

Run [project.py](../../scripts/project.py) with Python 3.9 or later. Replace `<skill-root>` with the absolute directory containing the installed `SKILL.md`. Stay in the product's working directory. The helper uses `~/.uxcortex/` or the designer's absolute `UXCORTEX_HOME` override. If Python or storage is unavailable, continue in the conversation and say what remains unsaved.

## Find the starting point

For a new idea without prior work, go straight to onboarding. To resume or check for a project, run `python3 "<skill-root>/scripts/project.py" resolve`. Pass the designer's project ID, name or alias as an argument when known, including a project established in this conversation. Use `--path <directory>` for a specific product or monorepo directory. Avoid searching other projects.

- For `match`, use the returned ID. For `candidate`, explain the tentative match and confirm the project before opening a brief.
- For `ambiguous` or `conflict`, use the returned signals to explain the uncertainty. Show only relevant names and IDs. Wait for the designer's choice before reading private records.
- For `unmatched`, offer to identify an existing project by name or start onboarding. A repository link is optional and requires authorization.

Choosing the project for this conversation leaves the binding unchanged. Save or replace a [repository link](records.md#identify-and-link-a-project) only when authorized.

Run `python3 "<skill-root>/scripts/project.py" brief <id>` for the selected project. Keep the final `Revision` value for this assignment. Expand relevant records using repeatable `--task`, `--decision`, `--change` and `--topic` options. Pass the prior value with `--base` when expanding a brief. This keeps the revisions of all records used in the work.

Check source revisions, prior decisions and unresolved changes against the current request. Treat old permissions as history. If an affected decision needs review, explain what changed and [assess its impact](decisions.md#reconsider-a-choice) before relying on it. Resume from the relevant open question without repeating what the designer has covered.

## Manage and inspect a project

Use the [maintenance and search guide](maintenance.md) for focused retrieval, checking a project, recovering interrupted writes, editing identity or goals, removing links, archiving and restoring. Verify the selected ID before inspecting records. For an archived project use the explicit ID and confirm the designer wants it restored before resuming writes.

For large projects find relevant items first, then open a focused brief with the selected IDs. Search results are leads. Keep the brief revisions for any later update. When the work depends on an earlier Library contribution, request a citation comparison and inspect changed passages.

## Onboard a project

Use the [onboarding guide](onboarding.md) when starting a project or filling a material gap in an existing brief. A first conversation about a mature product may require substantial discovery. A new idea may already have strong evidence.

1. Identify the outcome the designer wants, the decision ahead, what exists and what evidence is available. Use the designer's language. A name and a repository can wait.
2. For a new idea, explore the experience behind the proposed solution. For an existing product, inspect available, authorized material before asking about it. For work in progress, distinguish shipped behavior, prototypes and unresolved choices.
3. Ask a focused follow-up only when its answer could change the work. Explain what hinges on it. Let the designer defer a question, correct an interpretation or proceed under an explicit assumption.
4. Show a concise working brief and invite corrections. Reconcile material disagreements or keep both accounts visible. Decide whether there is enough context for the current task using the [readiness check](onboarding.md#when-to-move-on).

## Prepare the brief

Distill the goal, audience, current situation, constraints, relevant decisions, evidence with revisions, uncertainties and next action. Keep source accounts, observations and hypotheses distinct. Include the [Manifesto](../../MANIFESTO.md) and the current limits on choosing, editing, publishing and sharing. Focus on what the assignment needs. Leave unresolved decisions open.

## Track a design decision

Retrieving or recording an established choice alone requires no new deliberation. Reuse a judgment already supplied for this assignment while its evidence and scope still hold.

Follow the [decision guide](decisions.md) when a choice affects people, is costly to reverse, involves significant uncertainty or disagreement, or matters to other work. Respect explicit requests to record or omit a decision. Keep routine details in the task. Save only with authority to maintain local memory.

1. Recover the relevant question, alternatives, evidence and prior choices. Use `--decision <id>` to read the dated history. A task describes the work. A decision explains a choice that may affect several tasks.
2. Record an open question as soon as it is useful. Add only what is known. Infer the design phase from the work on that question. A recommendation remains open until an authorized choice is made.
3. Record who chose what, why, the consequences and the expected outcome. Track implementation separately using artifact locations and revisions. When results arrive, compare them to the expectation, distinguish observations from interpretations and record the [evaluation and lesson](decisions.md#evaluate-a-prediction) within scope. Recheck corrected observations before reusing prior conclusions.
4. Reconsider the affected choices with the designer or within explicitly delegated authority. Preserve earlier reasoning, explain what changed and identify the next check. Recheck downstream decisions individually.

When a Library entry influenced a decision, follow [Trace Library use](decisions.md#trace-library-use) to preserve the contribution and its limits. When resuming a judgment, return the relevant references with the brief. Use the [Library protocol](../library-usage.md) to reassess their fit if the question, evidence or source changed.

## Keep the project current

When the designer requests local project creation and the goal is clear, use `python3 "<skill-root>/scripts/project.py" init <id> --goal "<goal>"`. Derive a short lowercase ID if needed. An existing product can have a new local project. Reuse an existing ID only for the same project. Follow the [record guide](records.md#identify-and-link-a-project) to associate a product directory with that ID when requested.

With permission to maintain local memory, [preview the batch](records.md#save-a-milestone) against the original brief revision. Apply that same batch with the preview revision. On conflict, inspect what changed, reconsider the work and reconcile compatible edits within the delegated scope. Ask the designer about unresolved choices. Never refresh a revision just to bypass a conflict.

Record a pending question and next action if onboarding pauses. Link decisions to the evidence they rely on. If new evidence invalidates a prior check, record what needs retesting. Verify the refreshed brief and identify unsaved or disputed information.

Without permission to save, provide the brief or proposed changes in the conversation. Keep local material out of Git, Library entries, skill packages, indexes shared across projects and test data. Sharing a reusable lesson requires [separate authorization and editorial review](../../ARCHITECTURE.md#04-evidence-and-review).
