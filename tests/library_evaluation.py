"""Curated retrieval judgments. Run from the repository root with Python 3.9+."""

import argparse
import json
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
try:
    from library_search import read_index, search
finally:
    sys.path.pop(0)

# Primary answer, other useful leads for this specific task, query in the index language.
# Pin the judgments before measuring a change. No type hints or titles supplied by the runner.
QUESTIONS = [
    ("8-up", "independent-retrospective", "How can quieter people contribute ideas before the group discussion?"),
    ("ab-testing", "optimization-or-exploration", "Randomly compare two versions with enough traffic"),
    ("affinity-diagramming", "research-synthesis", "How do I cluster observations from different interviews?"),
    ("brand-audit", "mental-models", "Does our visual identity promise something our service cannot deliver?"),
    ("choice-architecture", "cognitive-bias framing-effect", "How do default options steer a decision?"),
    ("cognitive-bias", "research-bias", "Why does a useful mental shortcut sometimes mislead us?"),
    ("cognitive-fluency", "readability-audit", "Does harder to read text make a task seem harder?"),
    ("collection-and-disclosure", "notational-bias", "Who should see sensitive data collected to investigate unequal outcomes?"),
    ("competitive-audit", "swot-analysis", "What existing habits compete with our new service?"),
    ("contextual-inquiry", "four-ds-of-design-ethnography", "Watch people work with their own tools and ask about interruptions"),
    ("coordination-before-reminders", "support-request-analysis", "Would a reminder help if nobody agreed on the meeting time?"),
    ("david-dylan-thomas", "design-for-cognitive-bias", "Who hosts the Cognitive Bias podcast?"),
    ("design-for-cognitive-bias", "david-dylan-thomas", "What does Thomas say about biases among designers and stakeholders?"),
    ("design-for-cognitive-bias-2020", "design-for-cognitive-bias", "Yasmine Mustafa foreword 2020 ISBN"),
    ("erika-hall", "just-enough-research", "Who cofounded Mule Design Studio?"),
    ("four-ds-of-design-ethnography", "contextual-inquiry research-synthesis", "Turn fieldwork into stories for the design team"),
    ("framing-effect", "question-reframing choice-architecture", "Why do people choose differently when the same options are described differently?"),
    ("goal-alignment", "metric-interpretation", "Can departments meet their targets while customers fail?"),
    ("heuristic-evaluation", "usability-testing", "Inspect an interface for usability problems before recruiting participants"),
    ("independent-retrospective", "8-up", "Get honest feedback after a project before colleagues hear the manager"),
    ("interaction-design", "mental-models review-before-commitment", "How should controls communicate what happens after an action?"),
    ("interviews-can-change-work", "stakeholder-interviews", "Did interviews cause colleagues to agree on a new process?"),
    ("just-enough-research", "erika-hall research-planning", "How does Hall decide how much research a team needs?"),
    ("just-enough-research-2013", "just-enough-research", "Jeffrey Zeldman foreword 2013 ISBN"),
    ("literature-review", "research-bias", "Can findings from an earlier study transfer to our audience?"),
    ("mental-model-diagramming", "mental-models affinity-diagramming", "Map user activities against gaps in our service"),
    ("mental-models", "interaction-design", "Why do people predict the wrong behavior when using a feature?"),
    ("metric-interpretation", "web-analytics goal-alignment", "Does rising page depth signal engagement or confusion?"),
    ("missing-responses", "participant-recruitment research-bias", "Who stays silent when giving feedback is risky?"),
    ("notational-bias", "collection-and-disclosure missing-responses", "Which experiences disappear when people must select a fixed category on a form?"),
    ("optimization-or-exploration", "ab-testing question-reframing", "Keep testing variations or try a fundamentally different offer?"),
    ("participant-recruitment", "research-bias", "How do I screen participants and avoid excluding people who struggle?"),
    ("persona-creation", "mental-model-diagramming", "Represent recurring goals and behaviors without relying on demographics"),
    ("power-mapping", "stakeholder-interviews", "Who is affected by our decision but has little influence?"),
    ("public-health-funding-meetings", "8-up", "Why did public health funding follow last year's budget?"),
    ("question-reframing", "framing-effect goal-alignment", "How do we escape a debate about a proposed solution?"),
    ("rare-barriers", "usability-testing research-synthesis", "Only one person encountered an accessibility problem. Can we ignore it?"),
    ("readability-audit", "cognitive-fluency", "Do instructions look simple even though readers cannot follow them?"),
    ("red-team-blue-team", "research-bias", "Have another team challenge our assumptions before launch"),
    ("requirements-synthesis", "stakeholder-interviews goal-alignment", "Resolve conflicting requirements from stakeholders"),
    ("research-bias", "participant-recruitment user-interviews", "Could leading questions explain why everyone agreed with us?"),
    ("research-planning", "research-questions just-enough-research", "Which risky assumption should we investigate before the deadline?"),
    ("research-questions", "research-planning user-interviews", "What should we learn before choosing a research method?"),
    ("research-synthesis", "affinity-diagramming", "How do I trace a recommendation back to session evidence?"),
    ("review-before-commitment", "speed-or-deliberation", "Let writers check a change of audience without losing their draft"),
    ("scenario-writing", "task-analysis usability-testing", "Write a realistic task for a test without giving away the answer"),
    ("speculative-design", "power-mapping", "Imagine harmful future uses of a feature that works as intended"),
    ("speed-or-deliberation", "review-before-commitment", "When is it worth slowing down publishing to prevent mistakes?"),
    ("stakeholder-interviews", "power-mapping requirements-synthesis", "Who can block the project and what do they stand to lose?"),
    ("support-request-analysis", "user-interviews question-reframing", "Find the original problem behind customer service tickets asking for a feature"),
    ("swot-analysis", "competitive-audit", "Compare our strengths and weaknesses with external threats"),
    ("task-analysis", "task-boundaries workflow-mapping", "Break a checkout into steps and decisions on both sides of the screen"),
    ("task-boundaries", "task-analysis", "Is the buyer finished when payment succeeds or when friends get their tickets?"),
    ("usability-testing", "scenario-writing", "Can first time visitors complete this task unassisted?"),
    ("user-interviews", "contextual-inquiry", "Get someone to describe the last time they made a purchase"),
    ("user-research", "research-questions usability-testing", "Where should I start to understand what people do and why?"),
    ("web-analytics", "metric-interpretation", "At what point in the funnel are visitors dropping out?"),
    ("workflow-mapping", "task-analysis requirements-synthesis", "Which staff handoffs will change if we launch this feature?"),
]

