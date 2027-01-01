---
id: usability-testing
type: method
title: Usability Testing
sources: [just-enough-research-2013]
aliases:
  - Usability test
questions:
  - How can we tell where first-time visitors get stuck in a prototype?
  - Should we count a task as successful if the moderator gave a hint?
applies_when:
  - A participant can attempt a realistic task on a specific version of a design and the team can observe what happens.
limitations:
  - Completion in a session leaves open whether someone would choose the product.
  - An initial encounter tells us little about what a person will remember after a long break.
review_status: draft
human_reviewed: false
works: [just-enough-research]
concepts: [research-questions, mental-models, research-bias]
disciplines: [user-research]
methods: [participant-recruitment, scenario-writing]
---

<img src="../../assets/logo_symbol.svg" alt="uxcortex" width="100">

# Usability Testing

Watch someone attempt a realistic task with a design. Where do they hesitate, make a mistake, recover, or give up? A session can reveal a barrier worth fixing. Completing the task tells you little about whether someone would choose the product in the first place.

This entry follows [Erika Hall’s account](../works/books/just-enough-research.md#evaluate-a-solution-while-it-can-change) in [*Just Enough Research*, 2013](../sources/just-enough-research-2013.md#passage-guide), pp. 47–49 and 102–114.

### 01. Purpose and scope

> Can the intended audience complete a specific task without help?

Use the method when you have a design to try and a [research question](../concepts/research-questions.md) about its use. Hall suggests testing an existing service before a redesign or trying a sketch while changing direction is still inexpensive (pp. 102, 106).

For example, a museum visitor might need tickets for a particular weekend. A session can reveal where the visitor loses track of the date. To learn how families choose a weekend activity, start with an account of a recent outing (pp. 38–40, 107–108).

### 02. Preparation

Choose a task that matters to the audience. Define what counts as completion and which errors would prevent it. [Recruit participants](participant-recruitment.md) who share the relevant goals and have experience with the tools the task requires. Hall suggests four to eight participants per target user type for a round (pp. 41–44, 107–109).

Prepare a [scenario](scenario-writing.md), a suitable prototype, and a place to take notes. Assign a facilitator and an observer. Explain the purpose, who will observe, and how you will use the information. Obtain consent before the session and explicit permission for any recording (pp. 30–31, 86, 109–111).

Choose measures that fit the question. Hall draws on Jakob Nielsen’s distinctions among learning a task, working efficiently after practice, returning after a gap, handling errors and feeling satisfied (pp. 105–106). A first session cannot show what someone will remember next month. In the test plan, record the build, audience, scenarios, procedure and goals. Track completion and error-free completion separately (pp. 107–108).

### 03. Procedure

| Step | What to do | What to record |
| --- | --- | --- |
| Set the scene | Give the participant a goal without naming the control or path to use (pp. 107–109). | Starting state, task, and version of the design. |
| Observe | Allow time for an unaided attempt. Annotate a copy of the script as the participant proceeds (pp. 109–111). | Actions, confusing terms, visible reactions, errors, recovery, elapsed time, help and recording timestamps. |
| Ask about expectations | After an unexpected action, ask what the participant thought would happen (p. 110). | Their explanation in their own words and any mismatch with the result. |
| Compare attempts | Group issues by task. Consider the consequences of each problem and how often it occurred in these sessions (pp. 113–114). | Who could finish, who needed help, and which barriers prevented completion. |

If the task description itself causes confusion, revise it and mark which sessions used each version. Keep assisted completions separate from unaided ones. These recording choices make it easier to check an interpretation against the original observations.

### 04. Results and interpretation

1. **Describe the barrier.** In a hypothetical session, a visitor selects the wrong Saturday and returns to the calendar twice. The actions alone leave the cause open.
2. **Check the explanation.** If the visitor expected a week to start on Sunday, compare that [mental model](../concepts/mental-models.md) with the calendar’s labels. Check whether another detail, such as a missing month heading, could explain the same error.
3. **Test the change.** Prioritize obstacles to the core task, try a focused revision, and observe a fresh attempt (pp. 113–114). If no sessions took place, report the question and test plan. Leave the outcome open.

#### Prioritize the findings

For each issue, keep the task, supporting session references, observed consequence, affected count, number exposed, recommended change and retest result. Hall uses three considerations (pp. 113–114).

| Consideration | How to record it |
| --- | --- |
| Severity | Distinguish a blocked task, a difficult but successful attempt and a minor inconvenience. |
| Frequency | Hall’s bands for the tested group are low at 10% or less, moderate at 11–29% and high at 30% or more. Keep the raw counts visible. |
| Task importance | Explain what happens if this step fails and which user or business goal it affects. |

Hall puts recurring, consequential blockers in the first tier, mixed cases of lower frequency or impact in the middle and infrequent minor issues last. She gives examples rather than a complete scoring formula. Investigate [rare barriers](../insights/rare-barriers.md) before assigning low priority to an issue seen once.

### 05. Variations and limits

For a [competitive benchmark](competitive-audit.md), use a small set of shared tasks and identical scoring criteria. Compare each task as well as the overall result and repeat after redesign (p. 114). When studying first use, account for what participants may remember from earlier attempts (p. 109). A small round cannot establish how often all customers will encounter a problem.

For remote mobile testing, verify that the observer can see the relevant interaction and that the recording setup leaves the task feasible (fig. 7.1, p. 112). Hall treats eye tracking as a specialized way to study gaze. Looking at a control leaves open whether the participant understood it.

Try the [price label exercise](../disciplines/user-research.md#05-practice-exercise) to practice distinguishing a participant’s answer from your explanation of it.

[See related entries](../README.md#usability-testing)
