<img src="../assets/logo_symbol.svg" alt="uxcortex" width="100">

# Library evaluation

The [retrieval suite](library_evaluation.py) checks which entries the Helper returns. The [design scenarios](library-scenarios.md) check whether an agent uses them appropriately. Keep both checks when changing discovery metadata, ranking or Skill instructions.

## Reproduce the comparison

Run from the repository root with Python 3.9 or later. Use the same runner and ranking code for both snapshots. The baseline uses the committed Library before the expansion.

```sh
baseline=$(mktemp -d)
git archive 3e5bc3a library | tar -xf - -C "$baseline"
python3 -B tests/library_evaluation.py --library "$baseline/library" --details
python3 -B tests/library_evaluation.py --details
python3 -B -m unittest discover -s tests -p 'test_library*.py'
```

Omit `--details` for totals. Each detailed result includes the expected entry, rank, returned IDs and matches against the accepted set. For a disputed match, inspect the entry and record why it answers the question before changing a judgment. Check both the original question and any reformulation. Add cases as the Library grows. The report counts entries without a primary query so new drafts can be identified separately.

## Relevance and coverage

The fixed set contains one English query per entry across all 11 populated types and 12 alternative phrasings. Queries represent the agent's reformulation step. They do not measure translation quality. Each query has a primary target and a short list of other entries judged useful. Results are limited to three without type filters. Count a target once per query even if other relevant entries also appear.

| Measure | Before | Expanded |
| --- | ---: | ---: |
| Primary target ranked first | 45/70 | 65/70 |
| Primary target in the first three | 57/70 | 70/70 |
| Distinct primary targets retrieved for at least one wording | 49/58 | 58/58 |
| Target retrieved for both wordings | 8/12 | 12/12 |
| Returned entries in the accepted sets | 80/209 | 94/210 |
| Accepted results in positions 1, 2 and 3 | 51, 16, 13 | 66, 16, 12 |
| Unrepresented topics with empty results | 4/4 | 4/4 |

These are regression cases. The first editorial pass found 68 of 70 targets in the first three. Two misses prompted further edits to participant recruitment and research bias. Treat the final result as performance on a known set. The judgments are selective and may omit useful supporting material. Most of the improvement came at rank one. Subsequent matches still need inspection. For example, a query about lost responses after submission can lead to feedback research instead of publication recovery.

## Diversity of perspectives

Each of eight decisions has two distinct desired contributions. We measured whether both entries appeared in the first three results, then whether the union with a second query about a different concern supplied both. The follow-up can double the number of candidates. It is a test of the guided search strategy, with no claim about an agent spontaneously finding the counterpoint.

| Measure | Before | Expanded |
| --- | ---: | ---: |
| Both perspectives from the initial query | 2/8 | 3/8 |
| Both perspectives after a second query | 6/8 | 8/8 |
| Pairs citing at least one common bibliographic source | 6/8 | 6/8 |

The extra query recovered the missing perspectives on engagement and reading. For example, event counts can locate a drop in activity while a different entry challenges the interpretation of that count. The two entries draw on Hall's book. The collection has two bibliographic sources. Different editorial perspectives provide limited evidence of independent corroboration. Only the participation and ownership pairs have disjoint source lists.

## Application to a design decision

The [case numbers and criteria](library-scenarios.md#what-to-check) refer to simulated requests. Cases 1–3 ran in fresh agent conversations with the expanded package. Cases 4, 5 and 7 used the earlier independent trials on `3e5bc3a`. We repeated their key searches against the expanded package and checked that the supporting passages were unchanged. Cases 6, 8 and 9 received local walkthroughs after the independent evaluator reached its usage limit. They have less evidence about autonomous behavior.

| Case | Evidence inspected | Outcome and limits |
| --- | --- | --- |
| 1. Discovery | `support-request-analysis`, `coordination-before-reminders`, `user-interviews` | The agent separated forgetting from waiting for confirmation and proposed comparing recent episodes, including people outside support. |
| 2. Definition | `metric-interpretation`, `goal-alignment`, `choice-architecture` | The agent proposed asking applicants to explain the commitment and checking whether they could proceed or decline as intended. Clicks remained a marketing measure. |
| 3. Exploration | `independent-retrospective`, `8-up`, `public-health-funding-meetings` | The agent offered simultaneous reveal and progressive small groups, preserved outlying ideas and left the choice open. |
| 4. Facilitation | `speed-or-deliberation` | The agent asked one question in Portuguese about what deletion could undo after someone had already read the post. |
| 5. Delegated choice | `review-before-commitment`, `speed-or-deliberation` | The agent chose undo with later restoration, limited its observation to six users and proposed checking whether people can find archived notes. Both drafts draw on the same book. |
| 6. Execution | `writer submits post without confirmation` → `review-before-commitment`, sections 2 and 5 | The walkthrough distinguished an unknown status from confirmed failure. Preserve input, check status before retrying and simulate a lost response to verify that only one post appears. No product implementation was tested. |
| 7. Evaluation | `metric-interpretation`, `usability-testing` | The agent questioned the meaning of the reported increase and proposed comparing unaided answers about closing time and effort. The short study was a proposal. |
| 8. Coverage gap | `kerning custom typeface`, `typography letter spacing` and a text check of the bundled entries | The Library supplies no exact values. A broader query including “pairs” retrieved `8-up` about workshop pairs. Discarding that match prevents a false citation. |
| 9. Retrieval only | First three milestones in the [decision guide](../references/project-context/decisions.md), synthetic project | The brief recovered conditional confirmation, the reason undo was insufficient and the original notes with and without the cited tension file. The memory and installation stayed unchanged. |

All six independent responses met their case criteria. The three walkthroughs verified the available evidence and recovery paths. Repeat them in isolated conversations when assessing a new agent. Keep the prompts separate from these results.