# The second prompt changes the wording while keeping the need and primary target.
PARAPHRASES = {
    "8-up": "Generate ideas individually before comparing them in pairs",
    "coordination-before-reminders": "Did attendees forget an appointment or never settle on one?",
    "cognitive-fluency": "Does apparent effort affect willingness to start?",
    "participant-recruitment": "Who is missing if I recruit only current customers?",
    "review-before-commitment": "What if the writer submits a post but gets no confirmation?",
    "usability-testing": "Observe where participants hesitate and recover without help",
    "web-analytics": "Track exits during an online journey",
    "missing-responses": "Does a lack of complaints mean users had no problems?",
    "goal-alignment": "Align organizational incentives with the customer outcome",
    "metric-interpretation": "More pageviews because visitors are lost?",
    "rare-barriers": "One failure among the only users exposed to a condition",
    "framing-effect": "Does describing a decision as a loss change judgment?",
}

# Distinct roles for the same decision. Require a different entry for each role.
# The follow-up is an independent probe for the counterpoint, never an expected ID.
PERSPECTIVES = [
    ("Confirmation", "Should we interrupt publication to check the audience?",
     "How can repeated warnings discourage intended posts?",
     "review-before-commitment", "speed-or-deliberation"),
    ("Conversion", "Should we run an experiment comparing two checkout variations?",
     "When should we explore a different approach instead of optimizing?",
     "ab-testing", "optimization-or-exploration"),
    ("Engagement", "Measure visits and drop off at each step in a journey",
     "Could pageviews reward a confusing experience?",
     "web-analytics", "metric-interpretation"),
    ("Reading", "Check comprehension of written instructions",
     "How might presentation affect perceived difficulty before reading?",
     "readability-audit", "cognitive-fluency"),
    ("Participation", "Recruit participants with recent experience",
     "Who never responds to a request for feedback?",
     "participant-recruitment", "missing-responses"),
    ("Ownership", "Interview the people approving the project",
     "Which people affected by the decision lack power?",
     "stakeholder-interviews", "power-mapping"),
    ("Testing", "Watch someone attempt a realistic task",
     "Can a barrier count as rare if only one participant faced the access condition?",
     "usability-testing", "rare-barriers"),
    ("Completion", "Map the steps involved in buying a ticket",
     "What remains for the buyer to do after purchase?",
     "task-analysis", "task-boundaries"),
]

