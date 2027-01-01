---
id: design-for-cognitive-bias
type: work
format: book
title: Design for Cognitive Bias
authors: [david-dylan-thomas]
disciplines: [interaction-design, user-research]
concepts: [cognitive-bias, choice-architecture, cognitive-fluency, framing-effect, notational-bias, research-bias, mental-models]
source_access: full
edition_consulted: "A Book Apart, 2020"
sources: [design-for-cognitive-bias-2020]
questions:
  - How does Thomas connect the biases of designers and stakeholders to the choices people see?
  - Which parts of the book help a team challenge its own assumptions or share authority?
applies_when:
  - A team wants to examine the decisions behind a product and who may disappear from its records.
limitations:
  - The examples and proposed exercises require checks in the setting where a team intends to use them.
  - A map of influence alone cannot demonstrate a transfer of authority.
review_status: draft
human_reviewed: false
---

<img src="../../../assets/logo_symbol.svg" alt="uxcortex" width="100">

# Design for Cognitive Bias

[David Dylan Thomas](../../authors/david-dylan-thomas.md) explores how cognitive biases shape the decisions of users, stakeholders and designers, and how design can reduce the harm those biases cause.

### 01. Context and scope

> How can designers help people make decisions when the people using, commissioning and designing a service all bring their own biases?

