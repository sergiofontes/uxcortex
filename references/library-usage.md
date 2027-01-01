<img src="../assets/logo_symbol.svg" alt="uxcortex" width="100">

# Using the Library

Any Skill can consult the [Library](../library/README.md) directly. For a lookup, answer from the requested entry. For a design judgment, use [Design Reasoning](design-reasoning/workflow.md) to identify the decision, phase and authority. Keep the search proportional to what could change.

## Identify the need

Ask what the next result depends on. A proposed confirmation might raise a question about preventing mistakes, interrupting frequent users or testing comprehension. Search for the unresolved question. Use a reference named by the designer or the Skill when relevant. Skip discovery when retrieving history, carrying out a settled routine detail or reusing a checked finding whose scope still holds.

## Find candidates

Start with a few distinctive terms about the action, consequence or uncertainty. The index is in English. Interpret the designer's intent in their language and reformulate it in English for discovery. For “Mais visualizações indicam interesse?”, try `pageviews visitors lost` as well as `engagement`. Keep private identifiers, quotes and project details out of commands. Reply in the designer's language.

Run the read-only [Library Helper](../scripts/library.py) with Python 3.9 or later from any working directory. Replace `<skill-root>` with the installed directory.

```sh
python3 "<skill-root>/scripts/library.py" search "publishing confirmation audience"
python3 "<skill-root>/scripts/library.py" show speed-or-deliberation
python3 "<skill-root>/scripts/library.py" search --related speed-or-deliberation --type pattern
```

- `search` returns up to three candidates by default. Adjust `--limit` or repeat `--type` to include several types. Without a query, filtered results are ordered by ID. With a query, exact names, aliases and IDs come first. Other matches depend on words in the metadata, including questions, summaries, conditions and limitations. Check `matched_fields`. A match in a limitation may be a reason to discard a candidate.
- `show` returns the full index record for one ID. Check `applies_when`, `limitations`, review status and source access. Some fields are optional or may be missing from drafts. Missing limitations leave applicability open.
- `--related ID` follows one step in either direction. Combine it with terms or a type to narrow the results. The `via` field distinguishes what the entry cites (`relationships`) from what cites it (`backlinks`). Read the passage to learn whether it supports, adapts or challenges the idea.

If results are weak or empty, try a different explanation, remove a filter or follow a relevant relationship. For example, `lost response after submission` can surface an insight about missing feedback. If a writer cannot tell whether a post went live, try `writer submits post without confirmation` and check the pattern's failure states.

With no Helper or an outdated index, browse the [directory](../library/README.md) and read the Markdown directly. A lookup never requires rebuilding an installation. If no entry fits, state any material gap and proceed with available evidence. Attribute only what you checked.

## Read selectively

Start with one to three complementary entries when useful. Resolve each `path` under `<skill-root>/library/`. Open the actual entry and read the relevant sections, including exceptions and verification. Expand only to answer an unresolved question. Stop when another reference is unlikely to change the result or the next check.

For a consequential choice, actively seek a counterexample or competing priority. If the first results cover only one side, search separately for the opposing outcome or people left out. For example, after finding how to recruit participants, ask who might never respond to the invitation.

Follow a claim to its work, source and cited passage when the strength or attribution of the claim matters. Several entries drawing on one book share a basis. A bibliographic record alone establishes publication details.

## Judge the fit

Use the [Manifesto](../MANIFESTO.md) to identify priorities. Compare the entry's assumptions, audience, setting, reversibility and expected outcome with the actual constraints and observations. Distinguish a reported finding, an editorial interpretation, an illustrative example and your own prediction.

Drafts can suggest questions and alternatives. Check decisive claims against the available evidence and disclose material review or [access limits](../editorial/source-policy.md#02-scope-of-access). Human review covers what the author could check. It cannot establish the effect in this product. If sources disagree, compare their populations, tasks and measures. Give relevant local observations weight within their scope. Explain any unresolved conflict and what observation would distinguish the alternatives.

## Apply and verify

Translate the finding into the requested intervention, artifact or check. A question may be enough. For a recommendation or delegated choice, explain the decisive trade-off and what would change it. For execution, adapt the behavior to the product and verify the relevant states. For evaluation, distinguish observed outcomes from predictions.

Link the entry and relevant section when a claim materially affects a choice, is disputed or helps the designer learn. Keep routine uses implicit. Respect requests for questions only or a specific format. Pass the relevant IDs, contribution, limits and remaining check to the next Skill. Record them in [Project Context](project-context/decisions.md#trace-library-use) only with authority to save.