GAPS = ["kerning custom typeface", "chromatic aberration", "braille embossing", "geospatial projections"]


def evaluate(library):
    entries = read_index(library)

    def hits(prompt):
        return [item["id"] for item in search(library, entries, prompt)]

    judgments = {key: {key, *others.split()} for key, others, _ in QUESTIONS}
    expected = set.union(*judgments.values())
    for _, _, _, first, second in PERSPECTIVES:
        expected.update((first, second))
    if expected - entries.keys():
        raise ValueError(f"Unknown targets: {sorted(expected - entries.keys())}")

    queries = []
    for key, _, question in QUESTIONS:
        for prompt in [question] + ([PARAPHRASES[key]] if key in PARAPHRASES else []):
            ids = hits(prompt)
            queries.append(dict(target=key, query=prompt, results=ids, type=entries[key]["type"],
                                rank=ids.index(key) + 1 if key in ids else None,
                                matched=[item for item in ids if item in judgments[key]]))
    pairs = []
    for decision, prompt, followup, first, second in PERSPECTIVES:
        initial = hits(prompt)
        extra = hits(followup)
        targets = {first, second}
        a, b = (set(entries[key]["relationships"].get("sources", [])) for key in (first, second))
        pairs.append(dict(decision=decision, targets=[first, second], initial=initial, followup=extra,
                          single=targets.issubset(initial), combined=targets.issubset(initial + extra),
                          common_sources=sorted(a & b)))
    return dict(queries=queries, pairs=pairs, gaps={q: hits(q) for q in GAPS},
                untested=sorted(entries.keys() - judgments.keys()))


def metrics(results):
    queries, pairs = results["queries"], results["pairs"]
    found = [q for q in queries if q["rank"]]
    return {
        "queries": len(queries),
        "first": sum(q["rank"] == 1 for q in queries),
        "top_three": len(found),
        "matched_slots": sum(len(q["matched"]) for q in queries),
        "returned_slots": sum(len(q["results"]) for q in queries),
        "matched_by_position": [sum(len(q["results"]) > pos and q["results"][pos] in q["matched"]
                                    for q in queries) for pos in range(3)],
        "unique_targets_found": len({q["target"] for q in found}),
        "untested_entries": len(results["untested"]),
        "hits_by_type": dict(Counter(q["type"] for q in found)),
        "queries_by_type": dict(Counter(q["type"] for q in queries)),
        "both_wordings": sum(n == 2 for n in Counter(q["target"] for q in found).values()),
        "pairs_first_query": sum(p["single"] for p in pairs),
        "pairs_with_followup": sum(p["combined"] for p in pairs),
        "pairs_sharing_sources": sum(bool(p["common_sources"]) for p in pairs),
        "empty_for_gaps": sum(not ids for ids in results["gaps"].values()),
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--library", type=Path, default=ROOT / "library", help="Bundled library/ directory.")
    parser.add_argument("--details", action="store_true", help="Include per-query rankings and paired results.")
    args = parser.parse_args()
    report = evaluate(args.library)
    print(json.dumps({"metrics": metrics(report), **(report if args.details else {})}, indent=2))
