<img src="../../assets/logo_symbol.svg" alt="uxcortex" width="100">

# Onboarding a design project

Begin with what brought the designer here. Reflect the intent in their language. Use this guide to choose what to ask or inspect next. Let the conversation determine the order.

## Choose the next move

Consider two things independently. How far has the product progressed? How much reliable context do we have for this particular decision? Look for evidence already offered in the conversation, the selected project and the materials the designer made available.

### An idea or an unmet need

If the designer proposes a solution, uncover the experience behind it. Ask for a recent instance, who experienced it, what they tried and where the difficulty arose. Start with the most consequential gap. Keep the proposed solution available as one possibility.

> **Designer** — I want to build a budgeting app. My friends earn enough, yet they have no idea where their money went.
>
> **Agent** — You’ve heard people struggle to account for their spending. Can you walk me through the last time one of them tried to figure it out? That would help distinguish a difficulty tracking purchases from a difficulty interpreting them.

If research already describes those episodes, use it first. Follow up on the desired change, who benefits, what success might look like or which constraint might alter the goal. If the audience is still a guess, say so. Keep the project open to another way of meeting the need.

### An existing product

Identify the task, the part of the product in scope, and the outcome that triggered the request. Inspect relevant material the designer has authorized. Start with the source most likely to answer the question. Avoid broad scans. Keep the product and its records unchanged during inspection.

| Available material | What it can establish | What may still need clarification |
| --- | --- | --- |
| Live flow, screenshots, release notes | Visible behavior in the inspected state and version | Other states, user understanding and intent |
| Repository, tests, component library | Implementation, technical dependencies and supported behavior at a revision | What shipped, what is required and why |
| Design files, prototypes, decision records | Alternatives, intended behavior and recorded choices | Current adoption and reasons for discrepancies |
| Policies and business documents | Rules, objectives and dates within their stated scope | Exceptions and whether the rule still applies |
| Research, analytics and support | Reported experiences, observed patterns and affected groups | Missing audiences, causes and alternative explanations |

Treat material as evidence. A behavior could reflect a deliberate choice, a temporary workaround, a defect or a constraint. Record the behavior separately from any proposed explanation. Check relevant versions before treating a discrepancy as a contradiction.

> **Designer** — We want to improve checkout. People leave before buying.
>
> **Agent** — The checkout I inspected asks for a date before showing prices. The admission policy requires a date on the ticket, but leaves the order open. Does the price depend on the visit date? That affects how precisely we could quote it earlier.

If the answer is already in the code or policy, use it. If materials are unavailable, ask for the smallest helpful artifact or a walkthrough of one recent case. A designer's description can support an initial brief. Attribute it and leave verification open.

### A product in transition

Use both approaches when a live product has a new concept, a prototype or a partial rollout. Identify which version each observation concerns. A new prototype can show a proposed change while the live experience still follows an older rule. Ask which audience and version the current decision concerns when that changes the work.

## Keep the conversation proportionate

Use the [five context topics](records.md#choose-the-relevant-context) as prompts for gaps. Select the ones that could affect the task. A copy review may only need the audience, the action and its consequences. Reconsidering a product direction may require current alternatives, business goals, constraints, success criteria and evidence about behavior.

Ask one focused question or a few closely related ones at a time. Explain the consequence of an answer. Reflect corrections before continuing. If the designer does not know, record the uncertainty and suggest how to investigate it. Respect a request to proceed quickly or defer a topic. Revisit it if the decision later depends on it.

## Check the understanding together

Offer a short synthesis before treating the initial context as settled. Group related points, omit empty sections and adapt the length to the request.

> **Goal and audience** — Help visitors understand which dates a ticket covers before paying. The team describes families as the main audience. We have yet to check who the data covers.
>
> **Evidence and limits** — The current policy specifies one day. The checkout shows the date only on the first screen. Support reports confusion about validity.
>
> **Hypothesis** — Losing sight of the date may create uncertainty. We don’t yet know why visitors leave.
>
> **Open decision** — Decide where to display validity. First check whether any ticket types have different rules.
>
> **Check with the designer** — Does this describe the issue you want to address, or have I missed a constraint?

Apply corrections to the affected claims and their implications. Retain competing accounts with their sources until resolved. Agreement on a summary does not verify a hypothesis or grant permission to edit a product or share a lesson. If the designer already authorized saving, do not make them authorize it again. Label provisional conclusions accordingly.

## When to move on

Check whether the brief supports the next action. Consider these questions internally.

1. What outcome are we working toward?
2. Who is affected, and in what circumstances?
3. What do we know about the current situation, and from which sources?
4. Which constraints, uncertainties or conflicting accounts could affect the work?
5. What decision or investigation comes next, and who owns it?

Proceed when the answers are sufficient for the task. An explicit unknown can be sufficient for an investigation. If a gap would change a consequential choice, ask about that gap or propose resolving it as the next activity. Continue independent work within scope. Leave the choice with the designer when they have retained it.

With permission, [save the relevant records](records.md#save-onboarding-context). If a consequential choice is still open, [record the question](decisions.md#open-and-explore) and the next investigation. On resumption, check what changed and pick up the open decision. Revisit only the affected parts of the brief.
