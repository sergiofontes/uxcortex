<img src="../../assets/logo_symbol.svg" alt="uxcortex" width="100">

# Finding and maintaining Project Context

Use the [Project Context contract](workflow.md#contract). Run the local [Helper](../../scripts/project.py) from the product directory with the same Home across installations. Examples assume the designer has selected the project `museum`. Keep the default `~/.uxcortex/` or an absolute override outside the installation and Project Repositories. If the location conflicts, stop and explain which records remain unsaved. Never move private records into the product.

## Find the records that matter

Use `search` for a large project or an unfamiliar artifact. It searches only the selected project, including historical decision and task text and current evidence. The results contain IDs and short summaries. Review current status and date before treating a match as applicable.

```sh
python3 "<skill-root>/scripts/project.py" search museum "entry date" --kind decision
python3 "<skill-root>/scripts/project.py" search museum --flow checkout --platform web --limit 5
python3 "<skill-root>/scripts/project.py" search museum --artifact "DatePicker" --kind decision
python3 "<skill-root>/scripts/project.py" search museum --kind evidence --older-than 90
python3 "<skill-root>/scripts/project.py" brief museum --focus --decision validity --evidence business/days
```

- Text matches all supplied words, ignoring case. Use `--kind task|decision|change|evidence`, `--offset` and `--limit` (default 10, maximum 100). An artifact search includes locators on directly linked tasks. Open the matching decision to inspect the version and rationale. Old locators can describe an earlier release.
- Add optional `"tags": ["feature:dates", "flow:checkout", "audience:guests", "platform:web"]` to a record when useful. Use stable lowercase slugs. Each filter matches a tag of the same name. Filters combine. Omission retains prior tags, `[]` clears them. A change to evidence tags follows the same revision rules as any correction.
- `--older-than` counts days since the last locally recorded event and includes unknown dates. Age is a prompt to check the source. It does not invalidate a claim. Check corrected results, changed references and current constraints independently.
- `brief --focus` omits the global task and decision summary. Repeat `--evidence topic/id` for individual accounts. The revision still protects the enclosing topic. Extend a brief with `--base` as usual. A search result cannot authorize or serve as the baseline for a write.

## Manage a project

Read `brief museum --bindings` to inspect this project's identity, repository roots, roles and scopes. Use the final revision from that brief for one authorized operation. Reopen and verify the brief before the next operation. These commands apply directly. They never change the stable ID or modify the product.

| Operation after `project.py` | Effect |
| --- | --- |
| `edit museum --name "Museum visits" --goal "Explain admission dates." --base "$revision"` | Change only supplied fields. Preserve notes, history and the ID. Revisit decisions that depended on an earlier goal. |
| `edit museum --alias visits --alias tickets --base "$revision"` | Replace all aliases. Use `--clear-aliases` to remove them. |
| `unlink museum /old/root --scope apps/tickets --base "$revision"` | Remove exactly this root and scope, even after a move. Omit scope for a whole repository. |
| `archive museum --base "$revision"` | Exclude the project from automatic and named lookup. Keep records available read-only by explicit ID. |
| `restore museum --base "$revision"` | Resume identification and updates. Verify existing links before relying on them. |

When a checkout moves, [link the new root](records.md#identify-and-link-a-project) first and verify it before removing the old association. A name change alone never authorizes a new binding.

## Check and recover

1. Use `check museum` for a read-only check of the selected project. It verifies identity, generated summary, evidence histories, references and outstanding revision signals. It cannot establish whether a statement is true or an external artifact has changed.
2. If a writer is active, wait for it. An interrupted multi-file batch can leave a private journal. When authorized to recover, run `recover museum`. It restores the pre-batch versions, refuses divergent edits and is safe to retry. Never delete a journal or lock to force progress.
3. Run `check museum` again. Reopen relevant records, reconcile any changes, then preview and apply the intended work only within scope. If independent edits prevent recovery, preserve both accounts and resolve the conflict with the designer.
4. If the identity index is missing or disagrees with the canonical header, confirm the correct identity and use `reindex` with permission. It rebuilds identity metadata across projects. It cannot repair evidence or decision history. For a stale summary, inspect the underlying records before refreshing it through an authorized milestone. For an unflagged stale premise or corrected result, review the specific decision against its actual evidence.
