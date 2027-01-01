<img src="../../assets/logo_symbol.svg" alt="uxcortex" width="100">

# Design Review

## Contract

| Field | Design Review |
| --- | --- |
| Use when | The designer wants a critique, verification or assessment of an existing design, flow, specification, prototype or implementation. |
| Skip when | For a new direction without an artifact, use [Design Reasoning](../design-reasoning/workflow.md). For a concept lookup, use the [Library](../../library/README.md). For a historical rationale alone, use [Project Context](../project-context/workflow.md). |
| Inputs | Start with the artifact or a concrete account of it, the intended task and any criteria or constraints. Infer the audience and goal only when safe. Identify which version and states are available. |
| Resources | Consult the [Manifesto](../../MANIFESTO.md) for priorities. Use the [Library protocol](../library-usage.md) for competing explanations or checks. Retrieve prior decisions only when the project matters. A partial artifact can support a bounded finding. |
| Authority | Inspect within scope. Critique leaves the choice with the designer. Follow separate delegation for recommending, choosing, editing, saving or sharing. |
| Changes | Review itself leaves artifacts and memory unchanged. With delegated implementation, verify the change separately. Use Project Context for authorized records. |
| Result | Prioritize findings by consequence. Locate the evidence, explain the effect and give a way to check the concern within the requested scope. Preserve useful behavior. |
| Checks | Test material findings against the artifact, the intended task and a plausible alternative explanation. State what was inspected, simulated or observed with people. |
| Stop | Finish at the requested depth or number of findings. If evidence is missing, limit the claim and identify the smallest useful check. Pause only the affected judgment. |
| Handoff | Use Design Reasoning for contested premises or a delegated choice. Return findings, versions, remaining uncertainty and authorized follow-up to the requesting Skill. |

## Frame the review

Establish what someone is trying to do and the consequence of getting it wrong. Use [Design Reasoning](../design-reasoning/workflow.md) per question. A specification may invite exploration of alternatives, a build may need verification against a choice, and a study may call for evaluation. A designer asking for a single reflective question can receive just that.

Use a relevant [project brief](../project-context/workflow.md#find-the-starting-point) if the review depends on earlier work. Compare the artifact with the intended behavior and check whether the prior premise still holds. An explicit constraint can explain a compromise. Flag the remaining cost even when the choice was deliberate.

## Inspect the consequential path

Follow the task through the states the evidence permits. Look at what a person can perceive, predict, do and recover from. Select the checks that could change the conclusion, such as content hierarchy, keyboard access, alternate sizes, waiting, interruption, error or reversal. Avoid actions with real external effects unless authorized.

| Available evidence | Defensible finding | What still needs checking |
| --- | --- | --- |
| Screenshot or description | A visible conflict, omission in the supplied view or competing emphasis | State changes, interaction and actual comprehension |
| Prototype, code or running product | A specified or reproduced behavior under named conditions | Differences between builds, other paths or what people expect |
| Research or product data | What was observed for that population, task and version | Alternative causes, missing groups and transfer to the current design |

Compare the most important concern with a case where the current design works well. Consult a relevant Manifesto principle when it explains a trade-off. Use the Library when a mechanism, competing priority or verification method matters. A reproducible mismatch with a settled requirement can stand on its own. Separate a design conviction from evidence about this product.

## Report and follow through

Lead with the consequence that matters most. Weigh task failure, reach, reversibility and confidence separately. A severe but uncertain risk can justify a check first. Group repeated symptoms when they share a cause. Follow the designer's requested format.

For each substantive finding, identify the location and observed behavior, who could be affected and why, and the evidence that would confirm or weaken the concern. Offer an adjustment and its cost only within scope. If no material issue is supported, say so and name the untested boundary. Never manufacture a finding to fill a quota.

For example, if a rejected payment clears the delivery address in a tested build, identify the exact retry path. [Principle 10](../../MANIFESTO.md#10-design-should-forgive-mistakes) supports preserving valid fields. Check that a retry retains the address and still allows correction. Any predicted effect on abandonment remains untested.

If asked to implement, recheck the original path, a neighboring success path and consequential failures within reach. For measured results, [compare the prediction with the observation](../design-reasoning/workflow.md#help-the-designer-learn). With permission to save, pass the finding, artifact version, evidence, affected decisions and next check to [Project Context](../project-context/decisions.md). A concern alone leaves the decision and its implementation status intact.