These notes cover the complete [2020 A Book Apart edition](../../sources/design-for-cognitive-bias-2020.md#passage-guide), including Yasmine Mustafa’s foreword. Thomas writes for practitioners who can change content, interactions and the conditions of collaboration. He moves from everyday shortcuts to users, stakeholders and finally the designer’s own judgment (pp. 1–2). Studies and project outcomes below are reported through the book. The original studies were not independently assessed.

Start with the [nine takeaways](#02-essence), follow the [argument](#03-synthesis), [choose a method](#choose-a-method-by-question) or [look up a bias](#look-up-a-bias). The [design exercise](#05-design-application) applies the book to an optional sign-up.

### 02. Essence

*1–3 minutes*

Thomas argues that design shapes which decisions feel obvious. A reader may use position as a clue to authority, a manager may treat a familiar employer as evidence of skill, and a design team may interpret agreement as proof that its brief is right. Knowing about a bias offers limited protection. The designer can change what people encounter, when they encounter it and whose judgment counts (pp. 6–8, 24–25, 28–30, 64–66, 81–84).

His strongest examples show where to intervene. They rarely establish how much an intervention will help in a new setting. Hiding a name during screening, for instance, leaves unequal access to the applicant pool intact (pp. 33–34).

1. **Look for the option nearly chosen.** A retrospective explanation may give the winner advantages it never had. Ask what almost changed the outcome (pp. 10–12).
2. **Check two kinds of ease.** See whether the instructions look approachable, then check whether a reader can act on them (pp. 12–16).
3. **Name the sorting rule.** The newest review may look like the most authoritative one simply because it comes first (pp. 24–25).
4. **Decide when a fact belongs.** Follow identity cues across documents, links and later rounds of evaluation (pp. 28–34).
5. **Give a pause a purpose.** Let people see a consequence and reconsider while they can still change course (pp. 34–39).
6. **Try to beat the target.** Imagine increasing the count the team rewards while making the underlying task worse (pp. 41–43, 48–50).
7. **Make room for dissent early.** Collect independent contributions before a senior voice sets the terms of discussion (pp. 59–61, 64–66).
8. **Inspect what the form cannot express.** Give the people described by a category a role in defining it and deciding how answers will be used (pp. 72–77, 81–84).
9. **Challenge the favorite design.** Ask a second team to account for people who disappear from the data and for harm when the product works as intended (pp. 77–86).

### 03. Synthesis

*10–15 minutes*

#### Start with the room

Yasmine Mustafa opens with a research session that seemed to have all the right people in it. Her company sold a safety system to hotel owners. Housekeepers would have to rely on it. In a discussion with managers, the housekeepers scarcely spoke except to agree. In a separate session they had plenty to say. The managers present did not even employ those particular housekeepers (foreword, PDF pp. 7–8).

That last detail matters. Checking the reporting chart would have missed a relation of power that everyone in the room could recognize. A researcher who recorded only the comments might have concluded that the two groups wanted the same thing. The foreword sets up a question Thomas returns to late in the book. What would people say or do if we changed the conditions under which they could respond?

#### Change the conditions of judgment

Thomas starts with the usefulness of routine shortcuts. Deliberating over every small movement or shift of attention would make it hard to get anything done. In his account, [cognitive bias](../../concepts/cognitive-bias.md) appears when a shortcut produces an error. He moves from the illusion of controlling a die roll to confirmation bias, where a cherished explanation controls which evidence gets a hearing (pp. 3–6).

We can spot this tendency in someone else while missing it in ourselves. Even explicit warning can disappoint. Thomas describes experiments in which an arbitrary number influences a bid, then discusses research on warnings and incentives to resist anchoring (p. 7, refs. 01-09–01-11). The design question becomes whether the irrelevant number needs to be present at all.

Thomas credits Richard Thaler and Cass Sunstein’s *Nudge* for [choice architecture](../../concepts/choice-architecture.md). In a grocer’s display, the easiest fruit to reach can be the oldest or the freshest. The physical effort stays the same. Whoever arranges the pile decides whose interest that convenience serves (p. 8). A default, a display order and a meeting agenda all give the designer a similar decision.

#### Listen for the limits of a good story

Memory can make a choice look more coherent in hindsight. Thomas reports studies in which people attributed desirable qualities to their selection that belonged to a rejected option or had never appeared. In another account, people’s later beliefs about a verdict colored their memories of their initial reaction (p. 10, refs. 02-01–02-02). An honest witness can supply a persuasive explanation that differs from the original event.

His [interview probe](../../methods/user-interviews.md#05-variations-and-limits) asks what nearly tipped the decision another way. It gives the rejected option a chance to reappear. The resulting account still depends on memory. Predictions have a parallel limit. People may expect their present preferences to last or misjudge how long a future disappointment will matter (pp. 11–12).

Thomas reports that 46% of people surveyed wanted to see Netflix’s catalog before subscribing. In a homepage comparison, a version highlighting features such as device support performed better than the inventory version (p. 12, ref. 02-05). The passage gives neither group sizes nor the exact performance measure. A person could value catalog access and still need to resolve device compatibility first. The survey and the [A/B test](../../methods/ab-testing.md) leave that sequence open.

#### Separate invitation, comprehension and belief

Thomas asks readers to glance at a regional rail timetable and then at an app for the same journey. The timetable shows a network of possibilities. The app asks for a line, origin and destination. Before working out a single departure, a traveler may already have revised their estimate of how difficult the journey will be (pp. 12–14, figs. 2.1–2.2).

Thomas calls this transfer of ease [cognitive fluency](../../concepts/cognitive-fluency.md). He distinguishes two criteria in a [content audit](../../methods/readability-audit.md). Dense typography can keep readers away from clear prose. A welcoming layout can invite them into impenetrable jargon. A third question arises when ease of processing lends a claim credibility. The evidence behind the claim has stayed the same (pp. 14–19).

His pricing examples extend the argument to space. A wider gap between the old and new amounts can suggest a bigger saving. A horizontal sequence can imply a passage of time whose direction depends on reading habits (pp. 20–24, figs. 2.7–2.10). An editorial implication is to ask separately what a shopper will pay and how attractive the deal seems. A design could change one answer without touching the other.

#### Ask what gets the first word

In Derek Powazek’s account as retold by Thomas, Amazon once gave newest reviews first place. Helpfulness votes changed which review led, yet a single lead review could still color impressions of the whole product. A later layout paired helpful favorable and critical reviews. Figure 2.12 shows the change in emphasis. Thomas notes that the layout had changed again by publication (pp. 24–25).

An equally prominent pair lets a reader inspect two arguments. It can also suggest an even split where almost everyone agrees. That second possibility is an editorial concern. A reader trying to estimate how often a fault occurs needs a different view from one trying to understand what the fault feels like.

A story can do something that a product specification cannot. Thomas’s team translated a sporting-goods store’s knowledgeable sales conversations into online guides. Visitors who saw them bought more often and added more items when they bought (pp. 26–27). Twenty pages later he supplies a crucial qualification. The retailer kept showcasing products and few visitors encountered the guides (p. 47). Interest in the sport could also explain both reading and buying. The case gives a reason to investigate reach and selection before crediting the guides with sales.

#### Withhold a cue or interrupt a decision

Philadelphia’s hiring team obscured personal details on printed résumés. Reviewers then visited GitHub, where names reappeared. The city extended masking to the profile. Think Company encountered subtler cues in prestigious employers and schools. Thomas connects familiarity with favorable judgment, then asks what the filter can realistically achieve (pp. 28–30, 33–34).

The filter acts on the people who reached screening. It leaves the route into the profession largely untouched. Thomas also describes Ashlee Clark Thompson’s relief at shopping without being followed by staff in a cashierless store (pp. 30–31). Her experience identifies a particular burden that went away. It leaves open what other judgments the service makes out of view.

Sometimes the missing ingredient is a chance to reconsider. The [framing effect](../../concepts/framing-effect.md) can make equivalent descriptions sound different or make an entire alternative disappear. Asking when to proceed quietly assumes agreement to proceed. Thomas draws on Daniel Kahneman’s account of fast and slow thinking to argue for occasional friction (pp. 34–35).

He gives several versions. Margot Bloomstein describes Patagonia’s extensive product information. Civil Comments required people to rate three comments before publishing their own. Trisha Prabhu’s ReThink prompted a writer to reconsider a potentially hurtful message (pp. 35–38). The first creates room to explore, the second imposes work and the third calls attention to a consequence. [Choosing among them](../../tensions/speed-or-deliberation.md) requires knowing what someone could usefully reconsider. Thomas calls responsibility for that hidden influence a duty of care (p. 39).

#### Find the reward behind the brief

A system trained to reconstruct an aerial photograph from a street map preserved hidden details in the map. It excelled at the assigned comparison while violating the intent behind it. Thomas uses this illustration to introduce what he calls the moral hazard of gameplay. People can likewise achieve a rewarded result while leaving the real problem untouched (pp. 40–42).

On a pharmaceutical website, brand staff wanted visibility and legal staff wanted to limit exposure. Thomas kept asking what departmental goals were for until the group could agree on improving patient outcomes. That purpose let the team question both promotional clutter and months of delay over small edits. Elsewhere, two departments distrusted one another after broken promises. Working on a taxonomy together let each see the commitments the other was making (pp. 42–45). The first intervention changed the criterion. The second changed the working relationship.

Clicks make tempting targets because they are available. Thomas invokes Goodhart’s law through Marilyn Strathern to explain how rewarding a count changes behavior. Thrift Store Runway offers a closer connection. Participants posted pictures of outfits assembled from thrift stores for under fifty dollars. Each contribution illustrated the behavior the organization wanted to encourage (pp. 48–50). Even that record cannot tell us which contributors would have been thrifty anyway. Thomas’s account of paid search at eBay raises exactly this question of what would have happened without the intervention (pp. 45–47).

#### Design the conversation

Thomas suggests treating a presentation as a chance to learn how colleagues respond. In one workshop, clients compared their publishing goals with readers’ goals and proposed opening some paywalled material. In another project, recordings of frustrated customers helped stakeholders consider the cost of keeping decorative imagery (pp. 51–53). Loss aversion gives him a reason to make the cost of inaction vivid. A fair presentation would also expose the cost of the proposed change.

An earlier intervention is to [reframe the question](../../methods/question-reframing.md). Asking whether an older person should drive invites a verdict. Asking how the person could drive invites changes to the car. Asking how the person could travel safely brings public transport into consideration (pp. 57–58). Each step changes who might have something useful to contribute.

[8-Up](../../methods/8-up.md), learned from David Fiorito, lets participants form ideas independently before combining them in progressively larger groups. The vTaiwan account offers a different route. Participants could contribute statements to Polis, signal agreement, disagree or pass, and see which propositions drew support across groups. Shared statements informed further discussions in person and online (pp. 59–64). One process narrows proposals to a single idea. The other finds common ground for more discussion.

Either process can obscure objections. Thomas suggests writing feedback before hearing the room and grouping it afterward (pp. 64–66). The [funding meeting case](../../case-studies/public-health-funding-meetings.md) goes further. The team changed the order of evidence, taught participants to interpret it and rearranged the room. The meeting grew from three hours to five. A more open conversation required time that some people might struggle to give (pp. 66–70).

#### Inspect the categories and the authority behind them

A form quietly defines what can be recorded. Thomas calls the assumption that a notation covers the world [notational bias](../../concepts/notational-bias.md). In Philadelphia’s Know Your Worth survey, Dan Singer, Lauren Halden and Anthony Nguyen needed demographic information to study compensation. They invited respondents to describe their gender in their own words and accepted more analysis work at the scale of a city survey (pp. 72–74).

Thomas then turns to editorial conventions. Requiring a title that repeatedly discloses a woman’s marital status gives that fact importance each time her name appears. A rule about words can reproduce the same assumption as a database field. Thomas urges teams to involve the people whose lives the content describes (pp. 75–77).

In Philadelphia’s participatory service design work, a [power map](../../methods/power-mapping.md) locates people by their interest and influence. The plan that follows should change who can decide. The [participation ladder](../../methods/power-mapping.md#04-results-and-interpretation) makes the commitment explicit, from sharing information through carrying out a public decision. Reciprocity requires a timely account of how input changed the work or why it could not (pp. 80–84). Mustafa’s opening story now looks different. A separate room can change who speaks. The next question is who gets to act on the answer.

#### Look for the case that would prove the team wrong

After 2, 4 and 6, choosing 8 is consistent with both an even-number rule and an ascending sequence. Trying 7 distinguishes them. Thomas translates that lesson into [Red Team, Blue Team](../../methods/red-team-blue-team.md). An independent group spends a day challenging a proposal while a different direction is still affordable. Drawing on Mutale Nkonde, he makes the case for participants with social and historical knowledge alongside technical expertise (pp. 77–80).

Two prompts widen that critique. Survivorship bias asks whose failure kept them out of the records, as in Thomas’s account of Abraham Wald and the damage visible on aircraft that returned. [Speculative design](../../methods/speculative-design.md) asks what might happen if a working feature served an unexpected purpose. In Thomas’s workshop a hypothetical neighborhood reporting service could amplify personal grievances while excluding people who feared reporting (pp. 84–86).

The book ends by questioning the job itself. A designer can meet a commercial brief by making optional data collection appear mandatory. Thomas and his podcast hosts suggest asking whether the designer would explain that choice openly. He then asks what work designers should refuse even when an employer wants it done (pp. 87–93). Willingness to explain a choice is a useful opening. The person affected still needs a way to decline.

#### Weigh the evidence

| Claim in the book | Evidence Thomas presents | Editorial reading |
| --- | --- | --- |
| Warnings may fail against anchoring. | Bids, warnings and incentives, p. 7. | Test whether the cue can be removed before relying on a warning. |
| A prompt can change an evaluation. | On a five-point scale, the group receiving guidance rated women instructors 0.41 points higher and their courses 0.51 higher. Thomas reports no change for men (p. 38, ref. 02-33). | The prompt also names relevant criteria. The comparison cannot isolate the contribution of each sentence. |
| A change of setting can permit dissent. | Mustafa’s separate session and the funding team’s redesigned meetings (PDF pp. 7–8, printed pp. 66–70). | Both accounts identify constraints on speech. Neither estimates how many people remained unheard. |
| Designers owe affected people influence. | The Philadelphia team’s commitments and participation tools (pp. 81–84). | This is an ethical argument. A map alone supplies no evidence of transferred authority. |

### 04. Deep dive

*As needed*

#### Choose a method by question

The sequence below is an editorial way to combine techniques from different chapters. Start wherever a decision is still open.

| Question | Procedure | Inspect the result |
| --- | --- | --- |
| Who can change the brief? | [Map power and agree on participation](../../methods/power-mapping.md), pp. 80–84 | A named decision and a commitment to participants. |
| What would make the target misleading? | [Align goals and incentives](../../methods/goal-alignment.md), pp. 41–50, 52 | An outcome and a way the measure could improve while people lose. |
| Which alternative nearly won? | [Probe a recent decision](../../methods/user-interviews.md#05-variations-and-limits), pp. 10–12 | A recollection to check against available evidence. |
| What solution does the brief assume? | [Reframe the question](../../methods/question-reframing.md), pp. 57–58 | A wider question with necessary constraints intact. |
| How can everyone contribute before debate? | [Run 8-Up](../../methods/8-up.md), pp. 59–61 | One candidate and reasons to revisit discarded ideas. |
| Who might disagree privately? | [Collect independent feedback](../../methods/independent-retrospective.md), pp. 64–66 | Themes and unresolved objections. |
| Where does a reader struggle? | [Audit perceived and actual readability](../../methods/readability-audit.md), pp. 12–16 | Separate records of first impression and task performance. |
| What could overturn the proposal? | [Commission an independent critique](../../methods/red-team-blue-team.md), pp. 77–80 | A rival explanation and an observation that would separate them. |
| Who could be hurt even if it works? | [Write a speculative scenario](../../methods/speculative-design.md), pp. 84–86 | A plausible consequence, its preconditions and a change to investigate. |

#### Look up a bias

These are possible explanations to investigate. The terms and page references follow Thomas. The questions are editorial prompts for distinguishing an effect from another plausible account.

| Term and passage | What to watch for | What to ask |
| --- | --- | --- |
| Reactance, pp. 4–5 | A restriction invites resistance. | Is the objection to the request itself or to having no choice? |
| Confirmation bias, pp. 5–6, 77–79 | The team seeks examples that fit its preferred explanation. | Which result would make us abandon it? |
| Bias blind spot, p. 6 | A reviewer sees bias only in other people. | Would we accept our own evidence from another team? |
| Anchoring, p. 7 | An arbitrary figure pulls estimates toward it. | What estimates emerge before anyone sees the suggested number? |
| Choice-supportive memory distortion, pp. 10–11 | People recall extra advantages for the option they chose. | What was visible at the time of choice? |
| Affective forecasting, pp. 11–12 | People underestimate future change or their ability to recover from disappointment. | When could we compare a prediction with the experience itself? |
| Serial position effect, p. 24 | Items at the ends of a list may be easier to remember. | Does someone recall the first item, trust it more, or both? |
| Mere-exposure effect, pp. 29–30 | Familiarity feels like evidence of merit. | Would the same work from an unfamiliar employer receive the same assessment? |
| Ingroup bias, pp. 44–45 | A team favors its own side during competition. | What would both teams have to achieve together? |
| Selection effects, pp. 45–47 | People who took a particular route may have acted anyway. | What happened to total visits when that route was removed? |
| Sunk cost fallacy, p. 46 | Past spending becomes a reason to keep spending. | Which option would we fund today given future costs, including switching? |
| Availability heuristic, p. 48 | The easiest measure to retrieve seems most relevant. | Which important outcome is harder to count? |
| Illusion of transparency, p. 51 | A presenter assumes the audience can see their anxiety. | What did observers actually notice? |
| Loss aversion, pp. 52–53 | A possible loss outweighs a comparable gain. | Have we described the costs of both acting and waiting? |
| Decision fatigue, pp. 53–56 | Later choices receive less attention. | Does the same issue get a fuller hearing earlier in the session? |
| Bandwagon effect, pp. 64–66 | Early agreement discourages dissent. | What do people record before seeing the group’s answers? |
| Status quo bias, pp. 66–70 | Last year’s allocation becomes this year’s starting point. | Which needs emerge before participants see the old budget? |
| Self-serving bias, pp. 74–75 | Credit and blame shift with the relationship a person feels toward a system. | Can the person identify what actually failed after disclosing information? |
| Survivorship bias, pp. 84–85 | Only successful attempts leave evidence. | Who could never appear in this report? |
| Contrast effect, pp. 87–89 | Nearby plans change how attractive a price seems. | Can someone explain the plan’s value against their needs without the other cards? |
| Déformation professionnelle, pp. 89–91 | Meeting a professional objective obscures harm to others. | Who bears the cost if we do this job exactly as assigned? |

#### When does a warning help?

Compare the anchoring discussion on p. 7 with the teaching evaluation on p. 38. One warning asks people to resist an irrelevant influence. The other also tells students where to direct their attention and explains the stakes of their answers. The populations, tasks and measures differ. To investigate the role of concrete criteria, compare a general caution with the same caution plus examples of relevant evidence on a fictional review task. Check which evidence reviewers cite, including any relevant information the examples crowd out.

#### Can a team hide information and still examine inequity?

Compare the résumés on pp. 28–30 with the compensation survey on pp. 72–74. A reviewer judging a work sample has little use for identity cues. A group investigating pay disparities needs a way to compare experiences. The [distinction between collection and display](../../insights/collection-and-disclosure.md) follows from putting these passages together. It depends on whether people can decline, control access and challenge how the categories are used. When those conditions fail, reconsider collecting the information.

#### What would change this reading?

Thomas links time of day and weekly rhythms to risk taking (pp. 53–56). The studies and examples range from judicial decisions to appointment attendance. They give little basis for predicting when a particular colleague will approve a proposal. A team could instead ask when participants can prepare, take breaks and examine alternatives. If preparation and attendance stay constant while important objections repeatedly go unheard late in a meeting, try changing the order. Track whether different evidence enters the decision.

### 05. Design application

**A hypothetical newsletter sign-up.** A visitor wants to download a guide without receiving marketing. Adapt the optional email example in fig. 4.6 (p. 87) to test whether grouping suggests a requirement.

1. **Define the decision.** Agree that someone should be able to get the guide, predict whether mail will follow and choose either outcome. Ask the team how a signup target might reward confusion.
2. **Change one cue.** In two prototypes, use the same clearly optional label, consent text and download action. Place the email field among required items in one version and in its own section in the other. Preserve the same reading order and use fictitious data.
3. **Observe a first encounter.** Give each participant one version. Record whether they volunteer an address, pause, abandon or download. Ask what they thought was required and what they expect next. Repeat with keyboard and screen reader users.
4. **Decide and revisit.** Favor the arrangement that supports intentional choices in both directions. If people still feel obliged to subscribe, test moving the invitation after download. Include people who stopped before completion when checking [whose experience the records omit](../../insights/missing-responses.md).

[See related entries](../../README.md#design-for-cognitive-bias)
