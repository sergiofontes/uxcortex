<img src="../assets/logo_symbol.svg" alt="uxcortex" width="100">

# Linking Policy

Readers can reach the same idea through a discipline, an author, or a work. Follow the [Editorial Policy](guidelines.md#01-atomic-knowledge) by keeping one entry for each concept. Record each relationship once so readers can follow it in either direction.

### 01. Stable identifiers

Look for an existing entry before assigning a new ID. Use a unique English ID in kebab-case and save the file as `<id>.md`. In YAML front matter, refer to other entries by ID. In the text, use descriptive Markdown links.

If you rename *Grids* to *Layout grids*, keep `id: grids` and the filename `grids.md`. The title readers see can change without breaking links from other entries.

### 02. Relationship ownership

The entry that explains a relationship records it in its front matter. The [Editorial Taxonomy](taxonomy.md#03-identity-and-relationships) specifies which fields each entry requires. Store each relationship as a list of IDs, include each ID once per list, and preserve the published order of author credits.

| Field | Target type | Entry types that can declare the relationship |
| --- | --- | --- |
| `authors` | `author` | `work`, `theory`, `framework`, `method` |
| `disciplines` | `discipline` | `author`, `work`, `concept`, `theory`, `framework`, `method`, `research`, `tension`, `pattern` |
| `concepts` | `concept` | `work`, `theory`, `framework`, `method`, `insight`, `research`, `tension`, `pattern`, `example`, `case-study`, `personal-note` |
| `sources` | `source` | All types except `source` |
| `works` | `work` | `theory`, `framework`, `method`, `insight`, `research`, `tension`, `personal-note` |
| `theories` | `theory` | `framework`, `method`, `tension` |
| `frameworks` | `framework` | `tension`, `case-study` |
| `methods` | `method` | `framework`, `method`, `research`, `tension`, `case-study` |
| `related_tensions` | `tension` | `work`, `concept`, `insight`, `pattern` |
| `patterns` | `pattern` | `example`, `case-study` |
| `examples` | `example` | `case-study` |

Sometimes either entry can describe the relationship. If a tension compares two concepts, list them in the tension’s `concepts` field. A backlink lets readers find the comparison from either concept without copying the tension ID into both `related_tensions` lists.

Use `theories` for explanations a framework or method draws on. A framework lists the methods it calls for. A compound method lists the methods or techniques it uses. Keep the order of operations in the text and avoid circular dependencies. A case study records what the team applied, a research synthesis identifies the methods used in its studies, and a tension lists the approaches it compares.

For example, [usability testing](../library/methods/usability-testing.md) lists `just-enough-research` in `works` and `just-enough-research-2013` in `sources`. The book links to the method in its prose. Its author credit stays with the book.

### 03. Indexes and backlinks

A backlink shows which entries point to the one you’re reading. Build indexes and bibliographies from those incoming relationships. Keep suggested reading order and commentary in the text so editors can explain why a particular sequence matters.

The [entry for *Graphic Design: The New Basics*](taxonomy.md#05-one-work-across-disciplines) illustrates how three fields support different paths through the Library.

```yaml
authors: [ellen-lupton, jennifer-cole-phillips]
disciplines: [layout, visual-design]
concepts: [grids]
```

- **Author bibliographies.** Find books in `library/works/books/` whose `authors` list contains the author’s ID. This gives both authors credit without maintaining a separate `books` list on each profile.
- **Discipline indexes.** The book appears under layout and visual design. To include the concept in both indexes, set `disciplines: [layout, visual-design]` on `grids.md` as well. Each entry declares its own disciplines.
- **Concept backlinks.** Readers exploring grids can find the book because its `concepts` list includes `grids`.

#### Following a relationship

Open [*Just Enough Research* in the directory](../library/README.md#just-enough-research). Its backlinks include **Usability Testing** under **Methods** because the method lists the book in `works`. The directory groups incoming links by the type of entry that declared them. If there are none, readers can follow the entry’s own references where available.

The [structured index](../library/index.json) uses `format_version: 1` and keys `entries` by ID. Each record includes its path relative to `library/`, [discovery metadata](taxonomy.md#discovery-metadata), `guiding_question`, review information and any source details. The two directions retain the original field name. For this example, `usability-testing.relationships.works` includes `just-enough-research`, and `just-enough-research.backlinks.works` includes `usability-testing`. Only the declared relationship belongs in front matter.

#### Regenerating the index

1. Edit the Markdown entries. End each one with a link to its stable ID, as in `[See related entries](../README.md#usability-testing)`. Use `../../README.md` from a work’s format directory. The Helper leaves these files untouched.
2. In a checkout, add new shared entries to Git before indexing. The Helper reads the working copies of tracked entries, including edits and deletions. In an unpacked distribution it reads the [entry directories](taxonomy.md#01-entry-types) directly.
3. From the root, run `python3 scripts/library.py index` with Python 3.9 or later. Commit `library/README.md` and `library/index.json` with the changes that produced them. Both files are generated in full.
4. Run `python3 scripts/library.py index --check` to verify the same inputs and detect missing or stale output without writing. The test suite runs this check too.

Duplicate IDs, invalid fields, missing or mistyped relationship targets and broken local inline links or anchors stop generation before either file changes. Missing discovery metadata produces a report for drafts and blocks generation for reviewed entries. A successful check leaves [human review](review-policy.md) to the reviewer.

### 04. Links in the text

Link the words that tell readers what they’ll find. Use paths relative to the file you’re editing. From `library/works/books/graphic-design-the-new-basics.md`, write `[layout grids](../../concepts/grids.md)` to take readers to the concept. A passing mention in the text does not add an entry to an index.

Use `works` to connect an entry to the Library’s reading notes and `sources` to identify the bibliographic records for the material you consulted. In the text, cite the relevant page, section, or timestamp so readers can [check the original claim](guidelines.md#03-intellectual-traceability).

Keep Library links usable across checkouts. Project records and skill instructions can point to Library entries. Leave local project IDs, file paths, and private evidence out of shared entries, indexes, and backlinks.

### 05. Keeping links intact

When you move a file, update relative links to and from it. When you merge duplicates, choose the entry to keep, redirect references to its ID and path, and remove repeated IDs from affected lists.

Before marking an entry as reviewed, check that each ID resolves to exactly one entry of the expected type. Follow the Markdown links, including any section links. Flag missing or ambiguous targets for correction and leave the entry in draft until you can verify them.
