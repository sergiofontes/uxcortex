# Project Context

Use [uxcortex](SKILL.md) for project work. Follow the [Project Context workflow](references/project-context/workflow.md) to identify, onboard or resume a project. Scope private reads to the selected project and save only authorized updates.

Keep `~/.uxcortex/`, any custom `UXCORTEX_HOME` and legacy checkout-local `projects/` out of shared searches, packages, tests and commits. Run `python3 -B -m unittest discover -s tests` to test the helper with temporary homes and synthetic projects.
