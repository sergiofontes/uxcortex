<img src="assets/logo_symbol.svg" alt="uxcortex" width="100">

# Markdown headings

Use consecutive heading levels when sections typically span several paragraphs, include substantial tables or examples, or have subsections of their own. Follow [Architecture](ARCHITECTURE.md) with H1 for the title, H2 for sections and H3 for subsections. Continue one level at a time.

For a flat series of short sections, typically one brief paragraph each, H3 can follow H1 directly, as in the [Manifesto](MANIFESTO.md). This keeps frequent headings from overwhelming the text. Use the same level for all peer sections, even when one is shorter.

# Project Context

Use [uxcortex](SKILL.md) for project work. Follow the [Project Context workflow](references/project-context/workflow.md) to identify, onboard or resume a project. Scope private reads to the selected project and save only authorized updates.

Keep `~/.uxcortex/`, any custom `UXCORTEX_HOME` and legacy checkout-local `projects/` out of shared searches, packages, tests and commits.

# Library

Follow the [Linking Policy](editorial/linking-policy.md#regenerating-the-index) when adding, changing, moving or removing entries. Keep the stable footer from the template. Only add new entries to Git when they are intended for sharing.

Run `python3 scripts/library.py index` after editorial changes. Include both generated files with the entries they describe. Use `python3 scripts/library.py index --check` for a read-only check.

# Skills

Follow the [common contract](references/skill-contract.md) when adding or changing an internal workflow. Keep the [catalog](references/catalog.md) aligned with its scope and expected result.

Run `python3 -B -m unittest discover -s tests` to check the Skills, the Library index and the Helpers. Use temporary homes and synthetic projects in tests.

When changing how Skills select or apply knowledge, use the [Library scenarios](tests/library-scenarios.md) to evaluate judgment separately from search results.

When changing Skill routing, review behavior or Project Context handoffs, run the [agent trials](tests/agent-trials.md) in isolated conversations with synthetic records. Keep the evaluation criteria separate from the tested Skill.
